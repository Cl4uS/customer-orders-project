"""Streamlit app for Customer Intelligence & Sales Analytics Dashboard."""

from __future__ import annotations

import logging
from pathlib import Path
import sys

import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
SRC_DIR = BASE_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from customer_intelligence.analytics.summary import analyze_orders
from customer_intelligence.config import AppConfig, SegmentationConfig
from customer_intelligence.data.loader import FileReadError, UnsupportedFileTypeError, load_example_data, load_orders_file
from customer_intelligence.data.validator import validate_and_clean_orders
from customer_intelligence.logging_config import configure_logging
from customer_intelligence.reporting.executive_report import deterministic_insights
from customer_intelligence.reporting.export import (
    analytical_tables,
    build_excel_workbook,
    build_report_bytes,
    dataframe_to_csv_bytes,
)
from customer_intelligence.visualization.charts import (
    category_pair_heatmap,
    product_frequency_chart,
    revenue_by_category_chart,
    revenue_share_chart,
    top_customers_chart,
)

configure_logging()
LOGGER = logging.getLogger(__name__)


def _metric(label: str, value: str) -> None:
    st.metric(label, value)


def _load_source() -> pd.DataFrame | None:
    st.sidebar.header("Data Source")
    use_example = st.sidebar.toggle("Use built-in example data", value=True)
    uploaded = st.sidebar.file_uploader(
        "Upload CSV or Excel", type=["csv", "xlsx", "xlsm"], disabled=use_example
    )
    try:
        if use_example:
            return load_example_data(BASE_DIR)
        if uploaded is not None:
            return load_orders_file(uploaded, uploaded.name)
    except (UnsupportedFileTypeError, FileReadError) as exc:
        st.error(str(exc))
        LOGGER.warning("File load failed: %s", exc)
    return None


def _segmentation_config() -> SegmentationConfig | None:
    st.sidebar.header("Segmentation")
    moderate = st.sidebar.number_input("Moderate buyer starts at", min_value=0.0, value=50.0, step=5.0)
    high = st.sidebar.number_input("High-value buyer above", min_value=1.0, value=100.0, step=5.0)
    try:
        return SegmentationConfig(moderate_threshold=moderate, high_value_threshold=high)
    except ValueError as exc:
        st.sidebar.error(str(exc))
        return None


def _apply_filters(frame: pd.DataFrame) -> pd.DataFrame:
    st.sidebar.header("Filters")
    categories = sorted(frame["category"].dropna().unique().tolist())
    selected_categories = st.sidebar.multiselect("Categories", categories, default=categories)
    customers = sorted(frame["customer"].dropna().unique().tolist())
    selected_customers = st.sidebar.multiselect("Customers", customers, default=customers)
    filtered = frame[
        frame["category"].isin(selected_categories)
        & frame["customer"].isin(selected_customers)
    ].copy()
    if "region" in frame.columns and not frame["region"].isna().all():
        regions = sorted(frame["region"].dropna().unique().tolist())
        selected_regions = st.sidebar.multiselect("Regions", regions, default=regions)
        filtered = filtered[filtered["region"].isin(selected_regions)].copy()
    return filtered


