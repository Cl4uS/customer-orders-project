"""Product analytics."""

from __future__ import annotations

import pandas as pd


def product_frequency(frame: pd.DataFrame) -> pd.DataFrame:
    """Count product purchase frequency."""
    result = (
        frame.groupby("product", sort=False)
        .agg(purchases=("product", "count"), revenue=("line_revenue", "sum"))
        .reset_index()
    )
    return result.sort_values(["purchases", "product"], ascending=[False, True]).reset_index(drop=True)


def most_frequently_purchased_products(frame: pd.DataFrame) -> pd.DataFrame:
    """Return all products tied for the highest purchase frequency."""
    frequencies = product_frequency(frame)
    if frequencies.empty:
        return frequencies
    highest = frequencies["purchases"].max()
    return frequencies[frequencies["purchases"] == highest].reset_index(drop=True)
