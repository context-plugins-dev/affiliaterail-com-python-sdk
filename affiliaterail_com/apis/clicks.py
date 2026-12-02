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
from ..errors.get_v1_clicks_by_id_error import GetV1ClicksByIdErrorBody, get_v1_clicks_by_id_error_mapper
from ..errors.get_v1_clicks_error import GetV1ClicksErrorBody, get_v1_clicks_error_mapper
from ..errors.post_v1_clicks_error import PostV1ClicksErrorBody, post_v1_clicks_error_mapper
from ..models.click import Click
from ..models.click_create import ClickCreate, ClickCreateDict
from ..models.click_list import ClickList
from ..models.unions.expand import Expand, ExpandDict
from ..models.unions.include import Include, IncludeDict
from ..server.server import Server


class Clicks:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ClicksWithRawResponse(client, server, auth)

    def get_v1_clicks(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        link_id: str | None = None,
        referral_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ClickList:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, link, referral
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            link_id: Value sent with the request.
            referral_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Clicks

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_clicks(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                partner_id=partner_id,
                link_id=link_id,
                referral_id=referral_id,
                request_options=request_options,
            ),
        )

    def get_v1_clicks_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Click:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``clk_…``)
            expand: Relations to embed: partner, link, referral
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The click

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_clicks_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    def post_v1_clicks(
        self, body: ClickCreate | ClickCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Click:
        """Server-side tracking: the same resolution ``rail.js`` uses (handle first, then custom link values). An
        unknown value is a 404, not a silent drop. The same ``visitor_token`` across clicks joins one referral.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The click, attached to its referral

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_clicks(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ClicksWithRawResponse:
        return self._with_raw_response


class AsyncClicks:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncClicksWithRawResponse(client, server, auth)

    async def get_v1_clicks(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        link_id: str | None = None,
        referral_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ClickList:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, link, referral
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            link_id: Value sent with the request.
            referral_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Clicks

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_clicks(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                partner_id=partner_id,
                link_id=link_id,
                referral_id=referral_id,
                request_options=request_options,
            ),
        )

    async def get_v1_clicks_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Click:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``clk_…``)
            expand: Relations to embed: partner, link, referral
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The click

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_clicks_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    async def post_v1_clicks(
        self, body: ClickCreate | ClickCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Click:
        """Server-side tracking: the same resolution ``rail.js`` uses (handle first, then custom link values). An
        unknown value is a 404, not a silent drop. The same ``visitor_token`` across clicks joins one referral.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The click, attached to its referral

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.post_v1_clicks(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncClicksWithRawResponse:
        return self._with_raw_response


class ClicksWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_v1_clicks(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        link_id: str | None = None,
        referral_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ClickList, GetV1ClicksErrorBody]:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, link, referral
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            link_id: Value sent with the request.
            referral_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/clicks"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[str | None]("partner_id", partner_id),
                param[str | None]("link_id", link_id),
                param[str | None]("referral_id", referral_id),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[ClickList],
            error_mapper=get_v1_clicks_error_mapper,
            request_options=request_options,
        )

    def get_v1_clicks_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Click, GetV1ClicksByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``clk_…``)
            expand: Relations to embed: partner, link, referral
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/clicks/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Click],
            error_mapper=get_v1_clicks_by_id_error_mapper,
            request_options=request_options,
        )

    def post_v1_clicks(
        self, body: ClickCreate | ClickCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Click, PostV1ClicksErrorBody]:
        """Server-side tracking: the same resolution ``rail.js`` uses (handle first, then custom link values). An
        unknown value is a 404, not a silent drop. The same ``visitor_token`` across clicks joins one referral.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/clicks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClickCreate | ClickCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Click],
            error_mapper=post_v1_clicks_error_mapper,
            request_options=request_options,
        )


class AsyncClicksWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_v1_clicks(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        link_id: str | None = None,
        referral_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ClickList, GetV1ClicksErrorBody]:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, link, referral
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            link_id: Value sent with the request.
            referral_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/clicks"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[str | None]("partner_id", partner_id),
                param[str | None]("link_id", link_id),
                param[str | None]("referral_id", referral_id),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[ClickList],
            error_mapper=get_v1_clicks_error_mapper,
            request_options=request_options,
        )

    async def get_v1_clicks_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Click, GetV1ClicksByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``clk_…``)
            expand: Relations to embed: partner, link, referral
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/clicks/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Click],
            error_mapper=get_v1_clicks_by_id_error_mapper,
            request_options=request_options,
        )

    async def post_v1_clicks(
        self, body: ClickCreate | ClickCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Click, PostV1ClicksErrorBody]:
        """Server-side tracking: the same resolution ``rail.js`` uses (handle first, then custom link values). An
        unknown value is a 404, not a silent drop. The same ``visitor_token`` across clicks joins one referral.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/clicks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClickCreate | ClickCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Click],
            error_mapper=post_v1_clicks_error_mapper,
            request_options=request_options,
        )