def main() -> None:
    """Run the Streamlit dashboard."""
    config = AppConfig()
    st.set_page_config(page_title=config.app_name, layout="wide")
    st.title(config.app_name)
    st.caption("Local-first order analytics with deterministic calculations and exportable results.")

    source = _load_source()
    segmentation = _segmentation_config()
    remove_duplicates = st.sidebar.checkbox("Remove exact duplicates", value=False)

    if source is None or segmentation is None:
        st.info("Load a valid dataset to begin.")
        return

    validation = validate_and_clean_orders(source, remove_duplicates=remove_duplicates)
    if validation.errors:
        st.error("Some rows or columns need attention before analysis can continue.")
        for message in validation.error_messages():
            st.write(f"- {message}")
        if not validation.rejected_rows.empty:
            st.dataframe(validation.rejected_rows, use_container_width=True)
        return

    for message in validation.warning_messages():
        st.warning(message)

    cleaned = validation.cleaned_data
    filtered = _apply_filters(cleaned)
    if filtered.empty:
        st.warning("The current filters removed all rows.")
        return

    results = analyze_orders(filtered, segmentation)

    overview, customers, products, categories, cross_category, downloads, help_tab = st.tabs(
        [
            "Overview",
            "Customers",
            "Products",
            "Categories",
            "Cross-Category",
            "Download Center",
            "Help",
        ]
    )

    with overview:
        st.subheader("Executive Overview")
        cols = st.columns(5)
        with cols[0]:
            _metric("Revenue", f"${results.total_revenue:,.2f}")
        with cols[1]:
            _metric("Orders", f"{results.order_count:,}")
        with cols[2]:
            _metric("Customers", f"{results.customer_count:,}")
        with cols[3]:
            _metric("Products", f"{results.unique_product_count:,}")
        with cols[4]:
            _metric("Categories", f"{results.category_count:,}")

        st.subheader("Deterministic Executive Insights")
        for insight in deterministic_insights(results):
            st.write(f"- {insight}")

        left, right = st.columns(2)
        with left:
            st.plotly_chart(revenue_by_category_chart(results.revenue_by_category), use_container_width=True)
        with right:
            st.plotly_chart(revenue_share_chart(results.revenue_by_category), use_container_width=True)

        st.subheader("Data Preview")
        st.dataframe(cleaned.head(config.max_preview_rows), use_container_width=True)

        st.subheader("Data Quality")
        st.write(f"Rows loaded: {validation.row_count_before}")
        st.write(f"Rows analyzed: {validation.row_count_after}")
        st.write(f"Exact duplicate rows detected: {validation.duplicate_count}")

    with customers:
        st.subheader("Customer Analysis")
        st.plotly_chart(top_customers_chart(results.customer_summary.head(10)), use_container_width=True)
        st.dataframe(results.customer_summary, use_container_width=True)

    with products:
        st.subheader("Product Analysis")
        st.plotly_chart(product_frequency_chart(results.product_frequency), use_container_width=True)
        st.dataframe(results.revenue_by_product, use_container_width=True)

    with categories:
        st.subheader("Category Analysis")
        st.dataframe(results.revenue_by_category, use_container_width=True)
        st.dataframe(results.customers_by_category, use_container_width=True)

    with cross_category:
        st.subheader("Cross-Category Analysis")
        st.write("Customers who purchased both Electronics and Clothing:")
        st.write(", ".join(results.electronics_and_clothing_customers) or "No matching customers.")
        st.dataframe(results.multi_category_customers, use_container_width=True)
        st.plotly_chart(category_pair_heatmap(results.category_pair_matrix), use_container_width=True)

    with downloads:
        st.subheader("Download Center")
        st.download_button(
            "Download cleaned data CSV",
            dataframe_to_csv_bytes(results.cleaned_data),
            "cleaned_orders.csv",
            "text/csv",
        )
        for name, table in analytical_tables(results).items():
            if name == "cleaned_data":
                continue
            st.download_button(
                f"Download {name}.csv",
                dataframe_to_csv_bytes(table),
                f"{name}.csv",
                "text/csv",
            )
        st.download_button(
            "Download analytical workbook",
            build_excel_workbook(results),
            "customer_intelligence_results.xlsx",
            "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )
        st.download_button(
            "Download executive report",
            build_report_bytes(results),
            "executive_report.txt",
            "text/plain",
        )

    with help_tab:
        st.subheader("Input Requirements")
        st.write("Required columns: customer, product, price, category.")
        st.write("Optional columns: order_id, order_date, quantity, region.")
        st.write("Duplicate rows are preserved unless the sidebar option is enabled.")
        st.write("Zero-dollar orders are accepted with a warning. Negative prices are rejected.")
        st.subheader("Future AI Provider")
        st.write(
            "This version does not call external AI APIs. A future provider can be added behind the isolated ai interface and may only use validated analytical results as context."
        )


if __name__ == "__main__":
    main()
