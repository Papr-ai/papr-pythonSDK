# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from papr_memory import Papr, AsyncPapr
from tests.utils import assert_matches_type
from papr_memory.types.embeddings import (
    BandSchemaListResponse,
    BandSchemaCreateResponse,
    BandSchemaDeleteResponse,
    BandSchemaUpdateResponse,
    BandSchemaRetrieveResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestBandSchemas:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Papr) -> None:
        band_schema = client.embeddings.band_schemas.create(
            description="description",
            domain_id="domain_id",
            name="name",
            signals=[
                {
                    "description": "description",
                    "name": "name",
                }
            ],
        )
        assert_matches_type(BandSchemaCreateResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Papr) -> None:
        band_schema = client.embeddings.band_schemas.create(
            description="description",
            domain_id="domain_id",
            name="name",
            signals=[
                {
                    "description": "description",
                    "name": "name",
                    "allowed_values": ["string"],
                    "frequency_hz": 0,
                    "required": True,
                    "type": "enum",
                    "weight": 0,
                }
            ],
            catalog_config={
                "enabled": True,
                "refresh_every_n": 0,
            },
            routing_config={
                "caesar4_source": "caesar4_source",
                "ce_gate_min_phi": 0,
                "disabled_rules": ["string"],
                "egr_lambda_ce": 0,
                "enabled_rule_packs": ["string"],
                "enhanced_initial_source": "enhanced_initial_source",
                "holographic_floor": True,
                "threshold_overrides": {"foo": 0},
            },
            signal_multipliers={"foo": 0},
        )
        assert_matches_type(BandSchemaCreateResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Papr) -> None:
        response = client.embeddings.band_schemas.with_raw_response.create(
            description="description",
            domain_id="domain_id",
            name="name",
            signals=[
                {
                    "description": "description",
                    "name": "name",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        band_schema = response.parse()
        assert_matches_type(BandSchemaCreateResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Papr) -> None:
        with client.embeddings.band_schemas.with_streaming_response.create(
            description="description",
            domain_id="domain_id",
            name="name",
            signals=[
                {
                    "description": "description",
                    "name": "name",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            band_schema = response.parse()
            assert_matches_type(BandSchemaCreateResponse, band_schema, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Papr) -> None:
        band_schema = client.embeddings.band_schemas.retrieve(
            "domain_id",
        )
        assert_matches_type(BandSchemaRetrieveResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Papr) -> None:
        response = client.embeddings.band_schemas.with_raw_response.retrieve(
            "domain_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        band_schema = response.parse()
        assert_matches_type(BandSchemaRetrieveResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Papr) -> None:
        with client.embeddings.band_schemas.with_streaming_response.retrieve(
            "domain_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            band_schema = response.parse()
            assert_matches_type(BandSchemaRetrieveResponse, band_schema, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Papr) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `domain_id` but received ''"):
            client.embeddings.band_schemas.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Papr) -> None:
        band_schema = client.embeddings.band_schemas.update(
            domain_id="domain_id",
        )
        assert_matches_type(BandSchemaUpdateResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Papr) -> None:
        band_schema = client.embeddings.band_schemas.update(
            domain_id="domain_id",
            catalog_config={
                "enabled": True,
                "refresh_every_n": 0,
            },
            description="description",
            name="name",
            routing_config={
                "caesar4_source": "caesar4_source",
                "ce_gate_min_phi": 0,
                "disabled_rules": ["string"],
                "egr_lambda_ce": 0,
                "enabled_rule_packs": ["string"],
                "enhanced_initial_source": "enhanced_initial_source",
                "holographic_floor": True,
                "threshold_overrides": {"foo": 0},
            },
            signal_multipliers={"foo": 0},
        )
        assert_matches_type(BandSchemaUpdateResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Papr) -> None:
        response = client.embeddings.band_schemas.with_raw_response.update(
            domain_id="domain_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        band_schema = response.parse()
        assert_matches_type(BandSchemaUpdateResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Papr) -> None:
        with client.embeddings.band_schemas.with_streaming_response.update(
            domain_id="domain_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            band_schema = response.parse()
            assert_matches_type(BandSchemaUpdateResponse, band_schema, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Papr) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `domain_id` but received ''"):
            client.embeddings.band_schemas.with_raw_response.update(
                domain_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Papr) -> None:
        band_schema = client.embeddings.band_schemas.list()
        assert_matches_type(BandSchemaListResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Papr) -> None:
        response = client.embeddings.band_schemas.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        band_schema = response.parse()
        assert_matches_type(BandSchemaListResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Papr) -> None:
        with client.embeddings.band_schemas.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            band_schema = response.parse()
            assert_matches_type(BandSchemaListResponse, band_schema, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_delete(self, client: Papr) -> None:
        band_schema = client.embeddings.band_schemas.delete(
            "domain_id",
        )
        assert_matches_type(BandSchemaDeleteResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_delete(self, client: Papr) -> None:
        response = client.embeddings.band_schemas.with_raw_response.delete(
            "domain_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        band_schema = response.parse()
        assert_matches_type(BandSchemaDeleteResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_delete(self, client: Papr) -> None:
        with client.embeddings.band_schemas.with_streaming_response.delete(
            "domain_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            band_schema = response.parse()
            assert_matches_type(BandSchemaDeleteResponse, band_schema, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_delete(self, client: Papr) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `domain_id` but received ''"):
            client.embeddings.band_schemas.with_raw_response.delete(
                "",
            )


class TestAsyncBandSchemas:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncPapr) -> None:
        band_schema = await async_client.embeddings.band_schemas.create(
            description="description",
            domain_id="domain_id",
            name="name",
            signals=[
                {
                    "description": "description",
                    "name": "name",
                }
            ],
        )
        assert_matches_type(BandSchemaCreateResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncPapr) -> None:
        band_schema = await async_client.embeddings.band_schemas.create(
            description="description",
            domain_id="domain_id",
            name="name",
            signals=[
                {
                    "description": "description",
                    "name": "name",
                    "allowed_values": ["string"],
                    "frequency_hz": 0,
                    "required": True,
                    "type": "enum",
                    "weight": 0,
                }
            ],
            catalog_config={
                "enabled": True,
                "refresh_every_n": 0,
            },
            routing_config={
                "caesar4_source": "caesar4_source",
                "ce_gate_min_phi": 0,
                "disabled_rules": ["string"],
                "egr_lambda_ce": 0,
                "enabled_rule_packs": ["string"],
                "enhanced_initial_source": "enhanced_initial_source",
                "holographic_floor": True,
                "threshold_overrides": {"foo": 0},
            },
            signal_multipliers={"foo": 0},
        )
        assert_matches_type(BandSchemaCreateResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncPapr) -> None:
        response = await async_client.embeddings.band_schemas.with_raw_response.create(
            description="description",
            domain_id="domain_id",
            name="name",
            signals=[
                {
                    "description": "description",
                    "name": "name",
                }
            ],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        band_schema = await response.parse()
        assert_matches_type(BandSchemaCreateResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncPapr) -> None:
        async with async_client.embeddings.band_schemas.with_streaming_response.create(
            description="description",
            domain_id="domain_id",
            name="name",
            signals=[
                {
                    "description": "description",
                    "name": "name",
                }
            ],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            band_schema = await response.parse()
            assert_matches_type(BandSchemaCreateResponse, band_schema, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncPapr) -> None:
        band_schema = await async_client.embeddings.band_schemas.retrieve(
            "domain_id",
        )
        assert_matches_type(BandSchemaRetrieveResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncPapr) -> None:
        response = await async_client.embeddings.band_schemas.with_raw_response.retrieve(
            "domain_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        band_schema = await response.parse()
        assert_matches_type(BandSchemaRetrieveResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncPapr) -> None:
        async with async_client.embeddings.band_schemas.with_streaming_response.retrieve(
            "domain_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            band_schema = await response.parse()
            assert_matches_type(BandSchemaRetrieveResponse, band_schema, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncPapr) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `domain_id` but received ''"):
            await async_client.embeddings.band_schemas.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncPapr) -> None:
        band_schema = await async_client.embeddings.band_schemas.update(
            domain_id="domain_id",
        )
        assert_matches_type(BandSchemaUpdateResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncPapr) -> None:
        band_schema = await async_client.embeddings.band_schemas.update(
            domain_id="domain_id",
            catalog_config={
                "enabled": True,
                "refresh_every_n": 0,
            },
            description="description",
            name="name",
            routing_config={
                "caesar4_source": "caesar4_source",
                "ce_gate_min_phi": 0,
                "disabled_rules": ["string"],
                "egr_lambda_ce": 0,
                "enabled_rule_packs": ["string"],
                "enhanced_initial_source": "enhanced_initial_source",
                "holographic_floor": True,
                "threshold_overrides": {"foo": 0},
            },
            signal_multipliers={"foo": 0},
        )
        assert_matches_type(BandSchemaUpdateResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncPapr) -> None:
        response = await async_client.embeddings.band_schemas.with_raw_response.update(
            domain_id="domain_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        band_schema = await response.parse()
        assert_matches_type(BandSchemaUpdateResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncPapr) -> None:
        async with async_client.embeddings.band_schemas.with_streaming_response.update(
            domain_id="domain_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            band_schema = await response.parse()
            assert_matches_type(BandSchemaUpdateResponse, band_schema, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncPapr) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `domain_id` but received ''"):
            await async_client.embeddings.band_schemas.with_raw_response.update(
                domain_id="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncPapr) -> None:
        band_schema = await async_client.embeddings.band_schemas.list()
        assert_matches_type(BandSchemaListResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncPapr) -> None:
        response = await async_client.embeddings.band_schemas.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        band_schema = await response.parse()
        assert_matches_type(BandSchemaListResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncPapr) -> None:
        async with async_client.embeddings.band_schemas.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            band_schema = await response.parse()
            assert_matches_type(BandSchemaListResponse, band_schema, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_delete(self, async_client: AsyncPapr) -> None:
        band_schema = await async_client.embeddings.band_schemas.delete(
            "domain_id",
        )
        assert_matches_type(BandSchemaDeleteResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncPapr) -> None:
        response = await async_client.embeddings.band_schemas.with_raw_response.delete(
            "domain_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        band_schema = await response.parse()
        assert_matches_type(BandSchemaDeleteResponse, band_schema, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncPapr) -> None:
        async with async_client.embeddings.band_schemas.with_streaming_response.delete(
            "domain_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            band_schema = await response.parse()
            assert_matches_type(BandSchemaDeleteResponse, band_schema, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_delete(self, async_client: AsyncPapr) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `domain_id` but received ''"):
            await async_client.embeddings.band_schemas.with_raw_response.delete(
                "",
            )
