"""Reusable Plotly chart builders."""

from __future__ import annotations

import pandas as pd
import plotly.express as px


def revenue_by_category_chart(frame: pd.DataFrame):
    """Build a revenue by category bar chart."""
    return px.bar(frame, x="category", y="revenue", color="category", title="Revenue by Category")


def top_customers_chart(frame: pd.DataFrame):
    """Build a top customer spending bar chart."""
    return px.bar(frame, x="customer", y="total_spending", color="classification", title="Top Customers")


def product_frequency_chart(frame: pd.DataFrame):
    """Build a product frequency bar chart."""
    return px.bar(frame, x="product", y="purchases", title="Product Purchase Frequency")


def revenue_share_chart(frame: pd.DataFrame):
    """Build a revenue share donut chart."""
    return px.pie(frame, names="category", values="revenue", hole=0.45, title="Revenue Share")


def category_pair_heatmap(frame: pd.DataFrame):
    """Build a category co-purchase heatmap."""
    if frame.empty:
        return px.imshow([[0]], text_auto=True, title="Category Co-Purchase Matrix")
    matrix = frame.pivot(index="category", columns="paired_category", values="customer_count")
    return px.imshow(matrix, text_auto=True, title="Category Co-Purchase Matrix")
