"""Category participation analytics."""

from __future__ import annotations

import pandas as pd


def customers_by_category(frame: pd.DataFrame) -> pd.DataFrame:
    """Return category participation by customer."""
    result = (
        frame.groupby("category", sort=True)["customer"]
        .apply(lambda values: ", ".join(sorted(values.drop_duplicates().astype(str).tolist())))
        .reset_index(name="customers")
    )
    result["customer_count"] = result["customers"].apply(
        lambda value: 0 if not value else len(value.split(", "))
    )
    return result


def category_customer_sets(frame: pd.DataFrame) -> dict[str, set[str]]:
    """Return a set of customers for each category."""
    return {
        category: set(group["customer"].astype(str))
        for category, group in frame.groupby("category", sort=True)
    }
