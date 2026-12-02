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
from ..errors.get_v1_payouts_by_id_error import GetV1PayoutsByIdErrorBody, get_v1_payouts_by_id_error_mapper
from ..errors.get_v1_payouts_error import GetV1PayoutsErrorBody, get_v1_payouts_error_mapper
from ..errors.post_v1_payouts_by_id_mark_paid_error import (
    PostV1PayoutsByIdMarkPaidErrorBody,
    post_v1_payouts_by_id_mark_paid_error_mapper,
)
from ..models.enums.status_affiliaterail_com_payouts_api import StatusAffiliaterailComPayoutsApiOrStr
from ..models.payout import Payout
from ..models.payout_list import PayoutList
from ..models.payout_mark_paid import PayoutMarkPaid, PayoutMarkPaidDict
from ..models.unions.expand import Expand, ExpandDict
from ..models.unions.include import Include, IncludeDict
from ..server.server import Server


class Payouts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PayoutsWithRawResponse(client, server, auth)

    def get_v1_payouts(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        batch_id: str | None = None,
        status: StatusAffiliaterailComPayoutsApiOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PayoutList:
        """``not_eligible`` payouts carry the reason in words. Nothing is dropped silently.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, batch
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            batch_id: Value sent with the request.
            status: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Payouts

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_payouts(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                partner_id=partner_id,
                batch_id=batch_id,
                status=status,
                request_options=request_options,
            ),
        )

    def get_v1_payouts_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Payout:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``pyt_…``)
            expand: Relations to embed: partner, batch
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The payout

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_payouts_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    def post_v1_payouts_by_id_mark_paid(
        self,
        id_: str,
        *,
        body: PayoutMarkPaid | PayoutMarkPaidDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Payout:
        """You paid it yourself, outside PayPal or Wise. Moves the commissions to ``paid`` and the money from due to
        paid. Allowed from ``pending`` and ``failed``; never while a rail has it in flight, never twice.

        **Scope:** ``payouts:write`` (or ``write``)

        Args:
            id_: Prefixed id (``pyt_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The payout

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_payouts_by_id_mark_paid(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> PayoutsWithRawResponse:
        return self._with_raw_response


class AsyncPayouts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPayoutsWithRawResponse(client, server, auth)

    async def get_v1_payouts(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        batch_id: str | None = None,
        status: StatusAffiliaterailComPayoutsApiOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PayoutList:
        """``not_eligible`` payouts carry the reason in words. Nothing is dropped silently.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, batch
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            batch_id: Value sent with the request.
            status: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Payouts

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_payouts(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                partner_id=partner_id,
                batch_id=batch_id,
                status=status,
                request_options=request_options,
            ),
        )

    async def get_v1_payouts_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Payout:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``pyt_…``)
            expand: Relations to embed: partner, batch
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The payout

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_payouts_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    async def post_v1_payouts_by_id_mark_paid(
        self,
        id_: str,
        *,
        body: PayoutMarkPaid | PayoutMarkPaidDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Payout:
        """You paid it yourself, outside PayPal or Wise. Moves the commissions to ``paid`` and the money from due to
        paid. Allowed from ``pending`` and ``failed``; never while a rail has it in flight, never twice.

        **Scope:** ``payouts:write`` (or ``write``)

        Args:
            id_: Prefixed id (``pyt_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The payout

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_payouts_by_id_mark_paid(
                id_, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPayoutsWithRawResponse:
        return self._with_raw_response


class PayoutsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_v1_payouts(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        batch_id: str | None = None,
        status: StatusAffiliaterailComPayoutsApiOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PayoutList, GetV1PayoutsErrorBody]:
        """``not_eligible`` payouts carry the reason in words. Nothing is dropped silently.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, batch
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            batch_id: Value sent with the request.
            status: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/payouts"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[str | None]("partner_id", partner_id),
                param[str | None]("batch_id", batch_id),
                param[StatusAffiliaterailComPayoutsApiOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[PayoutList],
            error_mapper=get_v1_payouts_error_mapper,
            request_options=request_options,
        )

    def get_v1_payouts_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Payout, GetV1PayoutsByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``pyt_…``)
            expand: Relations to embed: partner, batch
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/payouts/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Payout],
            error_mapper=get_v1_payouts_by_id_error_mapper,
            request_options=request_options,
        )

    def post_v1_payouts_by_id_mark_paid(
        self,
        id_: str,
        *,
        body: PayoutMarkPaid | PayoutMarkPaidDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Payout, PostV1PayoutsByIdMarkPaidErrorBody]:
        """You paid it yourself, outside PayPal or Wise. Moves the commissions to ``paid`` and the money from due to
        paid. Allowed from ``pending`` and ``failed``; never while a rail has it in flight, never twice.

        **Scope:** ``payouts:write`` (or ``write``)

        Args:
            id_: Prefixed id (``pyt_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/payouts/{id}/mark_paid"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PayoutMarkPaid | PayoutMarkPaidDict | None](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Payout],
            error_mapper=post_v1_payouts_by_id_mark_paid_error_mapper,
            request_options=request_options,
        )


class AsyncPayoutsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_v1_payouts(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        batch_id: str | None = None,
        status: StatusAffiliaterailComPayoutsApiOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PayoutList, GetV1PayoutsErrorBody]:
        """``not_eligible`` payouts carry the reason in words. Nothing is dropped silently.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, batch
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            batch_id: Value sent with the request.
            status: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/payouts"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[str | None]("partner_id", partner_id),
                param[str | None]("batch_id", batch_id),
                param[StatusAffiliaterailComPayoutsApiOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[PayoutList],
            error_mapper=get_v1_payouts_error_mapper,
            request_options=request_options,
        )

    async def get_v1_payouts_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Payout, GetV1PayoutsByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``pyt_…``)
            expand: Relations to embed: partner, batch
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/payouts/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Payout],
            error_mapper=get_v1_payouts_by_id_error_mapper,
            request_options=request_options,
        )

    async def post_v1_payouts_by_id_mark_paid(
        self,
        id_: str,
        *,
        body: PayoutMarkPaid | PayoutMarkPaidDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Payout, PostV1PayoutsByIdMarkPaidErrorBody]:
        """You paid it yourself, outside PayPal or Wise. Moves the commissions to ``paid`` and the money from due to
        paid. Allowed from ``pending`` and ``failed``; never while a rail has it in flight, never twice.

        **Scope:** ``payouts:write`` (or ``write``)

        Args:
            id_: Prefixed id (``pyt_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/payouts/{id}/mark_paid"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PayoutMarkPaid | PayoutMarkPaidDict | None](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Payout],
            error_mapper=post_v1_payouts_by_id_mark_paid_error_mapper,
            request_options=request_options,
        )
