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
from ..errors.delete_v1_webhook_endpoints_by_id_error import (
    DeleteV1WebhookEndpointsByIdErrorBody,
    delete_v1_webhook_endpoints_by_id_error_mapper,
)
from ..errors.get_v1_webhook_endpoints_by_id_deliveries_error import (
    GetV1WebhookEndpointsByIdDeliveriesErrorBody,
    get_v1_webhook_endpoints_by_id_deliveries_error_mapper,
)
from ..errors.get_v1_webhook_endpoints_by_id_error import (
    GetV1WebhookEndpointsByIdErrorBody,
    get_v1_webhook_endpoints_by_id_error_mapper,
)
from ..errors.get_v1_webhook_endpoints_error import (
    GetV1WebhookEndpointsErrorBody,
    get_v1_webhook_endpoints_error_mapper,
)
from ..errors.get_v1_webhook_events_error import GetV1WebhookEventsErrorBody, get_v1_webhook_events_error_mapper
from ..errors.post_v1_webhook_deliveries_by_id_replay_error import (
    PostV1WebhookDeliveriesByIdReplayErrorBody,
    post_v1_webhook_deliveries_by_id_replay_error_mapper,
)
from ..errors.post_v1_webhook_endpoints_by_id_error import (
    PostV1WebhookEndpointsByIdErrorBody,
    post_v1_webhook_endpoints_by_id_error_mapper,
)
from ..errors.post_v1_webhook_endpoints_by_id_ping_error import (
    PostV1WebhookEndpointsByIdPingErrorBody,
    post_v1_webhook_endpoints_by_id_ping_error_mapper,
)
from ..errors.post_v1_webhook_endpoints_by_id_rotate_secret_error import (
    PostV1WebhookEndpointsByIdRotateSecretErrorBody,
    post_v1_webhook_endpoints_by_id_rotate_secret_error_mapper,
)
from ..errors.post_v1_webhook_endpoints_error import (
    PostV1WebhookEndpointsErrorBody,
    post_v1_webhook_endpoints_error_mapper,
)
from ..models.deleted import Deleted
from ..models.unions.expand import Expand, ExpandDict
from ..models.unions.include import Include, IncludeDict
from ..models.v1_webhook_deliveries_replay_response import V1WebhookDeliveriesReplayResponse
from ..models.v1_webhook_endpoints_deliveries_response import V1WebhookEndpointsDeliveriesResponse
from ..models.v1_webhook_endpoints_ping_request import V1WebhookEndpointsPingRequest, V1WebhookEndpointsPingRequestDict
from ..models.v1_webhook_endpoints_ping_response import V1WebhookEndpointsPingResponse
from ..models.v1_webhook_events_response import V1WebhookEventsResponse
from ..models.webhook_endpoint import WebhookEndpoint
from ..models.webhook_endpoint_create import WebhookEndpointCreate, WebhookEndpointCreateDict
from ..models.webhook_endpoint_list import WebhookEndpointList
from ..models.webhook_endpoint_update import WebhookEndpointUpdate, WebhookEndpointUpdateDict
from ..server.server import Server


