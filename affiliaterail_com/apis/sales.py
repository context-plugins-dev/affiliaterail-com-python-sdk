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
from ..errors.get_v1_sales_by_id_error import GetV1SalesByIdErrorBody, get_v1_sales_by_id_error_mapper
from ..errors.get_v1_sales_error import GetV1SalesErrorBody, get_v1_sales_error_mapper
from ..errors.post_v1_sales_by_id_refund_error import (
    PostV1SalesByIdRefundErrorBody,
    post_v1_sales_by_id_refund_error_mapper,
)
from ..errors.post_v1_sales_error import PostV1SalesErrorBody, post_v1_sales_error_mapper
from ..models.enums.refunded import RefundedOrStr
from ..models.refund_result import RefundResult
from ..models.sale import Sale
from ..models.sale_create import SaleCreate, SaleCreateDict
from ..models.sale_list import SaleList
from ..models.sale_with_outcome import SaleWithOutcome
from ..models.unions.expand import Expand, ExpandDict
from ..models.unions.include import Include, IncludeDict
from ..models.v1_sales_refund_request import V1SalesRefundRequest, V1SalesRefundRequestDict
from ..server.server import Server


class Sales:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SalesWithRawResponse(client, server, auth)

    def get_v1_sales(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        customer_id: str | None = None,
        occurred_after: str | None = None,
        occurred_before: str | None = None,
        refunded: RefundedOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SaleList:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, customer
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            customer_id: Value sent with the request.
            occurred_after: Value sent with the request.
            occurred_before: Value sent with the request.
            refunded: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sales

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_sales(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                partner_id=partner_id,
                customer_id=customer_id,
                occurred_after=occurred_after,
                occurred_before=occurred_before,
                refunded=refunded,
                request_options=request_options,
            ),
        )

    def get_v1_sales_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Sale:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``sale_…``)
            expand: Relations to embed: partner, customer
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The sale

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_sales_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    def post_v1_sales(
        self, body: SaleCreate | SaleCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> SaleWithOutcome:
        """Charge -> sale -> commission -> balance, atomically, through the same writer the processor webhooks use.
        Idempotent on ``external_charge_id``: sending the same charge twice returns the same sale with a 200 instead of
        a 201. ``amount_minor`` is gross; tax is subtracted before the rate when the program commissions on net revenue.
        The response says explicitly whether money followed: ``activity_outcome`` is ``commission_created`` or
        ``sale_recorded``, and a sale that paid nobody carries machine-readable ``warnings`` instead of failing the
        call. Customer auto-enrol runs on processor webhooks, not on this endpoint. Charge ids are unique per program,
        so another program using the same id never affects yours. A charge id already recorded in your program in the
        other mode (a test-mode id sent with a live key, or the reverse) answers 409 ``external_charge_id_taken`` with
        no sale fields.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Already recorded: the existing sale

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization external_charge_id_taken: the charge id is recorded in your program in the other mode The
                request was understood and refused Rate limited: see Retry-After ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.post_v1_sales(body, request_options=request_options))

    def post_v1_sales_by_id_refund(
        self,
        id_: str,
        *,
        body: V1SalesRefundRequest | V1SalesRefundRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RefundResult:
        """Voids the sale's unpaid commissions; an already-paid commission becomes a clawback against the partner's next
        balance. Replay-safe: refunding twice is a no-op.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``sale_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            What the refund did

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_sales_by_id_refund(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> SalesWithRawResponse:
        return self._with_raw_response


class AsyncSales:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSalesWithRawResponse(client, server, auth)

    async def get_v1_sales(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        customer_id: str | None = None,
        occurred_after: str | None = None,
        occurred_before: str | None = None,
        refunded: RefundedOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SaleList:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, customer
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            customer_id: Value sent with the request.
            occurred_after: Value sent with the request.
            occurred_before: Value sent with the request.
            refunded: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Sales

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_sales(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                partner_id=partner_id,
                customer_id=customer_id,
                occurred_after=occurred_after,
                occurred_before=occurred_before,
                refunded=refunded,
                request_options=request_options,
            ),
        )

    async def get_v1_sales_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Sale:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``sale_…``)
            expand: Relations to embed: partner, customer
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The sale

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_sales_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    async def post_v1_sales(
        self, body: SaleCreate | SaleCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SaleWithOutcome:
        """Charge -> sale -> commission -> balance, atomically, through the same writer the processor webhooks use.
        Idempotent on ``external_charge_id``: sending the same charge twice returns the same sale with a 200 instead of
        a 201. ``amount_minor`` is gross; tax is subtracted before the rate when the program commissions on net revenue.
        The response says explicitly whether money followed: ``activity_outcome`` is ``commission_created`` or
        ``sale_recorded``, and a sale that paid nobody carries machine-readable ``warnings`` instead of failing the
        call. Customer auto-enrol runs on processor webhooks, not on this endpoint. Charge ids are unique per program,
        so another program using the same id never affects yours. A charge id already recorded in your program in the
        other mode (a test-mode id sent with a live key, or the reverse) answers 409 ``external_charge_id_taken`` with
        no sale fields.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Already recorded: the existing sale

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization external_charge_id_taken: the charge id is recorded in your program in the other mode The
                request was understood and refused Rate limited: see Retry-After ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.post_v1_sales(body, request_options=request_options))

    async def post_v1_sales_by_id_refund(
        self,
        id_: str,
        *,
        body: V1SalesRefundRequest | V1SalesRefundRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RefundResult:
        """Voids the sale's unpaid commissions; an already-paid commission becomes a clawback against the partner's next
        balance. Replay-safe: refunding twice is a no-op.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``sale_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            What the refund did

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_sales_by_id_refund(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncSalesWithRawResponse:
        return self._with_raw_response


class SalesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_v1_sales(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        customer_id: str | None = None,
        occurred_after: str | None = None,
        occurred_before: str | None = None,
        refunded: RefundedOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SaleList, GetV1SalesErrorBody]:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, customer
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            customer_id: Value sent with the request.
            occurred_after: Value sent with the request.
            occurred_before: Value sent with the request.
            refunded: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/sales"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[str | None]("partner_id", partner_id),
                param[str | None]("customer_id", customer_id),
                param[str | None]("occurred_after", occurred_after),
                param[str | None]("occurred_before", occurred_before),
                param[RefundedOrStr | None]("refunded", refunded),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SaleList],
            error_mapper=get_v1_sales_error_mapper,
            request_options=request_options,
        )

    def get_v1_sales_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Sale, GetV1SalesByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``sale_…``)
            expand: Relations to embed: partner, customer
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/sales/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Sale],
            error_mapper=get_v1_sales_by_id_error_mapper,
            request_options=request_options,
        )

    def post_v1_sales(
        self, body: SaleCreate | SaleCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SaleWithOutcome, PostV1SalesErrorBody]:
        """Charge -> sale -> commission -> balance, atomically, through the same writer the processor webhooks use.
        Idempotent on ``external_charge_id``: sending the same charge twice returns the same sale with a 200 instead of
        a 201. ``amount_minor`` is gross; tax is subtracted before the rate when the program commissions on net revenue.
        The response says explicitly whether money followed: ``activity_outcome`` is ``commission_created`` or
        ``sale_recorded``, and a sale that paid nobody carries machine-readable ``warnings`` instead of failing the
        call. Customer auto-enrol runs on processor webhooks, not on this endpoint. Charge ids are unique per program,
        so another program using the same id never affects yours. A charge id already recorded in your program in the
        other mode (a test-mode id sent with a live key, or the reverse) answers 409 ``external_charge_id_taken`` with
        no sale fields.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/sales"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SaleCreate | SaleCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SaleWithOutcome],
            error_mapper=post_v1_sales_error_mapper,
            request_options=request_options,
        )

    def post_v1_sales_by_id_refund(
        self,
        id_: str,
        *,
        body: V1SalesRefundRequest | V1SalesRefundRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RefundResult, PostV1SalesByIdRefundErrorBody]:
        """Voids the sale's unpaid commissions; an already-paid commission becomes a clawback against the partner's next
        balance. Replay-safe: refunding twice is a no-op.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``sale_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/sales/{id}/refund"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SalesRefundRequest | V1SalesRefundRequestDict | None](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[RefundResult],
            error_mapper=post_v1_sales_by_id_refund_error_mapper,
            request_options=request_options,
        )


class AsyncSalesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_v1_sales(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        customer_id: str | None = None,
        occurred_after: str | None = None,
        occurred_before: str | None = None,
        refunded: RefundedOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SaleList, GetV1SalesErrorBody]:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, customer
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            customer_id: Value sent with the request.
            occurred_after: Value sent with the request.
            occurred_before: Value sent with the request.
            refunded: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/sales"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[str | None]("partner_id", partner_id),
                param[str | None]("customer_id", customer_id),
                param[str | None]("occurred_after", occurred_after),
                param[str | None]("occurred_before", occurred_before),
                param[RefundedOrStr | None]("refunded", refunded),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SaleList],
            error_mapper=get_v1_sales_error_mapper,
            request_options=request_options,
        )

    async def get_v1_sales_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Sale, GetV1SalesByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``sale_…``)
            expand: Relations to embed: partner, customer
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/sales/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Sale],
            error_mapper=get_v1_sales_by_id_error_mapper,
            request_options=request_options,
        )

    async def post_v1_sales(
        self, body: SaleCreate | SaleCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SaleWithOutcome, PostV1SalesErrorBody]:
        """Charge -> sale -> commission -> balance, atomically, through the same writer the processor webhooks use.
        Idempotent on ``external_charge_id``: sending the same charge twice returns the same sale with a 200 instead of
        a 201. ``amount_minor`` is gross; tax is subtracted before the rate when the program commissions on net revenue.
        The response says explicitly whether money followed: ``activity_outcome`` is ``commission_created`` or
        ``sale_recorded``, and a sale that paid nobody carries machine-readable ``warnings`` instead of failing the
        call. Customer auto-enrol runs on processor webhooks, not on this endpoint. Charge ids are unique per program,
        so another program using the same id never affects yours. A charge id already recorded in your program in the
        other mode (a test-mode id sent with a live key, or the reverse) answers 409 ``external_charge_id_taken`` with
        no sale fields.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/sales"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SaleCreate | SaleCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SaleWithOutcome],
            error_mapper=post_v1_sales_error_mapper,
            request_options=request_options,
        )

    async def post_v1_sales_by_id_refund(
        self,
        id_: str,
        *,
        body: V1SalesRefundRequest | V1SalesRefundRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RefundResult, PostV1SalesByIdRefundErrorBody]:
        """Voids the sale's unpaid commissions; an already-paid commission becomes a clawback against the partner's next
        balance. Replay-safe: refunding twice is a no-op.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``sale_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/sales/{id}/refund"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1SalesRefundRequest | V1SalesRefundRequestDict | None](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[RefundResult],
            error_mapper=post_v1_sales_by_id_refund_error_mapper,
            request_options=request_options,
        )
