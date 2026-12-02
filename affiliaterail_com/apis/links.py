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
from ..errors.delete_v1_links_by_id_error import DeleteV1LinksByIdErrorBody, delete_v1_links_by_id_error_mapper
from ..errors.get_v1_links_by_id_error import GetV1LinksByIdErrorBody, get_v1_links_by_id_error_mapper
from ..errors.get_v1_links_error import GetV1LinksErrorBody, get_v1_links_error_mapper
from ..errors.post_v1_links_by_id_error import PostV1LinksByIdErrorBody, post_v1_links_by_id_error_mapper
from ..errors.post_v1_links_error import PostV1LinksErrorBody, post_v1_links_error_mapper
from ..models.deleted import Deleted
from ..models.link import Link
from ..models.link_create import LinkCreate, LinkCreateDict
from ..models.link_list import LinkList
from ..models.link_update import LinkUpdate, LinkUpdateDict
from ..models.unions.expand import Expand, ExpandDict
from ..models.unions.include import Include, IncludeDict
from ..server.server import Server


class Links:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LinksWithRawResponse(client, server, auth)

    def delete_v1_links_by_id(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Deleted:
        """The link stops being listed and cannot be retrieved again. The URL itself keeps redirecting for anyone still
        holding it, and its click history stays grouped under it, because deleting a link a partner has already
        published would break a promise they made to their own audience.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``lnk_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.delete_v1_links_by_id(id_, request_options=request_options))

    def get_v1_links(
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
    ) -> LinkList:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner
            include: Extras to include: stats
            partner_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Links

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_links(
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

    def get_v1_links_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Link:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``lnk_…``)
            expand: Relations to embed: partner
            include: Extras to include: stats
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The link

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_links_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    def post_v1_links(
        self, body: LinkCreate | LinkCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Link:
        """A destination plus a tracking value. The value defaults to the partner's handle; a custom value must be
        unique in the program.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new link

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_links(body, request_options=request_options))

    def post_v1_links_by_id(
        self, id_: str, body: LinkUpdate | LinkUpdateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Link:
        """Changing the destination never rewrites the tracking value: published links keep working.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``lnk_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated link

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_links_by_id(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> LinksWithRawResponse:
        return self._with_raw_response


class AsyncLinks:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLinksWithRawResponse(client, server, auth)

    async def delete_v1_links_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Deleted:
        """The link stops being listed and cannot be retrieved again. The URL itself keeps redirecting for anyone still
        holding it, and its click history stays grouped under it, because deleting a link a partner has already
        published would break a promise they made to their own audience.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``lnk_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_v1_links_by_id(id_, request_options=request_options))

    async def get_v1_links(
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
    ) -> LinkList:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner
            include: Extras to include: stats
            partner_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Links

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_links(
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

    async def get_v1_links_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Link:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``lnk_…``)
            expand: Relations to embed: partner
            include: Extras to include: stats
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The link

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_links_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    async def post_v1_links(
        self, body: LinkCreate | LinkCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Link:
        """A destination plus a tracking value. The value defaults to the partner's handle; a custom value must be
        unique in the program.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new link

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.post_v1_links(body, request_options=request_options))

    async def post_v1_links_by_id(
        self, id_: str, body: LinkUpdate | LinkUpdateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Link:
        """Changing the destination never rewrites the tracking value: published links keep working.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``lnk_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated link

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.post_v1_links_by_id(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLinksWithRawResponse:
        return self._with_raw_response


class LinksWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_v1_links_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Deleted, DeleteV1LinksByIdErrorBody]:
        """The link stops being listed and cannot be retrieved again. The URL itself keeps redirecting for anyone still
        holding it, and its click history stays grouped under it, because deleting a link a partner has already
        published would break a promise they made to their own audience.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``lnk_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/links/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Deleted],
            error_mapper=delete_v1_links_by_id_error_mapper,
            request_options=request_options,
        )

    def get_v1_links(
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
    ) -> ApiResult[LinkList, GetV1LinksErrorBody]:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner
            include: Extras to include: stats
            partner_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/links"),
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
            decoder=json_decoder[LinkList],
            error_mapper=get_v1_links_error_mapper,
            request_options=request_options,
        )

    def get_v1_links_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Link, GetV1LinksByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``lnk_…``)
            expand: Relations to embed: partner
            include: Extras to include: stats
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/links/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Link],
            error_mapper=get_v1_links_by_id_error_mapper,
            request_options=request_options,
        )

    def post_v1_links(
        self, body: LinkCreate | LinkCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Link, PostV1LinksErrorBody]:
        """A destination plus a tracking value. The value defaults to the partner's handle; a custom value must be
        unique in the program.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/links"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[LinkCreate | LinkCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Link],
            error_mapper=post_v1_links_error_mapper,
            request_options=request_options,
        )

    def post_v1_links_by_id(
        self, id_: str, body: LinkUpdate | LinkUpdateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Link, PostV1LinksByIdErrorBody]:
        """Changing the destination never rewrites the tracking value: published links keep working.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``lnk_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/links/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[LinkUpdate | LinkUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Link],
            error_mapper=post_v1_links_by_id_error_mapper,
            request_options=request_options,
        )


class AsyncLinksWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_v1_links_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Deleted, DeleteV1LinksByIdErrorBody]:
        """The link stops being listed and cannot be retrieved again. The URL itself keeps redirecting for anyone still
        holding it, and its click history stays grouped under it, because deleting a link a partner has already
        published would break a promise they made to their own audience.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``lnk_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/links/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Deleted],
            error_mapper=delete_v1_links_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_v1_links(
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
    ) -> ApiResult[LinkList, GetV1LinksErrorBody]:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner
            include: Extras to include: stats
            partner_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/links"),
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
            decoder=async_json_decoder[LinkList],
            error_mapper=get_v1_links_error_mapper,
            request_options=request_options,
        )

    async def get_v1_links_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Link, GetV1LinksByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``lnk_…``)
            expand: Relations to embed: partner
            include: Extras to include: stats
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/links/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Link],
            error_mapper=get_v1_links_by_id_error_mapper,
            request_options=request_options,
        )

    async def post_v1_links(
        self, body: LinkCreate | LinkCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Link, PostV1LinksErrorBody]:
        """A destination plus a tracking value. The value defaults to the partner's handle; a custom value must be
        unique in the program.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/links"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[LinkCreate | LinkCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Link],
            error_mapper=post_v1_links_error_mapper,
            request_options=request_options,
        )

    async def post_v1_links_by_id(
        self, id_: str, body: LinkUpdate | LinkUpdateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Link, PostV1LinksByIdErrorBody]:
        """Changing the destination never rewrites the tracking value: published links keep working.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``lnk_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/links/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[LinkUpdate | LinkUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Link],
            error_mapper=post_v1_links_by_id_error_mapper,
            request_options=request_options,
        )
