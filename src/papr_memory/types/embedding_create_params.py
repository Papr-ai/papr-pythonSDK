# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Optional
from typing_extensions import Literal, Required, TypedDict

from .._types import SequenceNotStr
from .reasoning_options_param import ReasoningOptionsParam

__all__ = ["EmbeddingCreateParams"]


class EmbeddingCreateParams(TypedDict, total=False):
    input: Required[Union[str, SequenceNotStr[str]]]
    """One text or up to `max_batch_size` texts (see /v1/embeddings/models)."""

    input_type: Required[Literal["query", "document"]]
    """
    `query` for search queries (requires `instruction`), `document` for the texts
    you index.
    """

    band_schema_id: Optional[str]
    """Schema models only: the band schema to encode against, e.g.

    `code_search:cosqa:2.0.0`. List them at GET /v1/embeddings/band-schemas.
    """

    instruction: Optional[str]
    """Required when `input_type` is `query`: the task prepended to each query, e.g.

    "Given a code search query, retrieve relevant code snippets". Send "" to embed
    bare. Not allowed for documents.
    """

    model: str
    """Model id from GET /v1/embeddings/models.

    `papr-embed-code-1-*` returns plain text embeddings; `papr-embed-schema-1-*`
    returns schema-aware embeddings (set `band_schema_id`).
    """

    reasoning: Optional[ReasoningOptionsParam]
    """Live-teacher band generation. Provider-neutral by design."""

    schema_id: Optional[str]
    """Deprecated alias of `band_schema_id`."""

    scoring: Literal["concat", "chamfer"]
    """Schema models only: how the bands are combined into the returned vector."""
