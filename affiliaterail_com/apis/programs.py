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
from ..errors.get_v1_programs_by_id_error import GetV1ProgramsByIdErrorBody, get_v1_programs_by_id_error_mapper
from ..errors.get_v1_programs_error import GetV1ProgramsErrorBody, get_v1_programs_error_mapper
from ..errors.post_v1_programs_by_id_error import PostV1ProgramsByIdErrorBody, post_v1_programs_by_id_error_mapper
from ..models.program import Program
from ..models.program_list import ProgramList
from ..models.program_update import ProgramUpdate, ProgramUpdateDict
from ..models.unions.expand import Expand, ExpandDict
from ..models.unions.include import Include, IncludeDict
from ..models.unions.include_get_v1_programs_by_id import IncludeGetV1ProgramsById, IncludeGetV1ProgramsByIdDict
from ..server.server import Server


class Programs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ProgramsWithRawResponse(client, server, auth)

    def get_v1_programs(
        self,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ProgramList:
        """Every program in your organization. The one list that does not take ``program_id``.

        **Scope:** ``read``

        Args:
            limit: Value sent with the request.
            starting_after: Value sent with the request.
            ending_before: Value sent with the request.
            include: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Programs

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_programs(
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                include=include,
                request_options=request_options,
            ),
        )

    def get_v1_programs_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: IncludeGetV1ProgramsById | IncludeGetV1ProgramsByIdDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Program:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``prg_…``)
            expand: No relations on this resource
            include: Extras to include: stats
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The program

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_programs_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    def post_v1_programs_by_id(
        self, id_: str, body: ProgramUpdate | ProgramUpdateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Program:
        """Settings a merchant can change from the API. Portal branding and processor connections stay in the app.

        **Scope:** ``write``

        Args:
            id_: Prefixed id (``prg_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated program

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_programs_by_id(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> ProgramsWithRawResponse:
        return self._with_raw_response


class AsyncPrograms:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncProgramsWithRawResponse(client, server, auth)

    async def get_v1_programs(
        self,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ProgramList:
        """Every program in your organization. The one list that does not take ``program_id``.

        **Scope:** ``read``

        Args:
            limit: Value sent with the request.
            starting_after: Value sent with the request.
            ending_before: Value sent with the request.
            include: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Programs

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_programs(
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                include=include,
                request_options=request_options,
            ),
        )

    async def get_v1_programs_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: IncludeGetV1ProgramsById | IncludeGetV1ProgramsByIdDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Program:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``prg_…``)
            expand: No relations on this resource
            include: Extras to include: stats
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The program

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_programs_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    async def post_v1_programs_by_id(
        self,
        id_: str,
        body: ProgramUpdate | ProgramUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Program:
        """Settings a merchant can change from the API. Portal branding and processor connections stay in the app.

        **Scope:** ``write``

        Args:
            id_: Prefixed id (``prg_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated program

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.post_v1_programs_by_id(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncProgramsWithRawResponse:
        return self._with_raw_response


class ProgramsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_v1_programs(
        self,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ProgramList, GetV1ProgramsErrorBody]:
        """Every program in your organization. The one list that does not take ``program_id``.

        **Scope:** ``read``

        Args:
            limit: Value sent with the request.
            starting_after: Value sent with the request.
            ending_before: Value sent with the request.
            include: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/programs"),
            query_params=[
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[ProgramList],
            error_mapper=get_v1_programs_error_mapper,
            request_options=request_options,
        )

    def get_v1_programs_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: IncludeGetV1ProgramsById | IncludeGetV1ProgramsByIdDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Program, GetV1ProgramsByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``prg_…``)
            expand: No relations on this resource
            include: Extras to include: stats
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/programs/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[IncludeGetV1ProgramsById | IncludeGetV1ProgramsByIdDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Program],
            error_mapper=get_v1_programs_by_id_error_mapper,
            request_options=request_options,
        )

    def post_v1_programs_by_id(
        self, id_: str, body: ProgramUpdate | ProgramUpdateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Program, PostV1ProgramsByIdErrorBody]:
        """Settings a merchant can change from the API. Portal branding and processor connections stay in the app.

        **Scope:** ``write``

        Args:
            id_: Prefixed id (``prg_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/programs/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProgramUpdate | ProgramUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Program],
            error_mapper=post_v1_programs_by_id_error_mapper,
            request_options=request_options,
        )


class AsyncProgramsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_v1_programs(
        self,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ProgramList, GetV1ProgramsErrorBody]:
        """Every program in your organization. The one list that does not take ``program_id``.

        **Scope:** ``read``

        Args:
            limit: Value sent with the request.
            starting_after: Value sent with the request.
            ending_before: Value sent with the request.
            include: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/programs"),
            query_params=[
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[ProgramList],
            error_mapper=get_v1_programs_error_mapper,
            request_options=request_options,
        )

    async def get_v1_programs_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: IncludeGetV1ProgramsById | IncludeGetV1ProgramsByIdDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Program, GetV1ProgramsByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``prg_…``)
            expand: No relations on this resource
            include: Extras to include: stats
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/programs/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[IncludeGetV1ProgramsById | IncludeGetV1ProgramsByIdDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Program],
            error_mapper=get_v1_programs_by_id_error_mapper,
            request_options=request_options,
        )

    async def post_v1_programs_by_id(
        self,
        id_: str,
        body: ProgramUpdate | ProgramUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Program, PostV1ProgramsByIdErrorBody]:
        """Settings a merchant can change from the API. Portal branding and processor connections stay in the app.

        **Scope:** ``write``

        Args:
            id_: Prefixed id (``prg_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/programs/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ProgramUpdate | ProgramUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Program],
            error_mapper=post_v1_programs_by_id_error_mapper,
            request_options=request_options,
        )
