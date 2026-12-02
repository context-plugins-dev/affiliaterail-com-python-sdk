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
from ..errors.delete_v1_coupons_by_id_error import DeleteV1CouponsByIdErrorBody, delete_v1_coupons_by_id_error_mapper
from ..errors.get_v1_coupons_by_id_error import GetV1CouponsByIdErrorBody, get_v1_coupons_by_id_error_mapper
from ..errors.get_v1_coupons_error import GetV1CouponsErrorBody, get_v1_coupons_error_mapper
from ..errors.post_v1_coupons_by_id_error import PostV1CouponsByIdErrorBody, post_v1_coupons_by_id_error_mapper
from ..errors.post_v1_coupons_error import PostV1CouponsErrorBody, post_v1_coupons_error_mapper
from ..models.coupon import Coupon
from ..models.coupon_create import CouponCreate, CouponCreateDict
from ..models.coupon_list import CouponList
from ..models.coupon_update import CouponUpdate, CouponUpdateDict
from ..models.deleted import Deleted
from ..models.unions.expand import Expand, ExpandDict
from ..models.unions.include import Include, IncludeDict
from ..server.server import Server


class Coupons:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CouponsWithRawResponse(client, server, auth)

    def delete_v1_coupons_by_id(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Deleted:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``cpn_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.delete_v1_coupons_by_id(id_, request_options=request_options))

    def get_v1_coupons(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CouponList:
        """Coupon codes are created by you in your payment processor and registered here so a checkout that used one is
        attributed to the partner.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, group
            include: Extras to include: stats
            partner_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Coupons

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_coupons(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                partner_id=partner_id,
                request_options=request_options,
            ),
        )

    def get_v1_coupons_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Coupon:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``cpn_…``)
            expand: Relations to embed: partner, group
            include: Extras to include: stats
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The coupon

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_coupons_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    def post_v1_coupons(
        self, body: CouponCreate | CouponCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Coupon:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new coupon

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_coupons(body, request_options=request_options))

    def post_v1_coupons_by_id(
        self, id_: str, body: CouponUpdate | CouponUpdateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Coupon:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``cpn_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated coupon

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_coupons_by_id(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> CouponsWithRawResponse:
        return self._with_raw_response


class AsyncCoupons:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCouponsWithRawResponse(client, server, auth)

    async def delete_v1_coupons_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Deleted:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``cpn_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_v1_coupons_by_id(id_, request_options=request_options))

    async def get_v1_coupons(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CouponList:
        """Coupon codes are created by you in your payment processor and registered here so a checkout that used one is
        attributed to the partner.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, group
            include: Extras to include: stats
            partner_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Coupons

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_coupons(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                partner_id=partner_id,
                request_options=request_options,
            ),
        )

    async def get_v1_coupons_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Coupon:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``cpn_…``)
            expand: Relations to embed: partner, group
            include: Extras to include: stats
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The coupon

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_coupons_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    async def post_v1_coupons(
        self, body: CouponCreate | CouponCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Coupon:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new coupon

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.post_v1_coupons(body, request_options=request_options))

    async def post_v1_coupons_by_id(
        self,
        id_: str,
        body: CouponUpdate | CouponUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Coupon:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``cpn_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated coupon

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.post_v1_coupons_by_id(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCouponsWithRawResponse:
        return self._with_raw_response


class CouponsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_v1_coupons_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Deleted, DeleteV1CouponsByIdErrorBody]:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``cpn_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/coupons/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Deleted],
            error_mapper=delete_v1_coupons_by_id_error_mapper,
            request_options=request_options,
        )

    def get_v1_coupons(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CouponList, GetV1CouponsErrorBody]:
        """Coupon codes are created by you in your payment processor and registered here so a checkout that used one is
        attributed to the partner.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, group
            include: Extras to include: stats
            partner_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/coupons"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[str | None]("partner_id", partner_id),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[CouponList],
            error_mapper=get_v1_coupons_error_mapper,
            request_options=request_options,
        )

    def get_v1_coupons_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Coupon, GetV1CouponsByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``cpn_…``)
            expand: Relations to embed: partner, group
            include: Extras to include: stats
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/coupons/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Coupon],
            error_mapper=get_v1_coupons_by_id_error_mapper,
            request_options=request_options,
        )

    def post_v1_coupons(
        self, body: CouponCreate | CouponCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Coupon, PostV1CouponsErrorBody]:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/coupons"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CouponCreate | CouponCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Coupon],
            error_mapper=post_v1_coupons_error_mapper,
            request_options=request_options,
        )

    def post_v1_coupons_by_id(
        self, id_: str, body: CouponUpdate | CouponUpdateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Coupon, PostV1CouponsByIdErrorBody]:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``cpn_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/coupons/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CouponUpdate | CouponUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Coupon],
            error_mapper=post_v1_coupons_by_id_error_mapper,
            request_options=request_options,
        )


class AsyncCouponsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_v1_coupons_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Deleted, DeleteV1CouponsByIdErrorBody]:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``cpn_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/coupons/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Deleted],
            error_mapper=delete_v1_coupons_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_v1_coupons(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CouponList, GetV1CouponsErrorBody]:
        """Coupon codes are created by you in your payment processor and registered here so a checkout that used one is
        attributed to the partner.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, group
            include: Extras to include: stats
            partner_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/coupons"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[str | None]("partner_id", partner_id),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[CouponList],
            error_mapper=get_v1_coupons_error_mapper,
            request_options=request_options,
        )

    async def get_v1_coupons_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Coupon, GetV1CouponsByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``cpn_…``)
            expand: Relations to embed: partner, group
            include: Extras to include: stats
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/coupons/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Coupon],
            error_mapper=get_v1_coupons_by_id_error_mapper,
            request_options=request_options,
        )

    async def post_v1_coupons(
        self, body: CouponCreate | CouponCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Coupon, PostV1CouponsErrorBody]:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/coupons"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CouponCreate | CouponCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Coupon],
            error_mapper=post_v1_coupons_error_mapper,
            request_options=request_options,
        )

    async def post_v1_coupons_by_id(
        self,
        id_: str,
        body: CouponUpdate | CouponUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Coupon, PostV1CouponsByIdErrorBody]:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``cpn_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/coupons/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CouponUpdate | CouponUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Coupon],
            error_mapper=post_v1_coupons_by_id_error_mapper,
            request_options=request_options,
        )
