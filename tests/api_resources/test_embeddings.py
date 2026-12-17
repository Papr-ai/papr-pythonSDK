# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from papr_memory import Papr, AsyncPapr
from tests.utils import assert_matches_type
from papr_memory.types import EmbeddingResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestEmbeddings:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Papr) -> None:
        embedding = client.embeddings.create(
            input=["def add(a, b): return a + b"],
            input_type="document",
        )
        assert_matches_type(EmbeddingResponse, embedding, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Papr) -> None:
        embedding = client.embeddings.create(
            input=["def add(a, b): return a + b"],
            input_type="document",
            band_schema_id="band_schema_id",
            instruction="Given a code search query, retrieve relevant code snippets",
            model="papr-embed-code-1-4b",
            reasoning={
                "effort": "low",
                "tier": "swift",
            },
            schema_id="schema_id",
            scoring="concat",
        )
        assert_matches_type(EmbeddingResponse, embedding, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Papr) -> None:
        response = client.embeddings.with_raw_response.create(
            input=["def add(a, b): return a + b"],
            input_type="document",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        embedding = response.parse()
        assert_matches_type(EmbeddingResponse, embedding, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Papr) -> None:
        with client.embeddings.with_streaming_response.create(
            input=["def add(a, b): return a + b"],
            input_type="document",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            embedding = response.parse()
            assert_matches_type(EmbeddingResponse, embedding, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncEmbeddings:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncPapr) -> None:
        embedding = await async_client.embeddings.create(
            input=["def add(a, b): return a + b"],
            input_type="document",
        )
        assert_matches_type(EmbeddingResponse, embedding, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncPapr) -> None:
        embedding = await async_client.embeddings.create(
            input=["def add(a, b): return a + b"],
            input_type="document",
            band_schema_id="band_schema_id",
            instruction="Given a code search query, retrieve relevant code snippets",
            model="papr-embed-code-1-4b",
            reasoning={
                "effort": "low",
                "tier": "swift",
            },
            schema_id="schema_id",
            scoring="concat",
        )
        assert_matches_type(EmbeddingResponse, embedding, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncPapr) -> None:
        response = await async_client.embeddings.with_raw_response.create(
            input=["def add(a, b): return a + b"],
            input_type="document",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        embedding = await response.parse()
        assert_matches_type(EmbeddingResponse, embedding, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncPapr) -> None:
        async with async_client.embeddings.with_streaming_response.create(
            input=["def add(a, b): return a + b"],
            input_type="document",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            embedding = await response.parse()
            assert_matches_type(EmbeddingResponse, embedding, path=["response"])

        assert cast(Any, response.is_closed) is True
