# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import typing_extensions
from typing import Dict, Iterable, Optional

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...types.graph import domain_create_params, domain_update_params
from ..._base_client import make_request_options
from ...types.graph.signal_field_param import SignalFieldParam
from ...types.graph.domain_list_response import DomainListResponse
from ...types.graph.domain_create_response import DomainCreateResponse
from ...types.graph.domain_delete_response import DomainDeleteResponse
from ...types.graph.domain_update_response import DomainUpdateResponse
from ...types.graph.domain_retrieve_response import DomainRetrieveResponse
from ...types.graph_domain_routing_config_param import GraphDomainRoutingConfigParam

__all__ = ["DomainsResource", "AsyncDomainsResource"]


class DomainsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> DomainsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/Papr-ai/papr-pythonSDK#accessing-raw-response-data-eg-headers
        """
        return DomainsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> DomainsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/Papr-ai/papr-pythonSDK#with_streaming_response
        """
        return DomainsResourceWithStreamingResponse(self)

    @typing_extensions.deprecated("deprecated")
    def create(
        self,
        *,
        description: str,
        domain_id: str,
        name: str,
        signals: Iterable[SignalFieldParam],
        catalog_config: Optional[domain_create_params.CatalogConfig] | Omit = omit,
        routing_config: Optional[GraphDomainRoutingConfigParam] | Omit = omit,
        signal_multipliers: Optional[Dict[str, float]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DomainCreateResponse:
        """
        Deprecated: use `POST /v1/embeddings/band-schemas`
        (client.embeddings.band_schemas).

        Args:
          description: What this domain models.

          domain_id: Custom id, e.g. 'acme:support_tickets:1.0.0'.

          name: Human-readable domain name.

          signals: Per-domain signal definitions.

          catalog_config: Catalog settings on a domain.

          routing_config: Domain-scoped CAESAR-VIII routing overrides (stored on graph_domains).

          signal_multipliers: Domain-level default signal weight multipliers. Applied automatically on every
              rerank/search request for this domain (unless the caller supplies their own
              signal_multipliers, which take priority). Keys are field names (e.g.
              'key_claim') or Hz-strings (e.g. '70.0'). Values: 0.0 = disable band, 1.0 =
              unchanged, 2.0 = 2× boost.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/graph/domains",
            body=maybe_transform(
                {
                    "description": description,
                    "domain_id": domain_id,
                    "name": name,
                    "signals": signals,
                    "catalog_config": catalog_config,
                    "routing_config": routing_config,
                    "signal_multipliers": signal_multipliers,
                },
                domain_create_params.DomainCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DomainCreateResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def retrieve(
        self,
        domain_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DomainRetrieveResponse:
        """
        Deprecated: use `GET /v1/embeddings/band-schemas/{domain_id}`
        (client.embeddings.band_schemas).

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not domain_id:
            raise ValueError(f"Expected a non-empty value for `domain_id` but received {domain_id!r}")
        return self._get(
            path_template("/v1/graph/domains/{domain_id}", domain_id=domain_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DomainRetrieveResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def update(
        self,
        domain_id: str,
        *,
        catalog_config: Optional[domain_update_params.CatalogConfig] | Omit = omit,
        description: Optional[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        routing_config: Optional[GraphDomainRoutingConfigParam] | Omit = omit,
        signal_multipliers: Optional[Dict[str, float]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DomainUpdateResponse:
        """
        Deprecated: use `PUT /v1/embeddings/band-schemas/{domain_id}`
        (client.embeddings.band_schemas).

        Args:
          catalog_config: Catalog settings on a domain.

          description: Updated description.

          name: Updated human-readable name.

          routing_config: Domain-scoped CAESAR-VIII routing overrides (stored on graph_domains).

          signal_multipliers: Replace the domain-level signal_multipliers entirely. Pass an empty dict {} to
              clear all multipliers. Omit the field to leave existing multipliers unchanged.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not domain_id:
            raise ValueError(f"Expected a non-empty value for `domain_id` but received {domain_id!r}")
        return self._put(
            path_template("/v1/graph/domains/{domain_id}", domain_id=domain_id),
            body=maybe_transform(
                {
                    "catalog_config": catalog_config,
                    "description": description,
                    "name": name,
                    "routing_config": routing_config,
                    "signal_multipliers": signal_multipliers,
                },
                domain_update_params.DomainUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DomainUpdateResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DomainListResponse:
        """
        Deprecated: use `GET /v1/embeddings/band-schemas`
        (client.embeddings.band_schemas).
        """
        return self._get(
            "/v1/graph/domains",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DomainListResponse,
        )

    @typing_extensions.deprecated("deprecated")
    def delete(
        self,
        domain_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DomainDeleteResponse:
        """
        Deprecated: use `DELETE /v1/embeddings/band-schemas/{domain_id}`
        (client.embeddings.band_schemas).

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not domain_id:
            raise ValueError(f"Expected a non-empty value for `domain_id` but received {domain_id!r}")
        return self._delete(
            path_template("/v1/graph/domains/{domain_id}", domain_id=domain_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DomainDeleteResponse,
        )


class AsyncDomainsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncDomainsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/Papr-ai/papr-pythonSDK#accessing-raw-response-data-eg-headers
        """
        return AsyncDomainsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncDomainsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/Papr-ai/papr-pythonSDK#with_streaming_response
        """
        return AsyncDomainsResourceWithStreamingResponse(self)

    @typing_extensions.deprecated("deprecated")
    async def create(
        self,
        *,
        description: str,
        domain_id: str,
        name: str,
        signals: Iterable[SignalFieldParam],
        catalog_config: Optional[domain_create_params.CatalogConfig] | Omit = omit,
        routing_config: Optional[GraphDomainRoutingConfigParam] | Omit = omit,
        signal_multipliers: Optional[Dict[str, float]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DomainCreateResponse:
        """
        Deprecated: use `POST /v1/embeddings/band-schemas`
        (client.embeddings.band_schemas).

        Args:
          description: What this domain models.

          domain_id: Custom id, e.g. 'acme:support_tickets:1.0.0'.

          name: Human-readable domain name.

          signals: Per-domain signal definitions.

          catalog_config: Catalog settings on a domain.

          routing_config: Domain-scoped CAESAR-VIII routing overrides (stored on graph_domains).

          signal_multipliers: Domain-level default signal weight multipliers. Applied automatically on every
              rerank/search request for this domain (unless the caller supplies their own
              signal_multipliers, which take priority). Keys are field names (e.g.
              'key_claim') or Hz-strings (e.g. '70.0'). Values: 0.0 = disable band, 1.0 =
              unchanged, 2.0 = 2× boost.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/graph/domains",
            body=await async_maybe_transform(
                {
                    "description": description,
                    "domain_id": domain_id,
                    "name": name,
                    "signals": signals,
                    "catalog_config": catalog_config,
                    "routing_config": routing_config,
                    "signal_multipliers": signal_multipliers,
                },
                domain_create_params.DomainCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DomainCreateResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def retrieve(
        self,
        domain_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DomainRetrieveResponse:
        """
        Deprecated: use `GET /v1/embeddings/band-schemas/{domain_id}`
        (client.embeddings.band_schemas).

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not domain_id:
            raise ValueError(f"Expected a non-empty value for `domain_id` but received {domain_id!r}")
        return await self._get(
            path_template("/v1/graph/domains/{domain_id}", domain_id=domain_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DomainRetrieveResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def update(
        self,
        domain_id: str,
        *,
        catalog_config: Optional[domain_update_params.CatalogConfig] | Omit = omit,
        description: Optional[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        routing_config: Optional[GraphDomainRoutingConfigParam] | Omit = omit,
        signal_multipliers: Optional[Dict[str, float]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DomainUpdateResponse:
        """
        Deprecated: use `PUT /v1/embeddings/band-schemas/{domain_id}`
        (client.embeddings.band_schemas).

        Args:
          catalog_config: Catalog settings on a domain.

          description: Updated description.

          name: Updated human-readable name.

          routing_config: Domain-scoped CAESAR-VIII routing overrides (stored on graph_domains).

          signal_multipliers: Replace the domain-level signal_multipliers entirely. Pass an empty dict {} to
              clear all multipliers. Omit the field to leave existing multipliers unchanged.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not domain_id:
            raise ValueError(f"Expected a non-empty value for `domain_id` but received {domain_id!r}")
        return await self._put(
            path_template("/v1/graph/domains/{domain_id}", domain_id=domain_id),
            body=await async_maybe_transform(
                {
                    "catalog_config": catalog_config,
                    "description": description,
                    "name": name,
                    "routing_config": routing_config,
                    "signal_multipliers": signal_multipliers,
                },
                domain_update_params.DomainUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DomainUpdateResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DomainListResponse:
        """
        Deprecated: use `GET /v1/embeddings/band-schemas`
        (client.embeddings.band_schemas).
        """
        return await self._get(
            "/v1/graph/domains",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DomainListResponse,
        )

    @typing_extensions.deprecated("deprecated")
    async def delete(
        self,
        domain_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DomainDeleteResponse:
        """
        Deprecated: use `DELETE /v1/embeddings/band-schemas/{domain_id}`
        (client.embeddings.band_schemas).

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not domain_id:
            raise ValueError(f"Expected a non-empty value for `domain_id` but received {domain_id!r}")
        return await self._delete(
            path_template("/v1/graph/domains/{domain_id}", domain_id=domain_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DomainDeleteResponse,
        )


class DomainsResourceWithRawResponse:
    def __init__(self, domains: DomainsResource) -> None:
        self._domains = domains

        self.create = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                domains.create,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                domains.retrieve,  # pyright: ignore[reportDeprecated],
            )
        )
        self.update = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                domains.update,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                domains.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.delete = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                domains.delete,  # pyright: ignore[reportDeprecated],
            )
        )


class AsyncDomainsResourceWithRawResponse:
    def __init__(self, domains: AsyncDomainsResource) -> None:
        self._domains = domains

        self.create = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                domains.create,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                domains.retrieve,  # pyright: ignore[reportDeprecated],
            )
        )
        self.update = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                domains.update,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                domains.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.delete = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                domains.delete,  # pyright: ignore[reportDeprecated],
            )
        )


class DomainsResourceWithStreamingResponse:
    def __init__(self, domains: DomainsResource) -> None:
        self._domains = domains

        self.create = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                domains.create,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                domains.retrieve,  # pyright: ignore[reportDeprecated],
            )
        )
        self.update = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                domains.update,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                domains.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.delete = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                domains.delete,  # pyright: ignore[reportDeprecated],
            )
        )


class AsyncDomainsResourceWithStreamingResponse:
    def __init__(self, domains: AsyncDomainsResource) -> None:
        self._domains = domains

        self.create = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                domains.create,  # pyright: ignore[reportDeprecated],
            )
        )
        self.retrieve = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                domains.retrieve,  # pyright: ignore[reportDeprecated],
            )
        )
        self.update = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                domains.update,  # pyright: ignore[reportDeprecated],
            )
        )
        self.list = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                domains.list,  # pyright: ignore[reportDeprecated],
            )
        )
        self.delete = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                domains.delete,  # pyright: ignore[reportDeprecated],
            )
        )
