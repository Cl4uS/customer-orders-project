"""Customer-level analytics."""

from __future__ import annotations

import pandas as pd

from customer_intelligence.config import SegmentationConfig
from customer_intelligence.analytics.segmentation import add_customer_segments


def customer_products(frame: pd.DataFrame) -> pd.DataFrame:
    """Return products purchased by each customer."""
    return (
        frame.groupby("customer", sort=True)["product"]
        .apply(lambda values: ", ".join(values.astype(str).tolist()))
        .reset_index(name="products")
    )


def customer_summary(frame: pd.DataFrame, config: SegmentationConfig) -> pd.DataFrame:
    """Calculate customer spending, order counts, and segment labels."""
    summary = (
        frame.groupby("customer", sort=False)
        .agg(
            total_spending=("line_revenue", "sum"),
            order_count=("product", "count"),
            unique_products=("product", "nunique"),
            unique_categories=("category", "nunique"),
        )
        .reset_index()
    )
    summary["average_order_value"] = summary["total_spending"] / summary["order_count"]
    summary = add_customer_segments(summary, config)
    return summary.sort_values(
        ["total_spending", "customer"], ascending=[False, True]
    ).reset_index(drop=True)


def top_customers(summary: pd.DataFrame, limit: int = 3) -> pd.DataFrame:
    """Return the top customers by spending."""
    return summary.sort_values(
        ["total_spending", "customer"], ascending=[False, True]
    ).head(limit).reset_index(drop=True)
