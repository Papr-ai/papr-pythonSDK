# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

__all__ = ["ReasoningOptionsParam"]


class ReasoningOptionsParam(TypedDict, total=False):
    """Live-teacher band generation. Provider-neutral by design."""

    effort: Literal["low", "medium", "high", "max"]

    tier: Literal["swift", "balanced", "frontier"]
