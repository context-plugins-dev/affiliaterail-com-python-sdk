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
from ..errors.get_v1_payout_batches_by_id_error import (
    GetV1PayoutBatchesByIdErrorBody,
    get_v1_payout_batches_by_id_error_mapper,
)
from ..errors.get_v1_payout_batches_error import GetV1PayoutBatchesErrorBody, get_v1_payout_batches_error_mapper
from ..errors.post_v1_payout_batches_error import PostV1PayoutBatchesErrorBody, post_v1_payout_batches_error_mapper
from ..models.payout_batch import PayoutBatch
from ..models.payout_batch_create import PayoutBatchCreate, PayoutBatchCreateDict
from ..models.payout_batch_list import PayoutBatchList
from ..models.payout_batch_run import PayoutBatchRun
from ..models.unions.expand import Expand, ExpandDict
from ..models.unions.include import Include, IncludeDict
from ..server.server import Server


class PayoutBatches:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PayoutBatchesWithRawResponse(client, server, auth)

    def get_v1_payout_batches(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PayoutBatchList:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: No relations on this resource
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Batches

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_payout_batches(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                request_options=request_options,
            ),
        )

    def get_v1_payout_batches_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> PayoutBatch:
        """The payouts inside it are ``GET /v1/payouts?batch_id=…``.

        **Scope:** ``read``

        Args:
            id_: Prefixed id (``batch_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The batch

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.get_v1_payout_batches_by_id(id_, request_options=request_options))

    def post_v1_payout_batches(
        self, body: PayoutBatchCreate | PayoutBatchCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> PayoutBatchRun:
        """Turns every ``due`` commission up to ``period_end`` into payouts, one per partner per currency, netting
        clawbacks and applying the threshold, payout-method and tax-form checks. Idempotent per partner per month: a
        second run for the same month skips partners already paid and re-evaluates the not-eligible ones. Money does not
        move; this creates the payable set.

        **Scope:** ``payouts:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            What the run produced

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_payout_batches(body, request_options=request_options))

    @property
    def with_raw_response(self) -> PayoutBatchesWithRawResponse:
        return self._with_raw_response


class AsyncPayoutBatches:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPayoutBatchesWithRawResponse(client, server, auth)

    async def get_v1_payout_batches(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PayoutBatchList:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: No relations on this resource
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Batches

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_payout_batches(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                request_options=request_options,
            ),
        )

    async def get_v1_payout_batches_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> PayoutBatch:
        """The payouts inside it are ``GET /v1/payouts?batch_id=…``.

        **Scope:** ``read``

        Args:
            id_: Prefixed id (``batch_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The batch

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.get_v1_payout_batches_by_id(id_, request_options=request_options))

    async def post_v1_payout_batches(
        self,
        body: PayoutBatchCreate | PayoutBatchCreateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PayoutBatchRun:
        """Turns every ``due`` commission up to ``period_end`` into payouts, one per partner per currency, netting
        clawbacks and applying the threshold, payout-method and tax-form checks. Idempotent per partner per month: a
        second run for the same month skips partners already paid and re-evaluates the not-eligible ones. Money does not
        move; this creates the payable set.

        **Scope:** ``payouts:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            What the run produced

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.post_v1_payout_batches(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPayoutBatchesWithRawResponse:
        return self._with_raw_response


class PayoutBatchesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_v1_payout_batches(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PayoutBatchList, GetV1PayoutBatchesErrorBody]:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: No relations on this resource
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/payout_batches"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[PayoutBatchList],
            error_mapper=get_v1_payout_batches_error_mapper,
            request_options=request_options,
        )

    def get_v1_payout_batches_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[PayoutBatch, GetV1PayoutBatchesByIdErrorBody]:
        """The payouts inside it are ``GET /v1/payouts?batch_id=…``.

        **Scope:** ``read``

        Args:
            id_: Prefixed id (``batch_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/payout_batches/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[PayoutBatch],
            error_mapper=get_v1_payout_batches_by_id_error_mapper,
            request_options=request_options,
        )

    def post_v1_payout_batches(
        self, body: PayoutBatchCreate | PayoutBatchCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[PayoutBatchRun, PostV1PayoutBatchesErrorBody]:
        """Turns every ``due`` commission up to ``period_end`` into payouts, one per partner per currency, netting
        clawbacks and applying the threshold, payout-method and tax-form checks. Idempotent per partner per month: a
        second run for the same month skips partners already paid and re-evaluates the not-eligible ones. Money does not
        move; this creates the payable set.

        **Scope:** ``payouts:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/payout_batches"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PayoutBatchCreate | PayoutBatchCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[PayoutBatchRun],
            error_mapper=post_v1_payout_batches_error_mapper,
            request_options=request_options,
        )


class AsyncPayoutBatchesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_v1_payout_batches(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PayoutBatchList, GetV1PayoutBatchesErrorBody]:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: No relations on this resource
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/payout_batches"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[PayoutBatchList],
            error_mapper=get_v1_payout_batches_error_mapper,
            request_options=request_options,
        )

    async def get_v1_payout_batches_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[PayoutBatch, GetV1PayoutBatchesByIdErrorBody]:
        """The payouts inside it are ``GET /v1/payouts?batch_id=…``.

        **Scope:** ``read``

        Args:
            id_: Prefixed id (``batch_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/payout_batches/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[PayoutBatch],
            error_mapper=get_v1_payout_batches_by_id_error_mapper,
            request_options=request_options,
        )

    async def post_v1_payout_batches(
        self,
        body: PayoutBatchCreate | PayoutBatchCreateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PayoutBatchRun, PostV1PayoutBatchesErrorBody]:
        """Turns every ``due`` commission up to ``period_end`` into payouts, one per partner per currency, netting
        clawbacks and applying the threshold, payout-method and tax-form checks. Idempotent per partner per month: a
        second run for the same month skips partners already paid and re-evaluates the not-eligible ones. Money does not
        move; this creates the payable set.

        **Scope:** ``payouts:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/payout_batches"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PayoutBatchCreate | PayoutBatchCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[PayoutBatchRun],
            error_mapper=post_v1_payout_batches_error_mapper,
            request_options=request_options,
        )
