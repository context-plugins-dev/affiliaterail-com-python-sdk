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
from ..errors.get_v1_applications_by_id_error import (
    GetV1ApplicationsByIdErrorBody,
    get_v1_applications_by_id_error_mapper,
)
from ..errors.get_v1_applications_error import GetV1ApplicationsErrorBody, get_v1_applications_error_mapper
from ..errors.post_v1_applications_by_id_approve_error import (
    PostV1ApplicationsByIdApproveErrorBody,
    post_v1_applications_by_id_approve_error_mapper,
)
from ..errors.post_v1_applications_by_id_reject_error import (
    PostV1ApplicationsByIdRejectErrorBody,
    post_v1_applications_by_id_reject_error_mapper,
)
from ..models.application import Application
from ..models.application_list import ApplicationList
from ..models.application_reject import ApplicationReject, ApplicationRejectDict
from ..models.enums.status import StatusOrStr
from ..models.unions.expand import Expand, ExpandDict
from ..models.unions.include import Include, IncludeDict
from ..server.server import Server


class Applications:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApplicationsWithRawResponse(client, server, auth)

    def get_v1_applications(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        status: StatusOrStr | None = None,
        partner_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApplicationList:
        """A real object with history: who applied, when, what they answered, who decided and why.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, group
            include: Nothing to include on this resource
            status: Value sent with the request.
            partner_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Applications

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_applications(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                status=status,
                partner_id=partner_id,
                request_options=request_options,
            ),
        )

    def get_v1_applications_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Application:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``app_…``)
            expand: Relations to embed: partner, group
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The application

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_applications_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    def post_v1_applications_by_id_approve(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Application:
        """The partner becomes active, the reviewer and time are recorded, ``application.approved`` and
        ``affiliate.confirmed`` fire, and the applicant gets the approval email with your overrides and sending domain.
        Refused when the application was already decided, or when your plan's revenue meter blocks new approvals.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``app_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The approved application

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_applications_by_id_approve(id_, request_options=request_options))

    def post_v1_applications_by_id_reject(
        self,
        id_: str,
        *,
        body: ApplicationReject | ApplicationRejectDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Application:
        """The partner is declined and told why: your ``reason`` reaches them word for word, and a blank one falls back
        to the program's default sentence. ``application.rejected`` fires.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``app_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The rejected application

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_applications_by_id_reject(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ApplicationsWithRawResponse:
        return self._with_raw_response


class AsyncApplications:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApplicationsWithRawResponse(client, server, auth)

    async def get_v1_applications(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        status: StatusOrStr | None = None,
        partner_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApplicationList:
        """A real object with history: who applied, when, what they answered, who decided and why.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, group
            include: Nothing to include on this resource
            status: Value sent with the request.
            partner_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Applications

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_applications(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                status=status,
                partner_id=partner_id,
                request_options=request_options,
            ),
        )

    async def get_v1_applications_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Application:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``app_…``)
            expand: Relations to embed: partner, group
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The application

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_applications_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    async def post_v1_applications_by_id_approve(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Application:
        """The partner becomes active, the reviewer and time are recorded, ``application.approved`` and
        ``affiliate.confirmed`` fire, and the applicant gets the approval email with your overrides and sending domain.
        Refused when the application was already decided, or when your plan's revenue meter blocks new approvals.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``app_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The approved application

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_applications_by_id_approve(id_, request_options=request_options)
        )

    async def post_v1_applications_by_id_reject(
        self,
        id_: str,
        *,
        body: ApplicationReject | ApplicationRejectDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Application:
        """The partner is declined and told why: your ``reason`` reaches them word for word, and a blank one falls back
        to the program's default sentence. ``application.rejected`` fires.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``app_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The rejected application

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_applications_by_id_reject(
                id_, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncApplicationsWithRawResponse:
        return self._with_raw_response


class ApplicationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_v1_applications(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        status: StatusOrStr | None = None,
        partner_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApplicationList, GetV1ApplicationsErrorBody]:
        """A real object with history: who applied, when, what they answered, who decided and why.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, group
            include: Nothing to include on this resource
            status: Value sent with the request.
            partner_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/applications"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[StatusOrStr | None]("status", status),
                param[str | None]("partner_id", partner_id),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[ApplicationList],
            error_mapper=get_v1_applications_error_mapper,
            request_options=request_options,
        )

    def get_v1_applications_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Application, GetV1ApplicationsByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``app_…``)
            expand: Relations to embed: partner, group
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/applications/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Application],
            error_mapper=get_v1_applications_by_id_error_mapper,
            request_options=request_options,
        )

    def post_v1_applications_by_id_approve(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Application, PostV1ApplicationsByIdApproveErrorBody]:
        """The partner becomes active, the reviewer and time are recorded, ``application.approved`` and
        ``affiliate.confirmed`` fire, and the applicant gets the approval email with your overrides and sending domain.
        Refused when the application was already decided, or when your plan's revenue meter blocks new approvals.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``app_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/applications/{id}/approve"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Application],
            error_mapper=post_v1_applications_by_id_approve_error_mapper,
            request_options=request_options,
        )

    def post_v1_applications_by_id_reject(
        self,
        id_: str,
        *,
        body: ApplicationReject | ApplicationRejectDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Application, PostV1ApplicationsByIdRejectErrorBody]:
        """The partner is declined and told why: your ``reason`` reaches them word for word, and a blank one falls back
        to the program's default sentence. ``application.rejected`` fires.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``app_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/applications/{id}/reject"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationReject | ApplicationRejectDict | None](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Application],
            error_mapper=post_v1_applications_by_id_reject_error_mapper,
            request_options=request_options,
        )


class AsyncApplicationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_v1_applications(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        status: StatusOrStr | None = None,
        partner_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApplicationList, GetV1ApplicationsErrorBody]:
        """A real object with history: who applied, when, what they answered, who decided and why.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, group
            include: Nothing to include on this resource
            status: Value sent with the request.
            partner_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/applications"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[StatusOrStr | None]("status", status),
                param[str | None]("partner_id", partner_id),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[ApplicationList],
            error_mapper=get_v1_applications_error_mapper,
            request_options=request_options,
        )

    async def get_v1_applications_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Application, GetV1ApplicationsByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``app_…``)
            expand: Relations to embed: partner, group
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/applications/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Application],
            error_mapper=get_v1_applications_by_id_error_mapper,
            request_options=request_options,
        )

    async def post_v1_applications_by_id_approve(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Application, PostV1ApplicationsByIdApproveErrorBody]:
        """The partner becomes active, the reviewer and time are recorded, ``application.approved`` and
        ``affiliate.confirmed`` fire, and the applicant gets the approval email with your overrides and sending domain.
        Refused when the application was already decided, or when your plan's revenue meter blocks new approvals.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``app_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/applications/{id}/approve"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Application],
            error_mapper=post_v1_applications_by_id_approve_error_mapper,
            request_options=request_options,
        )

    async def post_v1_applications_by_id_reject(
        self,
        id_: str,
        *,
        body: ApplicationReject | ApplicationRejectDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Application, PostV1ApplicationsByIdRejectErrorBody]:
        """The partner is declined and told why: your ``reason`` reaches them word for word, and a blank one falls back
        to the program's default sentence. ``application.rejected`` fires.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``app_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/applications/{id}/reject"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApplicationReject | ApplicationRejectDict | None](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Application],
            error_mapper=post_v1_applications_by_id_reject_error_mapper,
            request_options=request_options,
        )
