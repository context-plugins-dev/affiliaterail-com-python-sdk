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
from ..errors.delete_v1_groups_by_id_error import DeleteV1GroupsByIdErrorBody, delete_v1_groups_by_id_error_mapper
from ..errors.get_v1_groups_by_id_error import GetV1GroupsByIdErrorBody, get_v1_groups_by_id_error_mapper
from ..errors.get_v1_groups_error import GetV1GroupsErrorBody, get_v1_groups_error_mapper
from ..errors.post_v1_groups_by_id_error import PostV1GroupsByIdErrorBody, post_v1_groups_by_id_error_mapper
from ..errors.post_v1_groups_error import PostV1GroupsErrorBody, post_v1_groups_error_mapper
from ..models.deleted import Deleted
from ..models.group import Group
from ..models.group_create import GroupCreate, GroupCreateDict
from ..models.group_list import GroupList
from ..models.group_update import GroupUpdate, GroupUpdateDict
from ..models.unions.expand import Expand, ExpandDict
from ..models.unions.include import Include, IncludeDict
from ..server.server import Server


class Groups:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GroupsWithRawResponse(client, server, auth)

    def delete_v1_groups_by_id(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Deleted:
        """Partners in it are left without a group; commission rules scoped to it are deleted with it. The default group
        cannot be deleted.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``grp_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.delete_v1_groups_by_id(id_, request_options=request_options))

    def get_v1_groups(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GroupList:
        """A group is the commission and approval axis: commission rules scope to it. Presentation and tags are
        separate, so one group never has to carry seven concerns.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: No relations on this resource
            include: Extras to include: stats
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Groups

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_groups(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                request_options=request_options,
            ),
        )

    def get_v1_groups_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Group:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``grp_…``)
            expand: No relations on this resource
            include: Extras to include: stats
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The group

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_groups_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    def post_v1_groups(
        self, body: GroupCreate | GroupCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Group:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new group

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_groups(body, request_options=request_options))

    def post_v1_groups_by_id(
        self, id_: str, body: GroupUpdate | GroupUpdateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Group:
        """``is_default: true`` makes this the group new partners land in and clears the flag on the previous default.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``grp_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated group

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_groups_by_id(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> GroupsWithRawResponse:
        return self._with_raw_response


class AsyncGroups:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGroupsWithRawResponse(client, server, auth)

    async def delete_v1_groups_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Deleted:
        """Partners in it are left without a group; commission rules scoped to it are deleted with it. The default group
        cannot be deleted.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``grp_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_v1_groups_by_id(id_, request_options=request_options))

    async def get_v1_groups(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GroupList:
        """A group is the commission and approval axis: commission rules scope to it. Presentation and tags are
        separate, so one group never has to carry seven concerns.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: No relations on this resource
            include: Extras to include: stats
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Groups

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_groups(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                request_options=request_options,
            ),
        )

    async def get_v1_groups_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Group:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``grp_…``)
            expand: No relations on this resource
            include: Extras to include: stats
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The group

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_groups_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    async def post_v1_groups(
        self, body: GroupCreate | GroupCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Group:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new group

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.post_v1_groups(body, request_options=request_options))

    async def post_v1_groups_by_id(
        self, id_: str, body: GroupUpdate | GroupUpdateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Group:
        """``is_default: true`` makes this the group new partners land in and clears the flag on the previous default.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``grp_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated group

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.post_v1_groups_by_id(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncGroupsWithRawResponse:
        return self._with_raw_response


class GroupsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_v1_groups_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Deleted, DeleteV1GroupsByIdErrorBody]:
        """Partners in it are left without a group; commission rules scoped to it are deleted with it. The default group
        cannot be deleted.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``grp_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/groups/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Deleted],
            error_mapper=delete_v1_groups_by_id_error_mapper,
            request_options=request_options,
        )

    def get_v1_groups(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GroupList, GetV1GroupsErrorBody]:
        """A group is the commission and approval axis: commission rules scope to it. Presentation and tags are
        separate, so one group never has to carry seven concerns.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: No relations on this resource
            include: Extras to include: stats
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/groups"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[GroupList],
            error_mapper=get_v1_groups_error_mapper,
            request_options=request_options,
        )

    def get_v1_groups_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Group, GetV1GroupsByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``grp_…``)
            expand: No relations on this resource
            include: Extras to include: stats
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/groups/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Group],
            error_mapper=get_v1_groups_by_id_error_mapper,
            request_options=request_options,
        )

    def post_v1_groups(
        self, body: GroupCreate | GroupCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Group, PostV1GroupsErrorBody]:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/groups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupCreate | GroupCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Group],
            error_mapper=post_v1_groups_error_mapper,
            request_options=request_options,
        )

    def post_v1_groups_by_id(
        self, id_: str, body: GroupUpdate | GroupUpdateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Group, PostV1GroupsByIdErrorBody]:
        """``is_default: true`` makes this the group new partners land in and clears the flag on the previous default.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``grp_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/groups/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupUpdate | GroupUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Group],
            error_mapper=post_v1_groups_by_id_error_mapper,
            request_options=request_options,
        )


class AsyncGroupsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_v1_groups_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Deleted, DeleteV1GroupsByIdErrorBody]:
        """Partners in it are left without a group; commission rules scoped to it are deleted with it. The default group
        cannot be deleted.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``grp_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/groups/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Deleted],
            error_mapper=delete_v1_groups_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_v1_groups(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GroupList, GetV1GroupsErrorBody]:
        """A group is the commission and approval axis: commission rules scope to it. Presentation and tags are
        separate, so one group never has to carry seven concerns.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: No relations on this resource
            include: Extras to include: stats
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/groups"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[GroupList],
            error_mapper=get_v1_groups_error_mapper,
            request_options=request_options,
        )

    async def get_v1_groups_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Group, GetV1GroupsByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``grp_…``)
            expand: No relations on this resource
            include: Extras to include: stats
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/groups/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Group],
            error_mapper=get_v1_groups_by_id_error_mapper,
            request_options=request_options,
        )

    async def post_v1_groups(
        self, body: GroupCreate | GroupCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Group, PostV1GroupsErrorBody]:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/groups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupCreate | GroupCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Group],
            error_mapper=post_v1_groups_error_mapper,
            request_options=request_options,
        )

    async def post_v1_groups_by_id(
        self, id_: str, body: GroupUpdate | GroupUpdateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Group, PostV1GroupsByIdErrorBody]:
        """``is_default: true`` makes this the group new partners land in and clears the flag on the previous default.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``grp_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/groups/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GroupUpdate | GroupUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Group],
            error_mapper=post_v1_groups_by_id_error_mapper,
            request_options=request_options,
        )
