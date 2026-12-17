# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["EmbeddingUsage"]


class EmbeddingUsage(BaseModel):
    input_count: int

    max_input_tokens: Optional[int] = None

    reasoning_units: Optional[int] = None

    total_tokens: Optional[int] = None

    truncated_inputs: Optional[int] = None
