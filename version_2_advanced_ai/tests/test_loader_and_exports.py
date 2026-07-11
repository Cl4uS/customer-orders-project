"""Loader and export tests."""

from __future__ import annotations

from io import BytesIO
from pathlib import Path

import pandas as pd

from customer_intelligence.analytics.summary import analyze_orders
from customer_intelligence.data.loader import load_orders_file
from customer_intelligence.data.sample_data import create_sample_excel
from customer_intelligence.data.validator import validate_and_clean_orders
from customer_intelligence.reporting.export import (
    build_excel_workbook,
    build_report_bytes,
    dataframe_to_csv_bytes,
)


def test_csv_loading(sample_csv_path: Path):
    frame = load_orders_file(sample_csv_path)
    assert len(frame) == 19
    assert {"customer", "product", "price", "category"}.issubset(frame.columns)


def test_excel_loading(tmp_path: Path, sample_csv_path: Path):
    xlsx_path = create_sample_excel(sample_csv_path, tmp_path / "example_orders.xlsx")
    frame = load_orders_file(xlsx_path)
    assert len(frame) == 19
    assert {"customer", "product", "price", "category"}.issubset(frame.columns)


def test_export_generation(cleaned_sample, segmentation_config):
    results = analyze_orders(cleaned_sample, segmentation_config)
    csv_bytes = dataframe_to_csv_bytes(results.cleaned_data)
    workbook = build_excel_workbook(results)
    report = build_report_bytes(results)

    assert b"Alice" in csv_bytes
    assert len(workbook) > 1000
    assert b"CUSTOMER INTELLIGENCE" in report

    loaded = pd.ExcelFile(BytesIO(workbook))
    assert "customer_summary" in loaded.sheet_names
    assert "revenue_by_category" in loaded.sheet_names


def test_validation_pipeline_from_loaded_csv(sample_csv_path: Path):
    frame = load_orders_file(sample_csv_path)
    result = validate_and_clean_orders(frame)
    assert result.is_valid
    assert len(result.cleaned_data) == 19
