"""Shared test fixtures."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest

from customer_intelligence.config import SegmentationConfig
from customer_intelligence.data.validator import validate_and_clean_orders


PROJECT_DIR = Path(__file__).resolve().parents[1]


@pytest.fixture
def sample_csv_path() -> Path:
    return PROJECT_DIR / "data" / "example_orders.csv"


@pytest.fixture
def sample_frame(sample_csv_path: Path) -> pd.DataFrame:
    return pd.read_csv(sample_csv_path)


@pytest.fixture
def cleaned_sample(sample_frame: pd.DataFrame) -> pd.DataFrame:
    result = validate_and_clean_orders(sample_frame)
    assert result.is_valid
    return result.cleaned_data


@pytest.fixture
def segmentation_config() -> SegmentationConfig:
    return SegmentationConfig()
