"""Revenue analytics."""

from __future__ import annotations

import pandas as pd


def total_revenue(frame: pd.DataFrame) -> float:
    """Return total revenue."""
    return float(frame["line_revenue"].sum())


def revenue_by_category(frame: pd.DataFrame) -> pd.DataFrame:
    """Calculate revenue by category."""
    result = (
        frame.groupby("category", sort=True)
        .agg(revenue=("line_revenue", "sum"), orders=("product", "count"))
        .reset_index()
    )
    total = result["revenue"].sum()
    result["revenue_share"] = result["revenue"] / total if total else 0
    return result.sort_values("revenue", ascending=False).reset_index(drop=True)


def revenue_by_product(frame: pd.DataFrame) -> pd.DataFrame:
    """Calculate revenue by product."""
    result = (
        frame.groupby(["product", "category"], sort=True)
        .agg(revenue=("line_revenue", "sum"), orders=("product", "count"))
        .reset_index()
    )
    return result.sort_values(["revenue", "product"], ascending=[False, True]).reset_index(drop=True)


def revenue_over_time(frame: pd.DataFrame) -> pd.DataFrame:
    """Calculate revenue by date when order_date is available."""
    if "order_date" not in frame.columns or frame["order_date"].isna().all():
        return pd.DataFrame(columns=["order_date", "revenue", "orders"])
    dated = frame.dropna(subset=["order_date"])
    return (
        dated.groupby("order_date", sort=True)
        .agg(revenue=("line_revenue", "sum"), orders=("product", "count"))
        .reset_index()
    )
