"""Deterministic executive report generation."""

from __future__ import annotations

from customer_intelligence.analytics.summary import AnalysisResults


def deterministic_insights(results: AnalysisResults) -> list[str]:
    """Create deterministic insight statements from computed metrics only."""
    insights: list[str] = []
    if not results.revenue_by_category.empty:
        top_category = results.revenue_by_category.iloc[0]
        insights.append(
            f"{top_category['category']} is the highest-revenue category at ${top_category['revenue']:.2f}."
        )
    if not results.top_customers.empty:
        top_customer = results.top_customers.iloc[0]
        insights.append(
            f"{top_customer['customer']} is the highest-spending customer at ${top_customer['total_spending']:.2f}."
        )
    high_value_count = int(
        (results.customer_summary["classification"] == "High-value buyer").sum()
    )
    insights.append(f"{high_value_count} customer(s) are currently classified as high-value buyers.")
    insights.append(
        f"{len(results.multi_category_customers)} customer(s) purchased from multiple categories."
    )
    if not results.most_purchased_products.empty:
        product_names = ", ".join(results.most_purchased_products["product"].astype(str))
        purchase_count = int(results.most_purchased_products.iloc[0]["purchases"])
        insights.append(
            f"{product_names} led product frequency with {purchase_count} purchase(s)."
        )
    return insights


def build_text_report(results: AnalysisResults) -> str:
    """Build a professional plain-text executive report."""
    lines: list[str] = []
    lines.append("=" * 78)
    lines.append("CUSTOMER INTELLIGENCE & SALES ANALYTICS REPORT")
    lines.append("=" * 78)
    lines.append("")
    lines.append("DATASET SUMMARY")
    lines.append("-" * 78)
    lines.append(f"Number of customers: {results.customer_count}")
    lines.append(f"Number of orders: {results.order_count}")
    lines.append(f"Number of categories: {results.category_count}")
    lines.append(f"Number of unique products: {results.unique_product_count}")
    lines.append(f"Total revenue: ${results.total_revenue:.2f}")
    lines.append("")
    lines.append("CUSTOMER SUMMARY")
    lines.append("-" * 78)
    customer_summary = results.customer_summary.sort_values("customer")
    for row in customer_summary.itertuples(index=False):
        lines.append(f"{row.customer:<18} | ${row.total_spending:>8.2f} | {row.classification}")
    lines.append("")
    lines.append("REVENUE BY CATEGORY")
    lines.append("-" * 78)
    for row in results.revenue_by_category.sort_values("category").itertuples(index=False):
        lines.append(f"{row.category:<24} | ${row.revenue:>8.2f}")
    lines.append("")
    lines.append("TOP THREE HIGHEST-SPENDING CUSTOMERS")
    lines.append("-" * 78)
    for index, row in enumerate(results.top_customers.itertuples(index=False), start=1):
        lines.append(f"{index}. {row.customer:<18} | ${row.total_spending:.2f}")
    lines.append("")
    lines.append("CUSTOMERS BY CATEGORY")
    lines.append("-" * 78)
    for row in results.customers_by_category.itertuples(index=False):
        lines.append(f"{row.category}: {row.customers}")
    lines.append("")
    lines.append("PRODUCT PURCHASE FREQUENCY")
    lines.append("-" * 78)
    for row in results.product_frequency.itertuples(index=False):
        lines.append(f"{row.product:<24} | {row.purchases} purchase(s)")
    lines.append("")
    lines.append("CROSS-CATEGORY ANALYSIS")
    lines.append("-" * 78)
    lines.append(
        "Customers who purchased both Electronics and Clothing: "
        + ", ".join(results.electronics_and_clothing_customers)
    )
    lines.append(
        "Customers who purchased from multiple categories: "
        + ", ".join(results.multi_category_customers["customer"].astype(str).tolist())
    )
    lines.append("")
    lines.append("DETERMINISTIC EXECUTIVE INSIGHTS")
    lines.append("-" * 78)
    for insight in deterministic_insights(results):
        lines.append(f"- {insight}")
    lines.append("")
    lines.append("FUTURE AI INSIGHTS")
    lines.append("-" * 78)
    lines.append(
        "No external LLM API is called in this version. A future provider may only use validated analytical results as context and must never alter calculated metrics."
    )
    lines.append("")
    lines.append("=" * 78)
    lines.append("END OF REPORT")
    lines.append("=" * 78)
    return "\n".join(lines)
