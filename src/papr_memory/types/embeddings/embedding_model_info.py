# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["EmbeddingModelInfo"]


class EmbeddingModelInfo(BaseModel):
    id: str

    description: str

    dimensions: int

    input_types: List[Literal["query", "document"]]

    max_batch_size: int

    max_context_tokens: int

    max_total_tokens_per_request: int

    reasoning_efforts: List[str]

    reasoning_tiers: List[str]

    schema_id: Optional[str] = None

    status: Literal["live", "preview", "planned"]

    supports_reasoning: bool

    object: Optional[Literal["model"]] = None

    open_weights: Optional[bool] = None

    owned_by: Optional[Literal["papr-ai"]] = None
