"""Utilities for creating the sample Excel file."""

from __future__ import annotations

from pathlib import Path

import pandas as pd


def create_sample_excel(csv_path: Path, xlsx_path: Path) -> Path:
    """Create the sample Excel workbook from the canonical sample CSV."""
    frame = pd.read_csv(csv_path)
    xlsx_path.parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(xlsx_path, engine="openpyxl") as writer:
        frame.to_excel(writer, sheet_name="orders", index=False)
    return xlsx_path
