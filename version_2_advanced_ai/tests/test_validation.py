"""Validation and cleaning tests."""

from __future__ import annotations

import pandas as pd
import pytest

from customer_intelligence.config import SegmentationConfig
from customer_intelligence.data.validator import validate_and_clean_orders


def test_missing_required_columns():
    result = validate_and_clean_orders(pd.DataFrame({"customer": ["Alice"]}))
    assert not result.is_valid
    assert "Missing required column" in result.errors[0].message


def test_invalid_numeric_prices():
    frame = pd.DataFrame(
        {"customer": ["Alice"], "product": ["Lamp"], "price": ["abc"], "category": ["Home"]}
    )
    result = validate_and_clean_orders(frame)
    assert not result.is_valid
    assert "price must be numeric" in result.errors[0].message


def test_negative_prices_are_rejected():
    frame = pd.DataFrame(
        {"customer": ["Alice"], "product": ["Lamp"], "price": [-1], "category": ["Home"]}
    )
    result = validate_and_clean_orders(frame)
    assert not result.is_valid
    assert "negative prices" in result.errors[0].message


def test_zero_dollar_orders_warn():
    frame = pd.DataFrame(
        {"customer": ["Alice"], "product": ["Sample"], "price": [0], "category": ["Promo"]}
    )
    result = validate_and_clean_orders(frame)
    assert result.is_valid
    assert any("zero-dollar" in warning.message for warning in result.warnings)


def test_empty_files_fail():
    result = validate_and_clean_orders(pd.DataFrame())
    assert not result.is_valid
    assert "empty" in result.errors[0].message


def test_duplicate_detection_preserves_by_default(sample_frame):
    frame = pd.concat([sample_frame, sample_frame.iloc[[0]]], ignore_index=True)
    result = validate_and_clean_orders(frame)
    assert result.is_valid
    assert result.duplicate_count == 2
    assert len(result.cleaned_data) == 20


def test_duplicate_removal_is_explicit(sample_frame):
    frame = pd.concat([sample_frame, sample_frame.iloc[[0]]], ignore_index=True)
    result = validate_and_clean_orders(frame, remove_duplicates=True)
    assert result.is_valid
    assert len(result.cleaned_data) == 19


def test_optional_columns_are_preserved():
    frame = pd.DataFrame(
        {
            "order_id": ["A1"],
            "order_date": ["2026-01-01"],
            "customer": ["Alice"],
            "product": ["Lamp"],
            "price": [10],
            "category": ["Home"],
            "quantity": [2],
            "region": ["East"],
        }
    )
    result = validate_and_clean_orders(frame)
    assert result.is_valid
    row = result.cleaned_data.iloc[0]
    assert row["quantity"] == 2
    assert row["line_revenue"] == 20
    assert row["region"] == "East"


def test_classification_threshold_validation():
    with pytest.raises(ValueError):
        SegmentationConfig(moderate_threshold=150, high_value_threshold=100)


def test_classification_boundaries(cleaned_sample):
    from customer_intelligence.analytics.summary import analyze_orders

    results = analyze_orders(
        cleaned_sample,
        SegmentationConfig(moderate_threshold=50, high_value_threshold=100),
    )
    classifications = dict(
        zip(results.customer_summary["customer"], results.customer_summary["classification"])
    )
    assert classifications["Alice"] == "High-value buyer"
    assert classifications["Bob"] == "Moderate buyer"
    assert classifications["Carlos"] == "Low-value buyer"
