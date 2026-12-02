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
from ..errors.get_v1_risk_flags_by_id_error import GetV1RiskFlagsByIdErrorBody, get_v1_risk_flags_by_id_error_mapper
from ..errors.get_v1_risk_flags_error import GetV1RiskFlagsErrorBody, get_v1_risk_flags_error_mapper
from ..errors.post_v1_risk_flags_by_id_resolve_error import (
    PostV1RiskFlagsByIdResolveErrorBody,
    post_v1_risk_flags_by_id_resolve_error_mapper,
)
from ..models.enums.status1_affiliaterail_com_risk_api import Status1AffiliaterailComRiskApiOrStr
from ..models.risk_flag import RiskFlag
from ..models.risk_flag_list import RiskFlagList
from ..models.risk_flag_resolve import RiskFlagResolve, RiskFlagResolveDict
from ..server.server import Server


class Risk:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RiskWithRawResponse(client, server, auth)

    def get_v1_risk_flags(
        self,
        program_id: str,
        *,
        status: Status1AffiliaterailComRiskApiOrStr | None = None,
        partner_id: str | None = None,
        limit: str | None = None,
        offset: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RiskFlagList:
        """Highest severity first, newest first within one. ``evidence`` carries what the check saw. New flags are
        created by the risk checks, which run on plans with fraud monitoring; history stays readable on every plan.

        **Scope:** ``read``

        Args:
            program_id: Value sent with the request.
            status: Value sent with the request.
            partner_id: Value sent with the request.
            limit: 1 to 100, default 50
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Risk flags

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_risk_flags(
                program_id,
                status=status,
                partner_id=partner_id,
                limit=limit,
                offset=offset,
                request_options=request_options,
            ),
        )

    def get_v1_risk_flags_by_id(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> RiskFlag:
        """**Scope:** ``read``

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The risk flag

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.get_v1_risk_flags_by_id(id_, request_options=request_options))

    def post_v1_risk_flags_by_id_resolve(
        self,
        id_: str,
        body: RiskFlagResolve | RiskFlagResolveDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RiskFlag:
        """Closes the flag as ``resolved`` (acted on) or ``dismissed`` (false alarm). The note is required: it is the
        audit trail for why a fraud signal was waved through or acted on, and the change lands in the audit log naming
        your API key.

        **Scope:** ``write``

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The closed flag

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_risk_flags_by_id_resolve(id_, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> RiskWithRawResponse:
        return self._with_raw_response


class AsyncRisk:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRiskWithRawResponse(client, server, auth)

    async def get_v1_risk_flags(
        self,
        program_id: str,
        *,
        status: Status1AffiliaterailComRiskApiOrStr | None = None,
        partner_id: str | None = None,
        limit: str | None = None,
        offset: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RiskFlagList:
        """Highest severity first, newest first within one. ``evidence`` carries what the check saw. New flags are
        created by the risk checks, which run on plans with fraud monitoring; history stays readable on every plan.

        **Scope:** ``read``

        Args:
            program_id: Value sent with the request.
            status: Value sent with the request.
            partner_id: Value sent with the request.
            limit: 1 to 100, default 50
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Risk flags

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_risk_flags(
                program_id,
                status=status,
                partner_id=partner_id,
                limit=limit,
                offset=offset,
                request_options=request_options,
            ),
        )

    async def get_v1_risk_flags_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> RiskFlag:
        """**Scope:** ``read``

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The risk flag

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.get_v1_risk_flags_by_id(id_, request_options=request_options))

    async def post_v1_risk_flags_by_id_resolve(
        self,
        id_: str,
        body: RiskFlagResolve | RiskFlagResolveDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RiskFlag:
        """Closes the flag as ``resolved`` (acted on) or ``dismissed`` (false alarm). The note is required: it is the
        audit trail for why a fraud signal was waved through or acted on, and the change lands in the audit log naming
        your API key.

        **Scope:** ``write``

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The closed flag

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_risk_flags_by_id_resolve(id_, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncRiskWithRawResponse:
        return self._with_raw_response


class RiskWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_v1_risk_flags(
        self,
        program_id: str,
        *,
        status: Status1AffiliaterailComRiskApiOrStr | None = None,
        partner_id: str | None = None,
        limit: str | None = None,
        offset: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RiskFlagList, GetV1RiskFlagsErrorBody]:
        """Highest severity first, newest first within one. ``evidence`` carries what the check saw. New flags are
        created by the risk checks, which run on plans with fraud monitoring; history stays readable on every plan.

        **Scope:** ``read``

        Args:
            program_id: Value sent with the request.
            status: Value sent with the request.
            partner_id: Value sent with the request.
            limit: 1 to 100, default 50
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/risk_flags"),
            query_params=[
                param[str]("program_id", program_id),
                param[Status1AffiliaterailComRiskApiOrStr | None]("status", status),
                param[str | None]("partner_id", partner_id),
                param[str | None]("limit", limit),
                param[str | None]("offset", offset),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[RiskFlagList],
            error_mapper=get_v1_risk_flags_error_mapper,
            request_options=request_options,
        )

    def get_v1_risk_flags_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RiskFlag, GetV1RiskFlagsByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/risk_flags/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[RiskFlag],
            error_mapper=get_v1_risk_flags_by_id_error_mapper,
            request_options=request_options,
        )

    def post_v1_risk_flags_by_id_resolve(
        self,
        id_: str,
        body: RiskFlagResolve | RiskFlagResolveDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RiskFlag, PostV1RiskFlagsByIdResolveErrorBody]:
        """Closes the flag as ``resolved`` (acted on) or ``dismissed`` (false alarm). The note is required: it is the
        audit trail for why a fraud signal was waved through or acted on, and the change lands in the audit log naming
        your API key.

        **Scope:** ``write``

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/risk_flags/{id}/resolve"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RiskFlagResolve | RiskFlagResolveDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[RiskFlag],
            error_mapper=post_v1_risk_flags_by_id_resolve_error_mapper,
            request_options=request_options,
        )


class AsyncRiskWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_v1_risk_flags(
        self,
        program_id: str,
        *,
        status: Status1AffiliaterailComRiskApiOrStr | None = None,
        partner_id: str | None = None,
        limit: str | None = None,
        offset: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RiskFlagList, GetV1RiskFlagsErrorBody]:
        """Highest severity first, newest first within one. ``evidence`` carries what the check saw. New flags are
        created by the risk checks, which run on plans with fraud monitoring; history stays readable on every plan.

        **Scope:** ``read``

        Args:
            program_id: Value sent with the request.
            status: Value sent with the request.
            partner_id: Value sent with the request.
            limit: 1 to 100, default 50
            offset: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/risk_flags"),
            query_params=[
                param[str]("program_id", program_id),
                param[Status1AffiliaterailComRiskApiOrStr | None]("status", status),
                param[str | None]("partner_id", partner_id),
                param[str | None]("limit", limit),
                param[str | None]("offset", offset),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[RiskFlagList],
            error_mapper=get_v1_risk_flags_error_mapper,
            request_options=request_options,
        )

    async def get_v1_risk_flags_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RiskFlag, GetV1RiskFlagsByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/risk_flags/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[RiskFlag],
            error_mapper=get_v1_risk_flags_by_id_error_mapper,
            request_options=request_options,
        )

    async def post_v1_risk_flags_by_id_resolve(
        self,
        id_: str,
        body: RiskFlagResolve | RiskFlagResolveDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RiskFlag, PostV1RiskFlagsByIdResolveErrorBody]:
        """Closes the flag as ``resolved`` (acted on) or ``dismissed`` (false alarm). The note is required: it is the
        audit trail for why a fraud signal was waved through or acted on, and the change lands in the audit log naming
        your API key.

        **Scope:** ``write``

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/risk_flags/{id}/resolve"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RiskFlagResolve | RiskFlagResolveDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[RiskFlag],
            error_mapper=post_v1_risk_flags_by_id_resolve_error_mapper,
            request_options=request_options,
        )
