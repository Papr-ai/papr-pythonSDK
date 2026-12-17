# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from typing_extensions import Literal

from .._models import BaseModel
from .embedding_data import EmbeddingData
from .embedding_usage import EmbeddingUsage

__all__ = ["EmbeddingResponse"]


class EmbeddingResponse(BaseModel):
    data: List[EmbeddingData]

    meta: Dict[str, object]

    model: str

    usage: EmbeddingUsage

    object: Optional[Literal["list"]] = None
