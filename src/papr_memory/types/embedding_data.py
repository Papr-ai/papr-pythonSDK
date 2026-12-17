# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["EmbeddingData"]


class EmbeddingData(BaseModel):
    embedding: List[float]
    """L2-normalised vector; dot product = cosine similarity."""

    index: int
    """Position of the input this vector belongs to."""

    object: Optional[Literal["embedding"]] = None
