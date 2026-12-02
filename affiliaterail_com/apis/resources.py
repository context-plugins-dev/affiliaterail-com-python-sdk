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
from ..errors.delete_v1_resources_by_id_error import (
    DeleteV1ResourcesByIdErrorBody,
    delete_v1_resources_by_id_error_mapper,
)
from ..errors.get_v1_resources_by_id_error import GetV1ResourcesByIdErrorBody, get_v1_resources_by_id_error_mapper
from ..errors.get_v1_resources_error import GetV1ResourcesErrorBody, get_v1_resources_error_mapper
from ..errors.post_v1_resources_by_id_error import PostV1ResourcesByIdErrorBody, post_v1_resources_by_id_error_mapper
from ..errors.post_v1_resources_error import PostV1ResourcesErrorBody, post_v1_resources_error_mapper
from ..models.deleted import Deleted
from ..models.resource import Resource
from ..models.resource_create import ResourceCreate, ResourceCreateDict
from ..models.resource_list import ResourceList
from ..models.resource_update import ResourceUpdate, ResourceUpdateDict
from ..models.unions.expand import Expand, ExpandDict
from ..models.unions.include import Include, IncludeDict
from ..server.server import Server


class Resources:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ResourcesWithRawResponse(client, server, auth)

    def delete_v1_resources_by_id(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Deleted:
        """Files also lose their stored blob, best effort.

        **Scope:** ``write``

        Args:
            id_: Prefixed id (``res_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.delete_v1_resources_by_id(id_, request_options=request_options))

    def get_v1_resources(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ResourceList:
        """Everything on the shelf, folders flattened onto each row. Empty ``group_ids`` and ``tag_ids`` mean every
        partner sees it.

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
            Resources

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_resources(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                request_options=request_options,
            ),
        )

    def get_v1_resources_by_id(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Resource:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``res_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The resource

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.get_v1_resources_by_id(id_, request_options=request_options))

    def post_v1_resources(
        self, body: ResourceCreate | ResourceCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Resource:
        """A link on the shelf, published straight away unless you say otherwise. File uploads happen in the dashboard.

        **Scope:** ``write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new resource

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_resources(body, request_options=request_options))

    def post_v1_resources_by_id(
        self,
        id_: str,
        body: ResourceUpdate | ResourceUpdateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Resource:
        """Title, folder, audience scoping and ``published``; ``url`` on links only. Moving folders puts the resource at
        the end of the new one.

        **Scope:** ``write``

        Args:
            id_: Prefixed id (``res_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The resource

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_resources_by_id(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> ResourcesWithRawResponse:
        return self._with_raw_response


class AsyncResources:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncResourcesWithRawResponse(client, server, auth)

    async def delete_v1_resources_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Deleted:
        """Files also lose their stored blob, best effort.

        **Scope:** ``write``

        Args:
            id_: Prefixed id (``res_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_v1_resources_by_id(id_, request_options=request_options))

    async def get_v1_resources(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ResourceList:
        """Everything on the shelf, folders flattened onto each row. Empty ``group_ids`` and ``tag_ids`` mean every
        partner sees it.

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
            Resources

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_resources(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                request_options=request_options,
            ),
        )

    async def get_v1_resources_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Resource:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``res_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The resource

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.get_v1_resources_by_id(id_, request_options=request_options))

    async def post_v1_resources(
        self, body: ResourceCreate | ResourceCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Resource:
        """A link on the shelf, published straight away unless you say otherwise. File uploads happen in the dashboard.

        **Scope:** ``write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new resource

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.post_v1_resources(body, request_options=request_options))

    async def post_v1_resources_by_id(
        self,
        id_: str,
        body: ResourceUpdate | ResourceUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Resource:
        """Title, folder, audience scoping and ``published``; ``url`` on links only. Moving folders puts the resource at
        the end of the new one.

        **Scope:** ``write``

        Args:
            id_: Prefixed id (``res_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The resource

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.post_v1_resources_by_id(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncResourcesWithRawResponse:
        return self._with_raw_response


class ResourcesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_v1_resources_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Deleted, DeleteV1ResourcesByIdErrorBody]:
        """Files also lose their stored blob, best effort.

        **Scope:** ``write``

        Args:
            id_: Prefixed id (``res_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/resources/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Deleted],
            error_mapper=delete_v1_resources_by_id_error_mapper,
            request_options=request_options,
        )

    def get_v1_resources(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ResourceList, GetV1ResourcesErrorBody]:
        """Everything on the shelf, folders flattened onto each row. Empty ``group_ids`` and ``tag_ids`` mean every
        partner sees it.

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
            url_template=self._server.default("/v1/resources"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[ResourceList],
            error_mapper=get_v1_resources_error_mapper,
            request_options=request_options,
        )

    def get_v1_resources_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Resource, GetV1ResourcesByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``res_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/resources/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Resource],
            error_mapper=get_v1_resources_by_id_error_mapper,
            request_options=request_options,
        )

    def post_v1_resources(
        self, body: ResourceCreate | ResourceCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Resource, PostV1ResourcesErrorBody]:
        """A link on the shelf, published straight away unless you say otherwise. File uploads happen in the dashboard.

        **Scope:** ``write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/resources"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResourceCreate | ResourceCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Resource],
            error_mapper=post_v1_resources_error_mapper,
            request_options=request_options,
        )

    def post_v1_resources_by_id(
        self,
        id_: str,
        body: ResourceUpdate | ResourceUpdateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Resource, PostV1ResourcesByIdErrorBody]:
        """Title, folder, audience scoping and ``published``; ``url`` on links only. Moving folders puts the resource at
        the end of the new one.

        **Scope:** ``write``

        Args:
            id_: Prefixed id (``res_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/resources/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResourceUpdate | ResourceUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Resource],
            error_mapper=post_v1_resources_by_id_error_mapper,
            request_options=request_options,
        )


class AsyncResourcesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_v1_resources_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Deleted, DeleteV1ResourcesByIdErrorBody]:
        """Files also lose their stored blob, best effort.

        **Scope:** ``write``

        Args:
            id_: Prefixed id (``res_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/resources/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Deleted],
            error_mapper=delete_v1_resources_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_v1_resources(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ResourceList, GetV1ResourcesErrorBody]:
        """Everything on the shelf, folders flattened onto each row. Empty ``group_ids`` and ``tag_ids`` mean every
        partner sees it.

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
            url_template=self._server.default("/v1/resources"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[ResourceList],
            error_mapper=get_v1_resources_error_mapper,
            request_options=request_options,
        )

    async def get_v1_resources_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Resource, GetV1ResourcesByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``res_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/resources/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Resource],
            error_mapper=get_v1_resources_by_id_error_mapper,
            request_options=request_options,
        )

    async def post_v1_resources(
        self, body: ResourceCreate | ResourceCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Resource, PostV1ResourcesErrorBody]:
        """A link on the shelf, published straight away unless you say otherwise. File uploads happen in the dashboard.

        **Scope:** ``write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/resources"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResourceCreate | ResourceCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Resource],
            error_mapper=post_v1_resources_error_mapper,
            request_options=request_options,
        )

    async def post_v1_resources_by_id(
        self,
        id_: str,
        body: ResourceUpdate | ResourceUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Resource, PostV1ResourcesByIdErrorBody]:
        """Title, folder, audience scoping and ``published``; ``url`` on links only. Moving folders puts the resource at
        the end of the new one.

        **Scope:** ``write``

        Args:
            id_: Prefixed id (``res_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/resources/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ResourceUpdate | ResourceUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Resource],
            error_mapper=post_v1_resources_by_id_error_mapper,
            request_options=request_options,
        )
