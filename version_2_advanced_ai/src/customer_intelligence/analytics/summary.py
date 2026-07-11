"""Aggregate deterministic analysis results."""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from customer_intelligence.analytics.categories import customers_by_category
from customer_intelligence.analytics.cross_category import (
    category_pair_matrix,
    electronics_and_clothing_customers,
    multi_category_customers,
)
from customer_intelligence.analytics.customers import customer_summary, top_customers
from customer_intelligence.analytics.products import (
    most_frequently_purchased_products,
    product_frequency,
)
from customer_intelligence.analytics.revenue import (
    revenue_by_category,
    revenue_by_product,
    revenue_over_time,
    total_revenue,
)
from customer_intelligence.config import SegmentationConfig


@dataclass
class AnalysisResults:
    """Container for all deterministic analytical results."""

    cleaned_data: pd.DataFrame
    customer_summary: pd.DataFrame
    top_customers: pd.DataFrame
    revenue_by_category: pd.DataFrame
    revenue_by_product: pd.DataFrame
    product_frequency: pd.DataFrame
    most_purchased_products: pd.DataFrame
    customers_by_category: pd.DataFrame
    multi_category_customers: pd.DataFrame
    category_pair_matrix: pd.DataFrame
    revenue_over_time: pd.DataFrame
    electronics_and_clothing_customers: list[str]
    total_revenue: float
    order_count: int
    customer_count: int
    category_count: int
    unique_product_count: int


def analyze_orders(frame: pd.DataFrame, config: SegmentationConfig) -> AnalysisResults:
    """Run all deterministic analytics for cleaned order data."""
    customers = customer_summary(frame, config)
    frequencies = product_frequency(frame)
    return AnalysisResults(
        cleaned_data=frame,
        customer_summary=customers,
        top_customers=top_customers(customers),
        revenue_by_category=revenue_by_category(frame),
        revenue_by_product=revenue_by_product(frame),
        product_frequency=frequencies,
        most_purchased_products=most_frequently_purchased_products(frame),
        customers_by_category=customers_by_category(frame),
        multi_category_customers=multi_category_customers(frame),
        category_pair_matrix=category_pair_matrix(frame),
        revenue_over_time=revenue_over_time(frame),
        electronics_and_clothing_customers=electronics_and_clothing_customers(frame),
        total_revenue=total_revenue(frame),
        order_count=len(frame),
        customer_count=int(frame["customer"].nunique()),
        category_count=int(frame["category"].nunique()),
        unique_product_count=int(frame["product"].nunique()),
    )
