"""Customer segmentation logic."""

from __future__ import annotations

import pandas as pd

from customer_intelligence.config import SegmentationConfig


def classify_total(total: float, config: SegmentationConfig) -> str:
    """Classify a customer spending total."""
    if total > config.high_value_threshold:
        return "High-value buyer"
    if total >= config.moderate_threshold:
        return "Moderate buyer"
    return "Low-value buyer"


def add_customer_segments(
    customer_summary: pd.DataFrame,
    config: SegmentationConfig,
) -> pd.DataFrame:
    """Add customer segment labels to a customer summary table."""
    result = customer_summary.copy()
    result["classification"] = result["total_spending"].apply(
        lambda total: classify_total(float(total), config)
    )
    return result