class WebhookEndpoints:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WebhookEndpointsWithRawResponse(client, server, auth)

    def delete_v1_webhook_endpoints_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Deleted:
        """**Scope:** ``webhooks:write`` (or ``write``)

        Args:
            id_: Prefixed id (``whe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.delete_v1_webhook_endpoints_by_id(id_, request_options=request_options))

    def get_v1_webhook_endpoints(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WebhookEndpointList:
        """The event catalogue, payload examples and signature verification are published at
        https://app.affiliaterail.com/webhooks/llms.txt.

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
            Endpoints

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_webhook_endpoints(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                request_options=request_options,
            ),
        )

    def get_v1_webhook_endpoints_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> WebhookEndpoint:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``whe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The endpoint

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.get_v1_webhook_endpoints_by_id(id_, request_options=request_options))

    def get_v1_webhook_endpoints_by_id_deliveries(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> V1WebhookEndpointsDeliveriesResponse:
        """The last 50 attempts: status, attempt count, response code, and the exact body we sent.

        **Scope:** ``read``

        Args:
            id_: Prefixed id (``whe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deliveries, newest first

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_webhook_endpoints_by_id_deliveries(id_, request_options=request_options)
        )

    def get_v1_webhook_events(self, *, request_options: RequestOptionsOrDict | None = None) -> V1WebhookEventsResponse:
        """Every event type an endpoint can subscribe to, with a description and an example payload.

        **Scope:** ``read``

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Event types

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.get_v1_webhook_events(request_options=request_options))

    def post_v1_webhook_deliveries_by_id_replay(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> V1WebhookDeliveriesReplayResponse:
        """Queues a fresh delivery carrying the original payload and the original ``webhook-id``, so a consumer that
        de-duplicates is unaffected. The original log row stays exactly as it was.

        **Scope:** ``webhooks:write`` (or ``write``)

        Args:
            id_: Prefixed id (``whd_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The queued replay

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_webhook_deliveries_by_id_replay(id_, request_options=request_options)
        )

    def post_v1_webhook_endpoints(
        self,
        body: WebhookEndpointCreate | WebhookEndpointCreateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WebhookEndpoint:
        """HTTPS, public address only. The response carries ``secret`` exactly once.

        **Scope:** ``webhooks:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new endpoint, with its secret

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_webhook_endpoints(body, request_options=request_options))

    def post_v1_webhook_endpoints_by_id(
        self,
        id_: str,
        body: WebhookEndpointUpdate | WebhookEndpointUpdateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WebhookEndpoint:
        """**Scope:** ``webhooks:write`` (or ``write``)

        Args:
            id_: Prefixed id (``whe_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated endpoint

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_webhook_endpoints_by_id(id_, body, request_options=request_options)
        )

    def post_v1_webhook_endpoints_by_id_ping(
        self,
        id_: str,
        *,
        body: V1WebhookEndpointsPingRequest | V1WebhookEndpointsPingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1WebhookEndpointsPingResponse:
        """Delivers a sample event to the endpoint right now, once, and reports what came back. If it can't be sent from
        here straight away, ``outcome`` is ``pending`` and ``response_status`` is null: the delivery is queued and goes
        out within five minutes, and its result appears in the delivery log. The delivery lands in the log like any
        other, so you can see exactly what was sent, and it carries both signature schemes.

        **Scope:** ``webhooks:write`` (or ``write``)

        Args:
            id_: Prefixed id (``whe_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            What the one attempt did

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_webhook_endpoints_by_id_ping(
                id_, body=body, request_options=request_options
            ),
        )

    def post_v1_webhook_endpoints_by_id_rotate_secret(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> WebhookEndpoint:
        """Deliveries after this call are signed with the new secret, and with the old one as well for 24 hours (two
        ``v1=`` entries in ``Rail-Signature``), so you can swap at your own pace.

        **Scope:** ``webhooks:write`` (or ``write``)

        Args:
            id_: Prefixed id (``whe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The endpoint, with its new secret

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_webhook_endpoints_by_id_rotate_secret(id_, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> WebhookEndpointsWithRawResponse:
        return self._with_raw_response


class AsyncWebhookEndpoints:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWebhookEndpointsWithRawResponse(client, server, auth)

    async def delete_v1_webhook_endpoints_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Deleted:
        """**Scope:** ``webhooks:write`` (or ``write``)

        Args:
            id_: Prefixed id (``whe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_v1_webhook_endpoints_by_id(id_, request_options=request_options)
        )

    async def get_v1_webhook_endpoints(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WebhookEndpointList:
        """The event catalogue, payload examples and signature verification are published at
        https://app.affiliaterail.com/webhooks/llms.txt.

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
            Endpoints

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_webhook_endpoints(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                request_options=request_options,
            ),
        )

    async def get_v1_webhook_endpoints_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> WebhookEndpoint:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``whe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The endpoint

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_webhook_endpoints_by_id(id_, request_options=request_options)
        )

    async def get_v1_webhook_endpoints_by_id_deliveries(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> V1WebhookEndpointsDeliveriesResponse:
        """The last 50 attempts: status, attempt count, response code, and the exact body we sent.

        **Scope:** ``read``

        Args:
            id_: Prefixed id (``whe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deliveries, newest first

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_webhook_endpoints_by_id_deliveries(
                id_, request_options=request_options
            ),
        )

    async def get_v1_webhook_events(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> V1WebhookEventsResponse:
        """Every event type an endpoint can subscribe to, with a description and an example payload.

        **Scope:** ``read``

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Event types

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.get_v1_webhook_events(request_options=request_options))

    async def post_v1_webhook_deliveries_by_id_replay(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> V1WebhookDeliveriesReplayResponse:
        """Queues a fresh delivery carrying the original payload and the original ``webhook-id``, so a consumer that
        de-duplicates is unaffected. The original log row stays exactly as it was.

        **Scope:** ``webhooks:write`` (or ``write``)

        Args:
            id_: Prefixed id (``whd_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The queued replay

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_webhook_deliveries_by_id_replay(id_, request_options=request_options)
        )

    async def post_v1_webhook_endpoints(
        self,
        body: WebhookEndpointCreate | WebhookEndpointCreateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WebhookEndpoint:
        """HTTPS, public address only. The response carries ``secret`` exactly once.

        **Scope:** ``webhooks:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new endpoint, with its secret

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.post_v1_webhook_endpoints(body, request_options=request_options))

    async def post_v1_webhook_endpoints_by_id(
        self,
        id_: str,
        body: WebhookEndpointUpdate | WebhookEndpointUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WebhookEndpoint:
        """**Scope:** ``webhooks:write`` (or ``write``)

        Args:
            id_: Prefixed id (``whe_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated endpoint

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_webhook_endpoints_by_id(id_, body, request_options=request_options)
        )

    async def post_v1_webhook_endpoints_by_id_ping(
        self,
        id_: str,
        *,
        body: V1WebhookEndpointsPingRequest | V1WebhookEndpointsPingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1WebhookEndpointsPingResponse:
        """Delivers a sample event to the endpoint right now, once, and reports what came back. If it can't be sent from
        here straight away, ``outcome`` is ``pending`` and ``response_status`` is null: the delivery is queued and goes
        out within five minutes, and its result appears in the delivery log. The delivery lands in the log like any
        other, so you can see exactly what was sent, and it carries both signature schemes.

        **Scope:** ``webhooks:write`` (or ``write``)

        Args:
            id_: Prefixed id (``whe_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            What the one attempt did

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_webhook_endpoints_by_id_ping(
                id_, body=body, request_options=request_options
            ),
        )

    async def post_v1_webhook_endpoints_by_id_rotate_secret(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> WebhookEndpoint:
        """Deliveries after this call are signed with the new secret, and with the old one as well for 24 hours (two
        ``v1=`` entries in ``Rail-Signature``), so you can swap at your own pace.

        **Scope:** ``webhooks:write`` (or ``write``)

        Args:
            id_: Prefixed id (``whe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The endpoint, with its new secret

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_webhook_endpoints_by_id_rotate_secret(
                id_, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncWebhookEndpointsWithRawResponse:
        return self._with_raw_response


class WebhookEndpointsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_v1_webhook_endpoints_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Deleted, DeleteV1WebhookEndpointsByIdErrorBody]:
        """**Scope:** ``webhooks:write`` (or ``write``)

        Args:
            id_: Prefixed id (``whe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/webhook_endpoints/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Deleted],
            error_mapper=delete_v1_webhook_endpoints_by_id_error_mapper,
            request_options=request_options,
        )

    def get_v1_webhook_endpoints(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhookEndpointList, GetV1WebhookEndpointsErrorBody]:
        """The event catalogue, payload examples and signature verification are published at
        https://app.affiliaterail.com/webhooks/llms.txt.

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
            url_template=self._server.default("/v1/webhook_endpoints"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[WebhookEndpointList],
            error_mapper=get_v1_webhook_endpoints_error_mapper,
            request_options=request_options,
        )

    def get_v1_webhook_endpoints_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[WebhookEndpoint, GetV1WebhookEndpointsByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``whe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/webhook_endpoints/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[WebhookEndpoint],
            error_mapper=get_v1_webhook_endpoints_by_id_error_mapper,
            request_options=request_options,
        )

    def get_v1_webhook_endpoints_by_id_deliveries(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[V1WebhookEndpointsDeliveriesResponse, GetV1WebhookEndpointsByIdDeliveriesErrorBody]:
        """The last 50 attempts: status, attempt count, response code, and the exact body we sent.

        **Scope:** ``read``

        Args:
            id_: Prefixed id (``whe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/webhook_endpoints/{id}/deliveries"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[V1WebhookEndpointsDeliveriesResponse],
            error_mapper=get_v1_webhook_endpoints_by_id_deliveries_error_mapper,
            request_options=request_options,
        )

    def get_v1_webhook_events(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[V1WebhookEventsResponse, GetV1WebhookEventsErrorBody]:
        """Every event type an endpoint can subscribe to, with a description and an example payload.

        **Scope:** ``read``

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/webhook_events"),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[V1WebhookEventsResponse],
            error_mapper=get_v1_webhook_events_error_mapper,
            request_options=request_options,
        )

    def post_v1_webhook_deliveries_by_id_replay(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[V1WebhookDeliveriesReplayResponse, PostV1WebhookDeliveriesByIdReplayErrorBody]:
        """Queues a fresh delivery carrying the original payload and the original ``webhook-id``, so a consumer that
        de-duplicates is unaffected. The original log row stays exactly as it was.

        **Scope:** ``webhooks:write`` (or ``write``)

        Args:
            id_: Prefixed id (``whd_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/webhook_deliveries/{id}/replay"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[V1WebhookDeliveriesReplayResponse],
            error_mapper=post_v1_webhook_deliveries_by_id_replay_error_mapper,
            request_options=request_options,
        )

    def post_v1_webhook_endpoints(
        self,
        body: WebhookEndpointCreate | WebhookEndpointCreateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhookEndpoint, PostV1WebhookEndpointsErrorBody]:
        """HTTPS, public address only. The response carries ``secret`` exactly once.

        **Scope:** ``webhooks:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/webhook_endpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WebhookEndpointCreate | WebhookEndpointCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[WebhookEndpoint],
            error_mapper=post_v1_webhook_endpoints_error_mapper,
            request_options=request_options,
        )

    def post_v1_webhook_endpoints_by_id(
        self,
        id_: str,
        body: WebhookEndpointUpdate | WebhookEndpointUpdateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhookEndpoint, PostV1WebhookEndpointsByIdErrorBody]:
        """**Scope:** ``webhooks:write`` (or ``write``)

        Args:
            id_: Prefixed id (``whe_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/webhook_endpoints/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WebhookEndpointUpdate | WebhookEndpointUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[WebhookEndpoint],
            error_mapper=post_v1_webhook_endpoints_by_id_error_mapper,
            request_options=request_options,
        )

    def post_v1_webhook_endpoints_by_id_ping(
        self,
        id_: str,
        *,
        body: V1WebhookEndpointsPingRequest | V1WebhookEndpointsPingRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1WebhookEndpointsPingResponse, PostV1WebhookEndpointsByIdPingErrorBody]:
        """Delivers a sample event to the endpoint right now, once, and reports what came back. If it can't be sent from
        here straight away, ``outcome`` is ``pending`` and ``response_status`` is null: the delivery is queued and goes
        out within five minutes, and its result appears in the delivery log. The delivery lands in the log like any
        other, so you can see exactly what was sent, and it carries both signature schemes.

        **Scope:** ``webhooks:write`` (or ``write``)

        Args:
            id_: Prefixed id (``whe_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/webhook_endpoints/{id}/ping"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1WebhookEndpointsPingRequest | V1WebhookEndpointsPingRequestDict | None](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[V1WebhookEndpointsPingResponse],
            error_mapper=post_v1_webhook_endpoints_by_id_ping_error_mapper,
            request_options=request_options,
        )

    def post_v1_webhook_endpoints_by_id_rotate_secret(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[WebhookEndpoint, PostV1WebhookEndpointsByIdRotateSecretErrorBody]:
        """Deliveries after this call are signed with the new secret, and with the old one as well for 24 hours (two
        ``v1=`` entries in ``Rail-Signature``), so you can swap at your own pace.

        **Scope:** ``webhooks:write`` (or ``write``)

        Args:
            id_: Prefixed id (``whe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/webhook_endpoints/{id}/rotate_secret"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[WebhookEndpoint],
            error_mapper=post_v1_webhook_endpoints_by_id_rotate_secret_error_mapper,
            request_options=request_options,
        )


class AsyncWebhookEndpointsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_v1_webhook_endpoints_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Deleted, DeleteV1WebhookEndpointsByIdErrorBody]:
        """**Scope:** ``webhooks:write`` (or ``write``)

        Args:
            id_: Prefixed id (``whe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/webhook_endpoints/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Deleted],
            error_mapper=delete_v1_webhook_endpoints_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_v1_webhook_endpoints(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhookEndpointList, GetV1WebhookEndpointsErrorBody]:
        """The event catalogue, payload examples and signature verification are published at
        https://app.affiliaterail.com/webhooks/llms.txt.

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
            url_template=self._server.default("/v1/webhook_endpoints"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[WebhookEndpointList],
            error_mapper=get_v1_webhook_endpoints_error_mapper,
            request_options=request_options,
        )

    async def get_v1_webhook_endpoints_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[WebhookEndpoint, GetV1WebhookEndpointsByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``whe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/webhook_endpoints/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[WebhookEndpoint],
            error_mapper=get_v1_webhook_endpoints_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_v1_webhook_endpoints_by_id_deliveries(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[V1WebhookEndpointsDeliveriesResponse, GetV1WebhookEndpointsByIdDeliveriesErrorBody]:
        """The last 50 attempts: status, attempt count, response code, and the exact body we sent.

        **Scope:** ``read``

        Args:
            id_: Prefixed id (``whe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/webhook_endpoints/{id}/deliveries"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[V1WebhookEndpointsDeliveriesResponse],
            error_mapper=get_v1_webhook_endpoints_by_id_deliveries_error_mapper,
            request_options=request_options,
        )

    async def get_v1_webhook_events(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[V1WebhookEventsResponse, GetV1WebhookEventsErrorBody]:
        """Every event type an endpoint can subscribe to, with a description and an example payload.

        **Scope:** ``read``

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/webhook_events"),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[V1WebhookEventsResponse],
            error_mapper=get_v1_webhook_events_error_mapper,
            request_options=request_options,
        )

    async def post_v1_webhook_deliveries_by_id_replay(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[V1WebhookDeliveriesReplayResponse, PostV1WebhookDeliveriesByIdReplayErrorBody]:
        """Queues a fresh delivery carrying the original payload and the original ``webhook-id``, so a consumer that
        de-duplicates is unaffected. The original log row stays exactly as it was.

        **Scope:** ``webhooks:write`` (or ``write``)

        Args:
            id_: Prefixed id (``whd_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/webhook_deliveries/{id}/replay"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[V1WebhookDeliveriesReplayResponse],
            error_mapper=post_v1_webhook_deliveries_by_id_replay_error_mapper,
            request_options=request_options,
        )

    async def post_v1_webhook_endpoints(
        self,
        body: WebhookEndpointCreate | WebhookEndpointCreateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhookEndpoint, PostV1WebhookEndpointsErrorBody]:
        """HTTPS, public address only. The response carries ``secret`` exactly once.

        **Scope:** ``webhooks:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/webhook_endpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WebhookEndpointCreate | WebhookEndpointCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[WebhookEndpoint],
            error_mapper=post_v1_webhook_endpoints_error_mapper,
            request_options=request_options,
        )

    async def post_v1_webhook_endpoints_by_id(
        self,
        id_: str,
        body: WebhookEndpointUpdate | WebhookEndpointUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WebhookEndpoint, PostV1WebhookEndpointsByIdErrorBody]:
        """**Scope:** ``webhooks:write`` (or ``write``)

        Args:
            id_: Prefixed id (``whe_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/webhook_endpoints/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WebhookEndpointUpdate | WebhookEndpointUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[WebhookEndpoint],
            error_mapper=post_v1_webhook_endpoints_by_id_error_mapper,
            request_options=request_options,
        )

    async def post_v1_webhook_endpoints_by_id_ping(
        self,
        id_: str,
        *,
        body: V1WebhookEndpointsPingRequest | V1WebhookEndpointsPingRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1WebhookEndpointsPingResponse, PostV1WebhookEndpointsByIdPingErrorBody]:
        """Delivers a sample event to the endpoint right now, once, and reports what came back. If it can't be sent from
        here straight away, ``outcome`` is ``pending`` and ``response_status`` is null: the delivery is queued and goes
        out within five minutes, and its result appears in the delivery log. The delivery lands in the log like any
        other, so you can see exactly what was sent, and it carries both signature schemes.

        **Scope:** ``webhooks:write`` (or ``write``)

        Args:
            id_: Prefixed id (``whe_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/webhook_endpoints/{id}/ping"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1WebhookEndpointsPingRequest | V1WebhookEndpointsPingRequestDict | None](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[V1WebhookEndpointsPingResponse],
            error_mapper=post_v1_webhook_endpoints_by_id_ping_error_mapper,
            request_options=request_options,
        )

    async def post_v1_webhook_endpoints_by_id_rotate_secret(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[WebhookEndpoint, PostV1WebhookEndpointsByIdRotateSecretErrorBody]:
        """Deliveries after this call are signed with the new secret, and with the old one as well for 24 hours (two
        ``v1=`` entries in ``Rail-Signature``), so you can swap at your own pace.

        **Scope:** ``webhooks:write`` (or ``write``)

        Args:
            id_: Prefixed id (``whe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/webhook_endpoints/{id}/rotate_secret"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[WebhookEndpoint],
            error_mapper=post_v1_webhook_endpoints_by_id_rotate_secret_error_mapper,
            request_options=request_options,
        )
