"""Export helpers for cleaned data and analytical results."""

from __future__ import annotations

from io import BytesIO

import pandas as pd

from customer_intelligence.analytics.summary import AnalysisResults
from customer_intelligence.reporting.executive_report import build_text_report


def dataframe_to_csv_bytes(frame: pd.DataFrame) -> bytes:
    """Serialize a dataframe as UTF-8 CSV bytes."""
    return frame.to_csv(index=False).encode("utf-8")


def analytical_tables(results: AnalysisResults) -> dict[str, pd.DataFrame]:
    """Return named analytical tables suitable for CSV or Excel export."""
    return {
        "cleaned_data": results.cleaned_data,
        "customer_summary": results.customer_summary,
        "top_customers": results.top_customers,
        "revenue_by_category": results.revenue_by_category,
        "revenue_by_product": results.revenue_by_product,
        "product_frequency": results.product_frequency,
        "customers_by_category": results.customers_by_category,
        "multi_category_customers": results.multi_category_customers,
        "category_pair_matrix": results.category_pair_matrix,
        "revenue_over_time": results.revenue_over_time,
    }


def build_excel_workbook(results: AnalysisResults) -> bytes:
    """Create a multi-sheet Excel workbook in memory."""
    output = BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        for sheet_name, table in analytical_tables(results).items():
            safe_name = sheet_name[:31]
            table.to_excel(writer, sheet_name=safe_name, index=False)
    return output.getvalue()


def build_report_bytes(results: AnalysisResults) -> bytes:
    """Create a text report as UTF-8 bytes."""
    return build_text_report(results).encode("utf-8")
