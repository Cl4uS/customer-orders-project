"""Compatibility tests against the beginner version results."""

from __future__ import annotations

from customer_intelligence.analytics.summary import analyze_orders


def test_beginner_results_are_reproduced(cleaned_sample, segmentation_config):
    results = analyze_orders(cleaned_sample, segmentation_config)

    assert results.customer_count == 8
    assert results.order_count == 19
    assert results.category_count == 3
    assert results.unique_product_count == 14
    assert results.total_revenue == 667.00

    category_revenue = dict(
        zip(results.revenue_by_category["category"], results.revenue_by_category["revenue"])
    )
    assert category_revenue["Electronics"] == 245.00
    assert category_revenue["Clothing"] == 235.00
    assert category_revenue["Home Essentials"] == 187.00

    customer_totals = dict(
        zip(results.customer_summary["customer"], results.customer_summary["total_spending"])
    )
    assert customer_totals["Alice"] == 150.00
    assert customer_totals["Grace"] == 125.00
    assert customer_totals["Diana"] == 120.00

    assert results.top_customers["customer"].tolist() == ["Alice", "Grace", "Diana"]
    assert results.most_purchased_products.iloc[0]["product"] == "T-Shirt"
    assert int(results.most_purchased_products.iloc[0]["purchases"]) == 3
