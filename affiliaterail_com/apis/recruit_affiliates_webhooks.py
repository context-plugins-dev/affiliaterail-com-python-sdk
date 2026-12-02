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
from ..errors.delete_v1_finder_webhook_endpoints_by_id_error import (
    DeleteV1FinderWebhookEndpointsByIdErrorBody,
    delete_v1_finder_webhook_endpoints_by_id_error_mapper,
)
from ..errors.get_v1_finder_webhook_endpoints_by_id_deliveries_error import (
    GetV1FinderWebhookEndpointsByIdDeliveriesErrorBody,
    get_v1_finder_webhook_endpoints_by_id_deliveries_error_mapper,
)
from ..errors.get_v1_finder_webhook_endpoints_by_id_error import (
    GetV1FinderWebhookEndpointsByIdErrorBody,
    get_v1_finder_webhook_endpoints_by_id_error_mapper,
)
from ..errors.get_v1_finder_webhook_endpoints_error import (
    GetV1FinderWebhookEndpointsErrorBody,
    get_v1_finder_webhook_endpoints_error_mapper,
)
from ..errors.post_v1_finder_webhook_deliveries_by_id_replay_error import (
    PostV1FinderWebhookDeliveriesByIdReplayErrorBody,
    post_v1_finder_webhook_deliveries_by_id_replay_error_mapper,
)
from ..errors.post_v1_finder_webhook_endpoints_by_id_error import (
    PostV1FinderWebhookEndpointsByIdErrorBody,
    post_v1_finder_webhook_endpoints_by_id_error_mapper,
)
from ..errors.post_v1_finder_webhook_endpoints_by_id_rotate_secret_error import (
    PostV1FinderWebhookEndpointsByIdRotateSecretErrorBody,
    post_v1_finder_webhook_endpoints_by_id_rotate_secret_error_mapper,
)
from ..errors.post_v1_finder_webhook_endpoints_by_id_test_error import (
    PostV1FinderWebhookEndpointsByIdTestErrorBody,
    post_v1_finder_webhook_endpoints_by_id_test_error_mapper,
)
from ..errors.post_v1_finder_webhook_endpoints_error import (
    PostV1FinderWebhookEndpointsErrorBody,
    post_v1_finder_webhook_endpoints_error_mapper,
)
from ..models.finder_webhook_deleted import FinderWebhookDeleted
from ..models.finder_webhook_delivery_page import FinderWebhookDeliveryPage
from ..models.finder_webhook_endpoint import FinderWebhookEndpoint
from ..models.finder_webhook_endpoint_create import FinderWebhookEndpointCreate, FinderWebhookEndpointCreateDict
from ..models.finder_webhook_endpoint_page import FinderWebhookEndpointPage
from ..models.finder_webhook_endpoint_update import FinderWebhookEndpointUpdate, FinderWebhookEndpointUpdateDict
from ..models.finder_webhook_endpoint_with_secret import FinderWebhookEndpointWithSecret
from ..models.finder_webhook_replay import FinderWebhookReplay
from ..models.finder_webhook_test import FinderWebhookTest, FinderWebhookTestDict
from ..models.finder_webhook_test_result import FinderWebhookTestResult
from ..server.server import Server


