"""File loading helpers for CSV and Excel order data."""

from __future__ import annotations

from pathlib import Path
from typing import BinaryIO

import pandas as pd


class UnsupportedFileTypeError(ValueError):
    """Raised when the uploaded file type is not supported."""


class FileReadError(ValueError):
    """Raised when a file cannot be parsed."""


SUPPORTED_EXTENSIONS = {".csv", ".xlsx", ".xlsm"}


def load_orders_file(source: str | Path | BinaryIO, filename: str | None = None) -> pd.DataFrame:
    """Load a CSV or Excel file into a dataframe."""
    name = filename or getattr(source, "name", None) or str(source)
    extension = Path(name).suffix.lower()
    if extension not in SUPPORTED_EXTENSIONS:
        raise UnsupportedFileTypeError(
            "Unsupported file type. Please upload a CSV or Excel .xlsx/.xlsm file."
        )

    try:
        if extension == ".csv":
            return pd.read_csv(source)
        return pd.read_excel(source, engine="openpyxl")
    except pd.errors.EmptyDataError as exc:
        raise FileReadError("The uploaded file is empty.") from exc
    except Exception as exc:
        raise FileReadError(
            "The uploaded file could not be read. Check the file format and column headers."
        ) from exc


def load_example_data(base_dir: Path) -> pd.DataFrame:
    """Load the built-in beginner-equivalent example dataset."""
    return load_orders_file(base_dir / "data" / "example_orders.csv")
