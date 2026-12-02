from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_v1_balances_by_id_error import GetV1BalancesByIdErrorBody, get_v1_balances_by_id_error_mapper
from ..errors.get_v1_balances_error import GetV1BalancesErrorBody, get_v1_balances_error_mapper
from ..models.balance import Balance
from ..models.balance_list import BalanceList
from ..models.unions.expand import Expand, ExpandDict
from ..models.unions.include import Include, IncludeDict
from ..server.server import Server


class Balances:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BalancesWithRawResponse(client, server, auth)

    def get_v1_balances(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        currency: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BalanceList:
        """One row per partner per currency: ``pending_minor`` (earned, inside the hold), ``due_minor`` (payable now),
        ``paid_minor`` (sent). Ordered by partner then currency; the cursor is a balance id.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            currency: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Balances

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_balances(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                partner_id=partner_id,
                currency=currency,
                request_options=request_options,
            ),
        )

    def get_v1_balances_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Balance:
        """**Scope:** ``read``

        Args:
            id_: Value sent with the request.
            expand: Relations to embed: partner
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The balance

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_balances_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> BalancesWithRawResponse:
        return self._with_raw_response


class AsyncBalances:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBalancesWithRawResponse(client, server, auth)

    async def get_v1_balances(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        currency: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BalanceList:
        """One row per partner per currency: ``pending_minor`` (earned, inside the hold), ``due_minor`` (payable now),
        ``paid_minor`` (sent). Ordered by partner then currency; the cursor is a balance id.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            currency: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Balances

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_balances(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                partner_id=partner_id,
                currency=currency,
                request_options=request_options,
            ),
        )

    async def get_v1_balances_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Balance:
        """**Scope:** ``read``

        Args:
            id_: Value sent with the request.
            expand: Relations to embed: partner
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The balance

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_balances_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncBalancesWithRawResponse:
        return self._with_raw_response


class BalancesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_v1_balances(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        currency: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BalanceList, GetV1BalancesErrorBody]:
        """One row per partner per currency: ``pending_minor`` (earned, inside the hold), ``due_minor`` (payable now),
        ``paid_minor`` (sent). Ordered by partner then currency; the cursor is a balance id.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            currency: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/balances"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[str | None]("partner_id", partner_id),
                param[str | None]("currency", currency),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[BalanceList],
            error_mapper=get_v1_balances_error_mapper,
            request_options=request_options,
        )

    def get_v1_balances_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Balance, GetV1BalancesByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Value sent with the request.
            expand: Relations to embed: partner
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/balances/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Balance],
            error_mapper=get_v1_balances_by_id_error_mapper,
            request_options=request_options,
        )


class AsyncBalancesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_v1_balances(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        currency: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BalanceList, GetV1BalancesErrorBody]:
        """One row per partner per currency: ``pending_minor`` (earned, inside the hold), ``due_minor`` (payable now),
        ``paid_minor`` (sent). Ordered by partner then currency; the cursor is a balance id.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            currency: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/balances"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[str | None]("partner_id", partner_id),
                param[str | None]("currency", currency),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[BalanceList],
            error_mapper=get_v1_balances_error_mapper,
            request_options=request_options,
        )

    async def get_v1_balances_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Balance, GetV1BalancesByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Value sent with the request.
            expand: Relations to embed: partner
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/balances/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Balance],
            error_mapper=get_v1_balances_by_id_error_mapper,
            request_options=request_options,
        )
