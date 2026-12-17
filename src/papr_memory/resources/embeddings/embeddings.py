# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Optional
from typing_extensions import Literal

import httpx

from .models import (
    ModelsResource,
    AsyncModelsResource,
    ModelsResourceWithRawResponse,
    AsyncModelsResourceWithRawResponse,
    ModelsResourceWithStreamingResponse,
    AsyncModelsResourceWithStreamingResponse,
)
from ...types import embedding_create_params
from .batches import (
    BatchesResource,
    AsyncBatchesResource,
    BatchesResourceWithRawResponse,
    AsyncBatchesResourceWithRawResponse,
    BatchesResourceWithStreamingResponse,
    AsyncBatchesResourceWithStreamingResponse,
)
from ..._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from .band_schemas.band_schemas import (
    BandSchemasResource,
    AsyncBandSchemasResource,
    BandSchemasResourceWithRawResponse,
    AsyncBandSchemasResourceWithRawResponse,
    BandSchemasResourceWithStreamingResponse,
    AsyncBandSchemasResourceWithStreamingResponse,
)
from ...types.embedding_response import EmbeddingResponse
from ...types.reasoning_options_param import ReasoningOptionsParam

__all__ = ["EmbeddingsResource", "AsyncEmbeddingsResource"]


class EmbeddingsResource(SyncAPIResource):
    @cached_property
    def models(self) -> ModelsResource:
        return ModelsResource(self._client)

    @cached_property
    def batches(self) -> BatchesResource:
        return BatchesResource(self._client)

    @cached_property
    def band_schemas(self) -> BandSchemasResource:
        return BandSchemasResource(self._client)

    @cached_property
    def with_raw_response(self) -> EmbeddingsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/Papr-ai/papr-pythonSDK#accessing-raw-response-data-eg-headers
        """
        return EmbeddingsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> EmbeddingsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/Papr-ai/papr-pythonSDK#with_streaming_response
        """
        return EmbeddingsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        input: Union[str, SequenceNotStr[str]],
        input_type: Literal["query", "document"],
        band_schema_id: Optional[str] | Omit = omit,
        instruction: Optional[str] | Omit = omit,
        model: str | Omit = omit,
        reasoning: Optional[ReasoningOptionsParam] | Omit = omit,
        schema_id: Optional[str] | Omit = omit,
        scoring: Literal["concat", "chamfer"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EmbeddingResponse:
        """Embed one text or a batch with a Papr embedding model.

        Synchronous, for up to
        `max_batch_size` texts per call.

        **Models** (GET /v1/embeddings/models for live limits):

        - `papr-embed-code-1-4b` (2560 dims) and `papr-embed-code-1-0.6b` (1024 dims):
          plain text embeddings, strong on code and technical text, 8,192-token context.
        - `papr-embed-schema-1-4b` and `papr-embed-schema-1-0.6b`: schema-aware
          embeddings that also encode the structured dimensions of a band schema
          (`band_schema_id`), for retrieval that matches _why_ two texts are similar.

        **Queries vs documents:** embed what you index with `input_type: "document"` and
        searches with `input_type: "query"` plus an `instruction`. Vectors are
        L2-normalised, so rank by dot product.

        **Errors:** `413` when a request exceeds `max_total_tokens_per_request` (split
        the batch), `429` with `Retry-After` when capacity is saturated. Inputs longer
        than the context are truncated and counted in `usage.truncated_inputs`. Billed
        per token (`usage.total_tokens`).

        Args:
          input: One text or up to `max_batch_size` texts (see /v1/embeddings/models).

          input_type: `query` for search queries (requires `instruction`), `document` for the texts
              you index.

          band_schema_id: Schema models only: the band schema to encode against, e.g.
              `code_search:cosqa:2.0.0`. List them at GET /v1/embeddings/band-schemas.

          instruction: Required when `input_type` is `query`: the task prepended to each query, e.g.
              "Given a code search query, retrieve relevant code snippets". Send "" to embed
              bare. Not allowed for documents.

          model: Model id from GET /v1/embeddings/models. `papr-embed-code-1-*` returns plain
              text embeddings; `papr-embed-schema-1-*` returns schema-aware embeddings (set
              `band_schema_id`).

          reasoning: Live-teacher band generation. Provider-neutral by design.

          schema_id: Deprecated alias of `band_schema_id`.

          scoring: Schema models only: how the bands are combined into the returned vector.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/embeddings",
            body=maybe_transform(
                {
                    "input": input,
                    "input_type": input_type,
                    "band_schema_id": band_schema_id,
                    "instruction": instruction,
                    "model": model,
                    "reasoning": reasoning,
                    "schema_id": schema_id,
                    "scoring": scoring,
                },
                embedding_create_params.EmbeddingCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=EmbeddingResponse,
        )


class AsyncEmbeddingsResource(AsyncAPIResource):
    @cached_property
    def models(self) -> AsyncModelsResource:
        return AsyncModelsResource(self._client)

    @cached_property
    def batches(self) -> AsyncBatchesResource:
        return AsyncBatchesResource(self._client)

    @cached_property
    def band_schemas(self) -> AsyncBandSchemasResource:
        return AsyncBandSchemasResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncEmbeddingsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/Papr-ai/papr-pythonSDK#accessing-raw-response-data-eg-headers
        """
        return AsyncEmbeddingsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncEmbeddingsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/Papr-ai/papr-pythonSDK#with_streaming_response
        """
        return AsyncEmbeddingsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        input: Union[str, SequenceNotStr[str]],
        input_type: Literal["query", "document"],
        band_schema_id: Optional[str] | Omit = omit,
        instruction: Optional[str] | Omit = omit,
        model: str | Omit = omit,
        reasoning: Optional[ReasoningOptionsParam] | Omit = omit,
        schema_id: Optional[str] | Omit = omit,
        scoring: Literal["concat", "chamfer"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> EmbeddingResponse:
        """Embed one text or a batch with a Papr embedding model.

        Synchronous, for up to
        `max_batch_size` texts per call.

        **Models** (GET /v1/embeddings/models for live limits):

        - `papr-embed-code-1-4b` (2560 dims) and `papr-embed-code-1-0.6b` (1024 dims):
          plain text embeddings, strong on code and technical text, 8,192-token context.
        - `papr-embed-schema-1-4b` and `papr-embed-schema-1-0.6b`: schema-aware
          embeddings that also encode the structured dimensions of a band schema
          (`band_schema_id`), for retrieval that matches _why_ two texts are similar.

        **Queries vs documents:** embed what you index with `input_type: "document"` and
        searches with `input_type: "query"` plus an `instruction`. Vectors are
        L2-normalised, so rank by dot product.

        **Errors:** `413` when a request exceeds `max_total_tokens_per_request` (split
        the batch), `429` with `Retry-After` when capacity is saturated. Inputs longer
        than the context are truncated and counted in `usage.truncated_inputs`. Billed
        per token (`usage.total_tokens`).

        Args:
          input: One text or up to `max_batch_size` texts (see /v1/embeddings/models).

          input_type: `query` for search queries (requires `instruction`), `document` for the texts
              you index.

          band_schema_id: Schema models only: the band schema to encode against, e.g.
              `code_search:cosqa:2.0.0`. List them at GET /v1/embeddings/band-schemas.

          instruction: Required when `input_type` is `query`: the task prepended to each query, e.g.
              "Given a code search query, retrieve relevant code snippets". Send "" to embed
              bare. Not allowed for documents.

          model: Model id from GET /v1/embeddings/models. `papr-embed-code-1-*` returns plain
              text embeddings; `papr-embed-schema-1-*` returns schema-aware embeddings (set
              `band_schema_id`).

          reasoning: Live-teacher band generation. Provider-neutral by design.

          schema_id: Deprecated alias of `band_schema_id`.

          scoring: Schema models only: how the bands are combined into the returned vector.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/embeddings",
            body=await async_maybe_transform(
                {
                    "input": input,
                    "input_type": input_type,
                    "band_schema_id": band_schema_id,
                    "instruction": instruction,
                    "model": model,
                    "reasoning": reasoning,
                    "schema_id": schema_id,
                    "scoring": scoring,
                },
                embedding_create_params.EmbeddingCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=EmbeddingResponse,
        )


class EmbeddingsResourceWithRawResponse:
    def __init__(self, embeddings: EmbeddingsResource) -> None:
        self._embeddings = embeddings

        self.create = to_raw_response_wrapper(
            embeddings.create,
        )

    @cached_property
    def models(self) -> ModelsResourceWithRawResponse:
        return ModelsResourceWithRawResponse(self._embeddings.models)

    @cached_property
    def batches(self) -> BatchesResourceWithRawResponse:
        return BatchesResourceWithRawResponse(self._embeddings.batches)

    @cached_property
    def band_schemas(self) -> BandSchemasResourceWithRawResponse:
        return BandSchemasResourceWithRawResponse(self._embeddings.band_schemas)


class AsyncEmbeddingsResourceWithRawResponse:
    def __init__(self, embeddings: AsyncEmbeddingsResource) -> None:
        self._embeddings = embeddings

        self.create = async_to_raw_response_wrapper(
            embeddings.create,
        )

    @cached_property
    def models(self) -> AsyncModelsResourceWithRawResponse:
        return AsyncModelsResourceWithRawResponse(self._embeddings.models)

    @cached_property
    def batches(self) -> AsyncBatchesResourceWithRawResponse:
        return AsyncBatchesResourceWithRawResponse(self._embeddings.batches)

    @cached_property
    def band_schemas(self) -> AsyncBandSchemasResourceWithRawResponse:
        return AsyncBandSchemasResourceWithRawResponse(self._embeddings.band_schemas)


class EmbeddingsResourceWithStreamingResponse:
    def __init__(self, embeddings: EmbeddingsResource) -> None:
        self._embeddings = embeddings

        self.create = to_streamed_response_wrapper(
            embeddings.create,
        )

    @cached_property
    def models(self) -> ModelsResourceWithStreamingResponse:
        return ModelsResourceWithStreamingResponse(self._embeddings.models)

    @cached_property
    def batches(self) -> BatchesResourceWithStreamingResponse:
        return BatchesResourceWithStreamingResponse(self._embeddings.batches)

    @cached_property
    def band_schemas(self) -> BandSchemasResourceWithStreamingResponse:
        return BandSchemasResourceWithStreamingResponse(self._embeddings.band_schemas)


class AsyncEmbeddingsResourceWithStreamingResponse:
    def __init__(self, embeddings: AsyncEmbeddingsResource) -> None:
        self._embeddings = embeddings

        self.create = async_to_streamed_response_wrapper(
            embeddings.create,
        )

    @cached_property
    def models(self) -> AsyncModelsResourceWithStreamingResponse:
        return AsyncModelsResourceWithStreamingResponse(self._embeddings.models)

    @cached_property
    def batches(self) -> AsyncBatchesResourceWithStreamingResponse:
        return AsyncBatchesResourceWithStreamingResponse(self._embeddings.batches)

    @cached_property
    def band_schemas(self) -> AsyncBandSchemasResourceWithStreamingResponse:
        return AsyncBandSchemasResourceWithStreamingResponse(self._embeddings.band_schemas)
