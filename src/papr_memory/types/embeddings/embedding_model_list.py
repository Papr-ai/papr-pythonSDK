# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel
from .embedding_model_info import EmbeddingModelInfo

__all__ = ["EmbeddingModelList"]


class EmbeddingModelList(BaseModel):
    data: List[EmbeddingModelInfo]

    object: Optional[Literal["list"]] = None
