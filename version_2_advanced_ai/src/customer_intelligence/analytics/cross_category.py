"""Cross-category purchasing analytics."""

from __future__ import annotations

import itertools

import pandas as pd

from customer_intelligence.analytics.categories import category_customer_sets


def multi_category_customers(frame: pd.DataFrame) -> pd.DataFrame:
    """Return customers who purchased from multiple categories."""
    result = (
        frame.groupby("customer", sort=True)["category"]
        .agg(lambda values: sorted(set(values.astype(str))))
        .reset_index(name="categories")
    )
    result["category_count"] = result["categories"].apply(len)
    result["categories"] = result["categories"].apply(lambda values: ", ".join(values))
    return result[result["category_count"] > 1].reset_index(drop=True)


def electronics_and_clothing_customers(frame: pd.DataFrame) -> list[str]:
    """Return customers who bought both Electronics and Clothing."""
    sets = category_customer_sets(frame)
    return sorted(sets.get("Electronics", set()) & sets.get("Clothing", set()))


def category_pair_matrix(frame: pd.DataFrame) -> pd.DataFrame:
    """Build a category co-purchase matrix by customer."""
    categories = sorted(frame["category"].dropna().astype(str).unique())
    customer_categories = (
        frame.groupby("customer")["category"].apply(lambda values: set(values.astype(str))).to_dict()
    )
    rows: list[dict[str, object]] = []
    for left, right in itertools.product(categories, categories):
        count = sum(
            1
            for purchased in customer_categories.values()
            if left in purchased and right in purchased
        )
        rows.append({"category": left, "paired_category": right, "customer_count": count})
    return pd.DataFrame(rows)
