# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, Required, TypedDict

from ..._types import SequenceNotStr

__all__ = ["BatchCreateParams"]


class BatchCreateParams(TypedDict, total=False):
    input_uri: Required[str]
    """gs://bucket/path.jsonl, one {"id", "text"} object per line.

    The batch service account needs read access.
    """

    models: Required[SequenceNotStr[str]]
    """Models to run over the same input, e.g.

    papr-embed-code-1-4b, papr-embed-code-1-0.6b, qwen3-embedding-4b. Each produces
    its own output set.
    """

    input_type: Literal["document", "query"]

    instruction: Optional[str]

    max_tokens: int
    """Truncate each text to this many tokens."""

    output_dtype: Literal["float16", "float32"]

    precision: Literal["bfloat16", "float32"]
    """Compute precision.

    bfloat16 is ~3x faster; float32 reproduces the published scores bit-for-bit.
    """

    shard_rows: int
    """Rows per resumable unit.

    Smaller = less work lost to a preemption, more objects in GCS.
    """

    test_preempt_after: int
    """
    Internal testing: simulate a spot preemption after this many finished shards
    (first attempt only).
    """