class RecruitAffiliatesWebhooks:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RecruitAffiliatesWebhooksWithRawResponse(client, server, auth)

    def delete_v1_finder_webhook_endpoints_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> FinderWebhookDeleted:
        """Deletes the endpoint and its delivery log. You can't undo it.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fwe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.delete_v1_finder_webhook_endpoints_by_id(id_, request_options=request_options)
        )

    def get_v1_finder_webhook_endpoints(
        self,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderWebhookEndpointPage:
        """Your endpoints, oldest first. Secrets are never listed. The events and their payloads are on the webhooks
        docs page.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook endpoints

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_finder_webhook_endpoints(
                limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    def get_v1_finder_webhook_endpoints_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> FinderWebhookEndpoint:
        """**Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fwe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The endpoint

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_finder_webhook_endpoints_by_id(id_, request_options=request_options)
        )

    def get_v1_finder_webhook_endpoints_by_id_deliveries(
        self,
        id_: str,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderWebhookDeliveryPage:
        """The endpoint's last 50 deliveries, newest first, with the full request and response.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fwe_…``)
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deliveries, newest first

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_finder_webhook_endpoints_by_id_deliveries(
                id_, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    def post_v1_finder_webhook_deliveries_by_id_replay(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> FinderWebhookReplay:
        """Sends a past delivery again as a new one, with the same body and the same ``webhook-id``, so a receiver that
        skips repeats stays safe. Deliveries from the last 30 days only.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fwd_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new delivery

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_finder_webhook_deliveries_by_id_replay(id_, request_options=request_options)
        )

    def post_v1_finder_webhook_endpoints(
        self,
        body: FinderWebhookEndpointCreate | FinderWebhookEndpointCreateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderWebhookEndpointWithSecret:
        """A public https:// address, or a Slack incoming webhook address with ``kind: "slack"``. The answer carries
        ``secret`` this once. A test key always makes a test endpoint.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new endpoint, with its secret

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(self._with_raw_response.post_v1_finder_webhook_endpoints(body, request_options=request_options))

    def post_v1_finder_webhook_endpoints_by_id(
        self,
        id_: str,
        body: FinderWebhookEndpointUpdate | FinderWebhookEndpointUpdateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderWebhookEndpoint:
        """``enabled: false`` stops deliveries. Turn it back on and it gets what happens next. Events from while it was
        off aren't sent.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fwe_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The endpoint

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_finder_webhook_endpoints_by_id(id_, body, request_options=request_options)
        )

    def post_v1_finder_webhook_endpoints_by_id_rotate_secret(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> FinderWebhookEndpointWithSecret:
        """A new secret now. For 24 hours we sign with both, so you can swap at your own pace. The answer carries the
        new ``secret`` this once.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fwe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The endpoint, with its new secret

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_finder_webhook_endpoints_by_id_rotate_secret(
                id_, request_options=request_options
            ),
        )

    def post_v1_finder_webhook_endpoints_by_id_test(
        self,
        id_: str,
        *,
        body: FinderWebhookTest | FinderWebhookTestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderWebhookTestResult:
        """Sends one sample event to the endpoint now, once, and says what came back. It's marked ``livemode: false``
        and isn't retried. It lands in the delivery log like any other.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fwe_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            What the one attempt did

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_finder_webhook_endpoints_by_id_test(
                id_, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RecruitAffiliatesWebhooksWithRawResponse:
        return self._with_raw_response


class AsyncRecruitAffiliatesWebhooks:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRecruitAffiliatesWebhooksWithRawResponse(client, server, auth)

    async def delete_v1_finder_webhook_endpoints_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FinderWebhookDeleted:
        """Deletes the endpoint and its delivery log. You can't undo it.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fwe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_v1_finder_webhook_endpoints_by_id(id_, request_options=request_options)
        )

    async def get_v1_finder_webhook_endpoints(
        self,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderWebhookEndpointPage:
        """Your endpoints, oldest first. Secrets are never listed. The events and their payloads are on the webhooks
        docs page.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook endpoints

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_finder_webhook_endpoints(
                limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    async def get_v1_finder_webhook_endpoints_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FinderWebhookEndpoint:
        """**Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fwe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The endpoint

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_finder_webhook_endpoints_by_id(id_, request_options=request_options)
        )

    async def get_v1_finder_webhook_endpoints_by_id_deliveries(
        self,
        id_: str,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderWebhookDeliveryPage:
        """The endpoint's last 50 deliveries, newest first, with the full request and response.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fwe_…``)
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deliveries, newest first

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_finder_webhook_endpoints_by_id_deliveries(
                id_, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    async def post_v1_finder_webhook_deliveries_by_id_replay(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FinderWebhookReplay:
        """Sends a past delivery again as a new one, with the same body and the same ``webhook-id``, so a receiver that
        skips repeats stays safe. Deliveries from the last 30 days only.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fwd_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new delivery

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_finder_webhook_deliveries_by_id_replay(
                id_, request_options=request_options
            ),
        )

    async def post_v1_finder_webhook_endpoints(
        self,
        body: FinderWebhookEndpointCreate | FinderWebhookEndpointCreateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderWebhookEndpointWithSecret:
        """A public https:// address, or a Slack incoming webhook address with ``kind: "slack"``. The answer carries
        ``secret`` this once. A test key always makes a test endpoint.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new endpoint, with its secret

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_finder_webhook_endpoints(body, request_options=request_options)
        )

    async def post_v1_finder_webhook_endpoints_by_id(
        self,
        id_: str,
        body: FinderWebhookEndpointUpdate | FinderWebhookEndpointUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderWebhookEndpoint:
        """``enabled: false`` stops deliveries. Turn it back on and it gets what happens next. Events from while it was
        off aren't sent.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fwe_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The endpoint

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_finder_webhook_endpoints_by_id(
                id_, body, request_options=request_options
            ),
        )

    async def post_v1_finder_webhook_endpoints_by_id_rotate_secret(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FinderWebhookEndpointWithSecret:
        """A new secret now. For 24 hours we sign with both, so you can swap at your own pace. The answer carries the
        new ``secret`` this once.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fwe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The endpoint, with its new secret

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_finder_webhook_endpoints_by_id_rotate_secret(
                id_, request_options=request_options
            ),
        )

    async def post_v1_finder_webhook_endpoints_by_id_test(
        self,
        id_: str,
        *,
        body: FinderWebhookTest | FinderWebhookTestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderWebhookTestResult:
        """Sends one sample event to the endpoint now, once, and says what came back. It's marked ``livemode: false``
        and isn't retried. It lands in the delivery log like any other.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fwe_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            What the one attempt did

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_finder_webhook_endpoints_by_id_test(
                id_, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRecruitAffiliatesWebhooksWithRawResponse:
        return self._with_raw_response


class RecruitAffiliatesWebhooksWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_v1_finder_webhook_endpoints_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FinderWebhookDeleted, DeleteV1FinderWebhookEndpointsByIdErrorBody]:
        """Deletes the endpoint and its delivery log. You can't undo it.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fwe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/finder/webhook_endpoints/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderWebhookDeleted],
            error_mapper=delete_v1_finder_webhook_endpoints_by_id_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_webhook_endpoints(
        self,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderWebhookEndpointPage, GetV1FinderWebhookEndpointsErrorBody]:
        """Your endpoints, oldest first. Secrets are never listed. The events and their payloads are on the webhooks
        docs page.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/webhook_endpoints"),
            query_params=[param[str | None]("limit", limit), param[str | None]("cursor", cursor)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderWebhookEndpointPage],
            error_mapper=get_v1_finder_webhook_endpoints_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_webhook_endpoints_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FinderWebhookEndpoint, GetV1FinderWebhookEndpointsByIdErrorBody]:
        """**Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fwe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/webhook_endpoints/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderWebhookEndpoint],
            error_mapper=get_v1_finder_webhook_endpoints_by_id_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_webhook_endpoints_by_id_deliveries(
        self,
        id_: str,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderWebhookDeliveryPage, GetV1FinderWebhookEndpointsByIdDeliveriesErrorBody]:
        """The endpoint's last 50 deliveries, newest first, with the full request and response.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fwe_…``)
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/webhook_endpoints/{id}/deliveries"),
            path_params=[param[str]("id", id_)],
            query_params=[param[str | None]("limit", limit), param[str | None]("cursor", cursor)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderWebhookDeliveryPage],
            error_mapper=get_v1_finder_webhook_endpoints_by_id_deliveries_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_webhook_deliveries_by_id_replay(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FinderWebhookReplay, PostV1FinderWebhookDeliveriesByIdReplayErrorBody]:
        """Sends a past delivery again as a new one, with the same body and the same ``webhook-id``, so a receiver that
        skips repeats stays safe. Deliveries from the last 30 days only.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fwd_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/webhook_deliveries/{id}/replay"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderWebhookReplay],
            error_mapper=post_v1_finder_webhook_deliveries_by_id_replay_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_webhook_endpoints(
        self,
        body: FinderWebhookEndpointCreate | FinderWebhookEndpointCreateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderWebhookEndpointWithSecret, PostV1FinderWebhookEndpointsErrorBody]:
        """A public https:// address, or a Slack incoming webhook address with ``kind: "slack"``. The answer carries
        ``secret`` this once. A test key always makes a test endpoint.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/webhook_endpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderWebhookEndpointCreate | FinderWebhookEndpointCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderWebhookEndpointWithSecret],
            error_mapper=post_v1_finder_webhook_endpoints_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_webhook_endpoints_by_id(
        self,
        id_: str,
        body: FinderWebhookEndpointUpdate | FinderWebhookEndpointUpdateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderWebhookEndpoint, PostV1FinderWebhookEndpointsByIdErrorBody]:
        """``enabled: false`` stops deliveries. Turn it back on and it gets what happens next. Events from while it was
        off aren't sent.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fwe_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/webhook_endpoints/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderWebhookEndpointUpdate | FinderWebhookEndpointUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderWebhookEndpoint],
            error_mapper=post_v1_finder_webhook_endpoints_by_id_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_webhook_endpoints_by_id_rotate_secret(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FinderWebhookEndpointWithSecret, PostV1FinderWebhookEndpointsByIdRotateSecretErrorBody]:
        """A new secret now. For 24 hours we sign with both, so you can swap at your own pace. The answer carries the
        new ``secret`` this once.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fwe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/webhook_endpoints/{id}/rotate_secret"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderWebhookEndpointWithSecret],
            error_mapper=post_v1_finder_webhook_endpoints_by_id_rotate_secret_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_webhook_endpoints_by_id_test(
        self,
        id_: str,
        *,
        body: FinderWebhookTest | FinderWebhookTestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderWebhookTestResult, PostV1FinderWebhookEndpointsByIdTestErrorBody]:
        """Sends one sample event to the endpoint now, once, and says what came back. It's marked ``livemode: false``
        and isn't retried. It lands in the delivery log like any other.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fwe_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/webhook_endpoints/{id}/test"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderWebhookTest | FinderWebhookTestDict | None](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderWebhookTestResult],
            error_mapper=post_v1_finder_webhook_endpoints_by_id_test_error_mapper,
            request_options=request_options,
        )


class AsyncRecruitAffiliatesWebhooksWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_v1_finder_webhook_endpoints_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FinderWebhookDeleted, DeleteV1FinderWebhookEndpointsByIdErrorBody]:
        """Deletes the endpoint and its delivery log. You can't undo it.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fwe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/finder/webhook_endpoints/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderWebhookDeleted],
            error_mapper=delete_v1_finder_webhook_endpoints_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_webhook_endpoints(
        self,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderWebhookEndpointPage, GetV1FinderWebhookEndpointsErrorBody]:
        """Your endpoints, oldest first. Secrets are never listed. The events and their payloads are on the webhooks
        docs page.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/webhook_endpoints"),
            query_params=[param[str | None]("limit", limit), param[str | None]("cursor", cursor)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderWebhookEndpointPage],
            error_mapper=get_v1_finder_webhook_endpoints_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_webhook_endpoints_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FinderWebhookEndpoint, GetV1FinderWebhookEndpointsByIdErrorBody]:
        """**Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fwe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/webhook_endpoints/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderWebhookEndpoint],
            error_mapper=get_v1_finder_webhook_endpoints_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_webhook_endpoints_by_id_deliveries(
        self,
        id_: str,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderWebhookDeliveryPage, GetV1FinderWebhookEndpointsByIdDeliveriesErrorBody]:
        """The endpoint's last 50 deliveries, newest first, with the full request and response.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fwe_…``)
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/webhook_endpoints/{id}/deliveries"),
            path_params=[param[str]("id", id_)],
            query_params=[param[str | None]("limit", limit), param[str | None]("cursor", cursor)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderWebhookDeliveryPage],
            error_mapper=get_v1_finder_webhook_endpoints_by_id_deliveries_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_webhook_deliveries_by_id_replay(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FinderWebhookReplay, PostV1FinderWebhookDeliveriesByIdReplayErrorBody]:
        """Sends a past delivery again as a new one, with the same body and the same ``webhook-id``, so a receiver that
        skips repeats stays safe. Deliveries from the last 30 days only.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fwd_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/webhook_deliveries/{id}/replay"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderWebhookReplay],
            error_mapper=post_v1_finder_webhook_deliveries_by_id_replay_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_webhook_endpoints(
        self,
        body: FinderWebhookEndpointCreate | FinderWebhookEndpointCreateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderWebhookEndpointWithSecret, PostV1FinderWebhookEndpointsErrorBody]:
        """A public https:// address, or a Slack incoming webhook address with ``kind: "slack"``. The answer carries
        ``secret`` this once. A test key always makes a test endpoint.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/webhook_endpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderWebhookEndpointCreate | FinderWebhookEndpointCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderWebhookEndpointWithSecret],
            error_mapper=post_v1_finder_webhook_endpoints_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_webhook_endpoints_by_id(
        self,
        id_: str,
        body: FinderWebhookEndpointUpdate | FinderWebhookEndpointUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderWebhookEndpoint, PostV1FinderWebhookEndpointsByIdErrorBody]:
        """``enabled: false`` stops deliveries. Turn it back on and it gets what happens next. Events from while it was
        off aren't sent.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fwe_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/webhook_endpoints/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderWebhookEndpointUpdate | FinderWebhookEndpointUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderWebhookEndpoint],
            error_mapper=post_v1_finder_webhook_endpoints_by_id_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_webhook_endpoints_by_id_rotate_secret(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FinderWebhookEndpointWithSecret, PostV1FinderWebhookEndpointsByIdRotateSecretErrorBody]:
        """A new secret now. For 24 hours we sign with both, so you can swap at your own pace. The answer carries the
        new ``secret`` this once.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fwe_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/webhook_endpoints/{id}/rotate_secret"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderWebhookEndpointWithSecret],
            error_mapper=post_v1_finder_webhook_endpoints_by_id_rotate_secret_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_webhook_endpoints_by_id_test(
        self,
        id_: str,
        *,
        body: FinderWebhookTest | FinderWebhookTestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderWebhookTestResult, PostV1FinderWebhookEndpointsByIdTestErrorBody]:
        """Sends one sample event to the endpoint now, once, and says what came back. It's marked ``livemode: false``
        and isn't retried. It lands in the delivery log like any other.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fwe_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/webhook_endpoints/{id}/test"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderWebhookTest | FinderWebhookTestDict | None](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderWebhookTestResult],
            error_mapper=post_v1_finder_webhook_endpoints_by_id_test_error_mapper,
            request_options=request_options,
        )
