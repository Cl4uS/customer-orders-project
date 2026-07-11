"""Typed validation models used across the data pipeline."""

from __future__ import annotations

from dataclasses import dataclass, field

import pandas as pd


@dataclass(frozen=True)
class ValidationIssue:
    """A validation message, optionally tied to a row or column."""

    message: str
    row: int | None = None
    column: str | None = None


@dataclass
class ValidationResult:
    """Result returned by the validation and cleaning pipeline."""

    is_valid: bool
    cleaned_data: pd.DataFrame
    errors: list[ValidationIssue] = field(default_factory=list)
    warnings: list[ValidationIssue] = field(default_factory=list)
    rejected_rows: pd.DataFrame = field(default_factory=pd.DataFrame)
    row_count_before: int = 0
    row_count_after: int = 0
    duplicate_count: int = 0

    def error_messages(self) -> list[str]:
        """Return user-facing error text."""
        return [issue.message for issue in self.errors]

    def warning_messages(self) -> list[str]:
        """Return user-facing warning text."""
        return [issue.message for issue in self.warnings]
