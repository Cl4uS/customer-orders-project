"""Application configuration models."""

from __future__ import annotations

from pydantic import BaseModel, Field, model_validator

from customer_intelligence.constants import (
    DEFAULT_HIGH_VALUE_THRESHOLD,
    DEFAULT_MODERATE_THRESHOLD,
)


class SegmentationConfig(BaseModel):
    """Customer segmentation thresholds.

    A customer is high value when spending is greater than
    ``high_value_threshold``. A customer is moderate when spending is greater
    than or equal to ``moderate_threshold`` and less than or equal to
    ``high_value_threshold``.
    """

    high_value_threshold: float = Field(default=DEFAULT_HIGH_VALUE_THRESHOLD, gt=0)
    moderate_threshold: float = Field(default=DEFAULT_MODERATE_THRESHOLD, ge=0)

    @model_validator(mode="after")
    def validate_ranges(self) -> "SegmentationConfig":
        """Ensure configured ranges cannot overlap or invert."""
        if self.moderate_threshold > self.high_value_threshold:
            raise ValueError(
                "Moderate threshold must be less than or equal to the high-value threshold."
            )
        return self


class AppConfig(BaseModel):
    """Top-level app settings."""

    app_name: str = "Customer Intelligence & Sales Analytics Dashboard"
    max_preview_rows: int = 100
    segmentation: SegmentationConfig = Field(default_factory=SegmentationConfig)
