"""Data validation and cleaning for order files."""

from __future__ import annotations

import re
from typing import Iterable

import pandas as pd

from customer_intelligence.constants import (
    COLUMN_ALIASES,
    OPTIONAL_COLUMNS,
    REQUIRED_COLUMNS,
)
from customer_intelligence.data.schemas import ValidationIssue, ValidationResult


def normalize_column_name(column: object) -> str:
    """Normalize a source column name for matching."""
    value = str(column).strip().lower()
    value = re.sub(r"[^a-z0-9]+", "_", value)
    return value.strip("_")


def normalize_columns(frame: pd.DataFrame) -> pd.DataFrame:
    """Normalize and alias known source columns to canonical names."""
    renamed: dict[object, str] = {}
    seen: set[str] = set()
    for column in frame.columns:
        normalized = normalize_column_name(column)
        canonical = COLUMN_ALIASES.get(normalized, normalized)
        if canonical in seen:
            canonical = normalized
        seen.add(canonical)
        renamed[column] = canonical
    return frame.rename(columns=renamed)


def _blank_mask(series: pd.Series) -> pd.Series:
    return series.isna() | series.astype(str).str.strip().eq("")


def validate_and_clean_orders(
    frame: pd.DataFrame,
    *,
    remove_duplicates: bool = False,
) -> ValidationResult:
    """Validate and clean an order-level dataframe.

    Invalid rows are rejected with clear reasons. Exact duplicate rows are
    preserved by default and only removed when explicitly requested.
    """
    if frame.empty:
        return ValidationResult(
            is_valid=False,
            cleaned_data=pd.DataFrame(),
            errors=[ValidationIssue("The uploaded file is empty or has no data rows.")],
            row_count_before=0,
            row_count_after=0,
        )

    original_count = len(frame)
    working = normalize_columns(frame).dropna(how="all").copy()

    missing = [column for column in REQUIRED_COLUMNS if column not in working.columns]
    if missing:
        return ValidationResult(
            is_valid=False,
            cleaned_data=pd.DataFrame(),
            errors=[
                ValidationIssue(
                    "Missing required column(s): " + ", ".join(sorted(missing))
                )
            ],
            row_count_before=original_count,
            row_count_after=0,
        )

    errors: list[ValidationIssue] = []
    warnings: list[ValidationIssue] = []

    duplicate_count = int(working.duplicated(keep=False).sum())
    if duplicate_count:
        warnings.append(
            ValidationIssue(
                f"Detected {duplicate_count} exact duplicate row(s). They are preserved unless you choose to remove them."
            )
        )
        if remove_duplicates:
            working = working.drop_duplicates(keep="first")
            warnings.append(ValidationIssue("Exact duplicate rows were removed by user request."))

    for column in REQUIRED_COLUMNS:
        if column != "price":
            blank_rows = working.index[_blank_mask(working[column])].tolist()
            for row in blank_rows:
                errors.append(ValidationIssue(f"Row {row + 2}: {column} is required.", row + 2, column))

    numeric_price = pd.to_numeric(working["price"], errors="coerce")
    invalid_price_rows = working.index[numeric_price.isna()].tolist()
    for row in invalid_price_rows:
        errors.append(ValidationIssue(f"Row {row + 2}: price must be numeric.", row + 2, "price"))

    negative_rows = working.index[numeric_price < 0].tolist()
    for row in negative_rows:
        errors.append(ValidationIssue(f"Row {row + 2}: negative prices are not supported.", row + 2, "price"))

    zero_rows = working.index[numeric_price == 0].tolist()
    if zero_rows:
        warnings.append(
            ValidationIssue(
                f"Detected {len(zero_rows)} zero-dollar order(s). These are accepted and included in analytics."
            )
        )

    if "quantity" in working.columns:
        quantity = pd.to_numeric(working["quantity"], errors="coerce")
        invalid_quantity_rows = working.index[quantity.isna()].tolist()
        for row in invalid_quantity_rows:
            errors.append(ValidationIssue(f"Row {row + 2}: quantity must be numeric.", row + 2, "quantity"))
        quantity = quantity.fillna(1)
        non_positive_quantity_rows = working.index[quantity < 1].tolist()
        for row in non_positive_quantity_rows:
            errors.append(ValidationIssue(f"Row {row + 2}: quantity must be at least 1.", row + 2, "quantity"))
    else:
        quantity = pd.Series(1, index=working.index, dtype="int64")

    invalid_indexes = {issue.row - 2 for issue in errors if issue.row is not None}
    rejected_rows = working.loc[sorted(invalid_indexes)].copy() if invalid_indexes else pd.DataFrame()
    cleaned = working.drop(index=list(invalid_indexes)).copy()

    if cleaned.empty and errors:
        return ValidationResult(
            is_valid=False,
            cleaned_data=pd.DataFrame(),
            errors=errors,
            warnings=warnings,
            rejected_rows=rejected_rows,
            row_count_before=original_count,
            row_count_after=0,
            duplicate_count=duplicate_count,
        )

    for column in ("customer", "product", "category", "region", "order_id"):
        if column in cleaned.columns:
            cleaned[column] = (
                cleaned[column]
                .astype(str)
                .str.strip()
                .str.replace(r"\s+", " ", regex=True)
            )

    cleaned["price"] = pd.to_numeric(cleaned["price"], errors="coerce").astype(float)
    cleaned["quantity"] = (
        pd.to_numeric(cleaned["quantity"], errors="coerce").fillna(1).astype(int)
        if "quantity" in cleaned.columns
        else 1
    )

    if "order_date" in cleaned.columns:
        parsed_dates = pd.to_datetime(cleaned["order_date"], errors="coerce")
        invalid_dates = cleaned.index[cleaned["order_date"].notna() & parsed_dates.isna()].tolist()
        if invalid_dates:
            warnings.append(
                ValidationIssue(
                    f"Could not parse {len(invalid_dates)} order_date value(s); they were left blank."
                )
            )
        cleaned["order_date"] = parsed_dates.dt.date

    for column in OPTIONAL_COLUMNS:
        if column not in cleaned.columns:
            cleaned[column] = pd.NA

    cleaned["line_revenue"] = cleaned["price"] * cleaned["quantity"]
    ordered_columns = [
        "order_id",
        "order_date",
        "customer",
        "product",
        "category",
        "price",
        "quantity",
        "line_revenue",
        "region",
    ]
    cleaned = cleaned[[column for column in ordered_columns if column in cleaned.columns]]
    cleaned = cleaned.reset_index(drop=True)

    return ValidationResult(
        is_valid=not errors,
        cleaned_data=cleaned,
        errors=errors,
        warnings=warnings,
        rejected_rows=rejected_rows,
        row_count_before=original_count,
        row_count_after=len(cleaned),
        duplicate_count=duplicate_count,
    )


def require_columns(columns: Iterable[str]) -> None:
    """Raise ValueError if required columns are missing."""
    missing = [column for column in REQUIRED_COLUMNS if column not in columns]
    if missing:
        raise ValueError("Missing required column(s): " + ", ".join(missing))
