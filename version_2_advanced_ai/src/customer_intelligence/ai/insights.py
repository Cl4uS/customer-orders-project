"""Interface placeholder for a future optional LLM insights provider."""

from __future__ import annotations

from typing import Protocol

from customer_intelligence.analytics.summary import AnalysisResults


class InsightsProvider(Protocol):
    """Contract future LLM providers must implement."""

    def generate(self, results: AnalysisResults) -> str:
        """Generate narrative insights from validated computed results only."""


class DisabledInsightsProvider:
    """Default provider that never calls an external service."""

    def generate(self, results: AnalysisResults) -> str:
        """Return a clear disabled message."""
        return (
            "External AI insights are disabled. This version uses deterministic insights "
            "built from validated metrics only."
        )
