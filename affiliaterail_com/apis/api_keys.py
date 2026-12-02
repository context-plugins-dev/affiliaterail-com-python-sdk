from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.post_v1_inbound_signing_error import PostV1InboundSigningErrorBody, post_v1_inbound_signing_error_mapper
from ..models.inbound_signing import InboundSigning
from ..models.inbound_signing_update import InboundSigningUpdate, InboundSigningUpdateDict
from ..server.server import Server


class ApiKeys:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApiKeysWithRawResponse(client, server, auth)

    def post_v1_inbound_signing(
        self,
        body: InboundSigningUpdate | InboundSigningUpdateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InboundSigning:
        """Applies to the key making the call. With ``required: true``, every later request with this key must carry a
        valid ``Rail-Signature`` header: ``t=,v1=`` where the secret is the full API key string. Five-minute tolerance.
        ``required: false`` turns the requirement off; a signature sent voluntarily is always verified either way.

        **Scope:** ``write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The setting as stored

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_inbound_signing(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ApiKeysWithRawResponse:
        return self._with_raw_response


class AsyncApiKeys:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApiKeysWithRawResponse(client, server, auth)

    async def post_v1_inbound_signing(
        self,
        body: InboundSigningUpdate | InboundSigningUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InboundSigning:
        """Applies to the key making the call. With ``required: true``, every later request with this key must carry a
        valid ``Rail-Signature`` header: ``t=,v1=`` where the secret is the full API key string. Five-minute tolerance.
        ``required: false`` turns the requirement off; a signature sent voluntarily is always verified either way.

        **Scope:** ``write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The setting as stored

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.post_v1_inbound_signing(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncApiKeysWithRawResponse:
        return self._with_raw_response


class ApiKeysWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def post_v1_inbound_signing(
        self,
        body: InboundSigningUpdate | InboundSigningUpdateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InboundSigning, PostV1InboundSigningErrorBody]:
        """Applies to the key making the call. With ``required: true``, every later request with this key must carry a
        valid ``Rail-Signature`` header: ``t=,v1=`` where the secret is the full API key string. Five-minute tolerance.
        ``required: false`` turns the requirement off; a signature sent voluntarily is always verified either way.

        **Scope:** ``write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/inbound_signing"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InboundSigningUpdate | InboundSigningUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[InboundSigning],
            error_mapper=post_v1_inbound_signing_error_mapper,
            request_options=request_options,
        )


class AsyncApiKeysWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def post_v1_inbound_signing(
        self,
        body: InboundSigningUpdate | InboundSigningUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InboundSigning, PostV1InboundSigningErrorBody]:
        """Applies to the key making the call. With ``required: true``, every later request with this key must carry a
        valid ``Rail-Signature`` header: ``t=,v1=`` where the secret is the full API key string. Five-minute tolerance.
        ``required: false`` turns the requirement off; a signature sent voluntarily is always verified either way.

        **Scope:** ``write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/inbound_signing"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InboundSigningUpdate | InboundSigningUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[InboundSigning],
            error_mapper=post_v1_inbound_signing_error_mapper,
            request_options=request_options,
        )
