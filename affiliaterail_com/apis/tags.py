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
from ..errors.delete_v1_tags_by_id_error import DeleteV1TagsByIdErrorBody, delete_v1_tags_by_id_error_mapper
from ..errors.get_v1_tags_by_id_error import GetV1TagsByIdErrorBody, get_v1_tags_by_id_error_mapper
from ..errors.get_v1_tags_error import GetV1TagsErrorBody, get_v1_tags_error_mapper
from ..errors.post_v1_tags_by_id_error import PostV1TagsByIdErrorBody, post_v1_tags_by_id_error_mapper
from ..errors.post_v1_tags_error import PostV1TagsErrorBody, post_v1_tags_error_mapper
from ..models.deleted import Deleted
from ..models.tag_create import TagCreate, TagCreateDict
from ..models.tag_list import TagList
from ..models.tag_model import TagModel
from ..models.tag_update import TagUpdate, TagUpdateDict
from ..models.unions.expand import Expand, ExpandDict
from ..models.unions.include import Include, IncludeDict
from ..server.server import Server


class Tags:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TagsWithRawResponse(client, server, auth)

    def delete_v1_tags_by_id(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Deleted:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``tag_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.delete_v1_tags_by_id(id_, request_options=request_options))

    def get_v1_tags(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TagList:
        """Tags are the free second axis: commission rules, campaigns, notifications and resources can all target them.

        **Scope:** ``read``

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
            Tags

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_tags(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                request_options=request_options,
            ),
        )

    def get_v1_tags_by_id(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> TagModel:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``tag_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The tag

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.get_v1_tags_by_id(id_, request_options=request_options))

    def post_v1_tags(
        self, body: TagCreate | TagCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> TagModel:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new tag

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_tags(body, request_options=request_options))

    def post_v1_tags_by_id(
        self, id_: str, body: TagUpdate | TagUpdateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> TagModel:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``tag_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated tag

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_tags_by_id(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> TagsWithRawResponse:
        return self._with_raw_response


class AsyncTags:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTagsWithRawResponse(client, server, auth)

    async def delete_v1_tags_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Deleted:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``tag_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_v1_tags_by_id(id_, request_options=request_options))

    async def get_v1_tags(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TagList:
        """Tags are the free second axis: commission rules, campaigns, notifications and resources can all target them.

        **Scope:** ``read``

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
            Tags

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_tags(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                request_options=request_options,
            ),
        )

    async def get_v1_tags_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> TagModel:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``tag_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The tag

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.get_v1_tags_by_id(id_, request_options=request_options))

    async def post_v1_tags(
        self, body: TagCreate | TagCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> TagModel:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new tag

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.post_v1_tags(body, request_options=request_options))

    async def post_v1_tags_by_id(
        self, id_: str, body: TagUpdate | TagUpdateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> TagModel:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``tag_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated tag

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.post_v1_tags_by_id(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTagsWithRawResponse:
        return self._with_raw_response


class TagsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_v1_tags_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Deleted, DeleteV1TagsByIdErrorBody]:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``tag_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/tags/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Deleted],
            error_mapper=delete_v1_tags_by_id_error_mapper,
            request_options=request_options,
        )

    def get_v1_tags(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TagList, GetV1TagsErrorBody]:
        """Tags are the free second axis: commission rules, campaigns, notifications and resources can all target them.

        **Scope:** ``read``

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
            url_template=self._server.default("/v1/tags"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[TagList],
            error_mapper=get_v1_tags_error_mapper,
            request_options=request_options,
        )

    def get_v1_tags_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[TagModel, GetV1TagsByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``tag_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/tags/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[TagModel],
            error_mapper=get_v1_tags_by_id_error_mapper,
            request_options=request_options,
        )

    def post_v1_tags(
        self, body: TagCreate | TagCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[TagModel, PostV1TagsErrorBody]:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/tags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagCreate | TagCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[TagModel],
            error_mapper=post_v1_tags_error_mapper,
            request_options=request_options,
        )

    def post_v1_tags_by_id(
        self, id_: str, body: TagUpdate | TagUpdateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[TagModel, PostV1TagsByIdErrorBody]:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``tag_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/tags/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagUpdate | TagUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[TagModel],
            error_mapper=post_v1_tags_by_id_error_mapper,
            request_options=request_options,
        )


class AsyncTagsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_v1_tags_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Deleted, DeleteV1TagsByIdErrorBody]:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``tag_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/tags/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Deleted],
            error_mapper=delete_v1_tags_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_v1_tags(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TagList, GetV1TagsErrorBody]:
        """Tags are the free second axis: commission rules, campaigns, notifications and resources can all target them.

        **Scope:** ``read``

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
            url_template=self._server.default("/v1/tags"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[TagList],
            error_mapper=get_v1_tags_error_mapper,
            request_options=request_options,
        )

    async def get_v1_tags_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[TagModel, GetV1TagsByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``tag_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/tags/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[TagModel],
            error_mapper=get_v1_tags_by_id_error_mapper,
            request_options=request_options,
        )

    async def post_v1_tags(
        self, body: TagCreate | TagCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[TagModel, PostV1TagsErrorBody]:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/tags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagCreate | TagCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[TagModel],
            error_mapper=post_v1_tags_error_mapper,
            request_options=request_options,
        )

    async def post_v1_tags_by_id(
        self, id_: str, body: TagUpdate | TagUpdateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[TagModel, PostV1TagsByIdErrorBody]:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``tag_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/tags/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagUpdate | TagUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[TagModel],
            error_mapper=post_v1_tags_by_id_error_mapper,
            request_options=request_options,
        )
