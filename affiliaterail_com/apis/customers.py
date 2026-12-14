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
from ..errors.delete_v1_customers_by_id_error import (
    DeleteV1CustomersByIdErrorBody,
    delete_v1_customers_by_id_error_mapper,
)
from ..errors.get_v1_customers_by_id_error import GetV1CustomersByIdErrorBody, get_v1_customers_by_id_error_mapper
from ..errors.get_v1_customers_error import GetV1CustomersErrorBody, get_v1_customers_error_mapper
from ..errors.post_v1_customers_by_id_error import PostV1CustomersByIdErrorBody, post_v1_customers_by_id_error_mapper
from ..errors.post_v1_customers_error import PostV1CustomersErrorBody, post_v1_customers_error_mapper
from ..models.customer import Customer
from ..models.customer_create import CustomerCreate, CustomerCreateDict
from ..models.customer_list import CustomerList
from ..models.customer_update import CustomerUpdate, CustomerUpdateDict
from ..models.deleted import Deleted
from ..models.enums.status_refunded import StatusRefundedOrStr
from ..models.unions.expand import Expand, ExpandDict
from ..models.unions.include import Include, IncludeDict
from ..server.server import Server


class Customers:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CustomersWithRawResponse(client, server, auth)

    def delete_v1_customers_by_id(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Deleted:
        """Refused once the customer has sales: money that moved stays on the ledger.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``cus_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.delete_v1_customers_by_id(id_, request_options=request_options))

    def get_v1_customers(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        status: StatusRefundedOrStr | None = None,
        email: str | None = None,
        external_customer_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CustomerList:
        """Six explicit statuses, ``refunded`` included. The envelope is the same flat ``{ data, has_more, total_count
        }`` as every other list.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, referral, link
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            status: Value sent with the request.
            email: Value sent with the request.
            external_customer_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Customers

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_customers(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                partner_id=partner_id,
                status=status,
                email=email,
                external_customer_id=external_customer_id,
                request_options=request_options,
            ),
        )

    def get_v1_customers_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Customer:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``cus_…``)
            expand: Relations to embed: partner, referral, link
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The customer

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_customers_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    def post_v1_customers(
        self, body: CustomerCreate | CustomerCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Customer:
        """Through a click (``click_id``, the referral's identity carries over and the partner is whoever owns it) or
        directly to a partner (``partner_id``, recorded as ``tracked_by: api``). Set ``external_customer_id`` so charges
        you send later match.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new customer

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_customers(body, request_options=request_options))

    def post_v1_customers_by_id(
        self,
        id_: str,
        body: CustomerUpdate | CustomerUpdateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Customer:
        """``partner_id`` reassigns the customer; the change is recorded as manual attribution and shown to both
        partners.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``cus_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated customer

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_customers_by_id(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> CustomersWithRawResponse:
        return self._with_raw_response


class AsyncCustomers:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCustomersWithRawResponse(client, server, auth)

    async def delete_v1_customers_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Deleted:
        """Refused once the customer has sales: money that moved stays on the ledger.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``cus_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_v1_customers_by_id(id_, request_options=request_options))

    async def get_v1_customers(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        status: StatusRefundedOrStr | None = None,
        email: str | None = None,
        external_customer_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CustomerList:
        """Six explicit statuses, ``refunded`` included. The envelope is the same flat ``{ data, has_more, total_count
        }`` as every other list.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, referral, link
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            status: Value sent with the request.
            email: Value sent with the request.
            external_customer_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Customers

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_customers(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                partner_id=partner_id,
                status=status,
                email=email,
                external_customer_id=external_customer_id,
                request_options=request_options,
            ),
        )

    async def get_v1_customers_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Customer:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``cus_…``)
            expand: Relations to embed: partner, referral, link
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The customer

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_customers_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    async def post_v1_customers(
        self, body: CustomerCreate | CustomerCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Customer:
        """Through a click (``click_id``, the referral's identity carries over and the partner is whoever owns it) or
        directly to a partner (``partner_id``, recorded as ``tracked_by: api``). Set ``external_customer_id`` so charges
        you send later match.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new customer

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.post_v1_customers(body, request_options=request_options))

    async def post_v1_customers_by_id(
        self,
        id_: str,
        body: CustomerUpdate | CustomerUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Customer:
        """``partner_id`` reassigns the customer; the change is recorded as manual attribution and shown to both
        partners.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``cus_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated customer

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.post_v1_customers_by_id(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCustomersWithRawResponse:
        return self._with_raw_response


class CustomersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_v1_customers_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Deleted, DeleteV1CustomersByIdErrorBody]:
        """Refused once the customer has sales: money that moved stays on the ledger.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``cus_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/customers/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Deleted],
            error_mapper=delete_v1_customers_by_id_error_mapper,
            request_options=request_options,
        )

    def get_v1_customers(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        status: StatusRefundedOrStr | None = None,
        email: str | None = None,
        external_customer_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomerList, GetV1CustomersErrorBody]:
        """Six explicit statuses, ``refunded`` included. The envelope is the same flat ``{ data, has_more, total_count
        }`` as every other list.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, referral, link
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            status: Value sent with the request.
            email: Value sent with the request.
            external_customer_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/customers"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[str | None]("partner_id", partner_id),
                param[StatusRefundedOrStr | None]("status", status),
                param[str | None]("email", email),
                param[str | None]("external_customer_id", external_customer_id),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[CustomerList],
            error_mapper=get_v1_customers_error_mapper,
            request_options=request_options,
        )

    def get_v1_customers_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Customer, GetV1CustomersByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``cus_…``)
            expand: Relations to embed: partner, referral, link
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/customers/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Customer],
            error_mapper=get_v1_customers_by_id_error_mapper,
            request_options=request_options,
        )

    def post_v1_customers(
        self, body: CustomerCreate | CustomerCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Customer, PostV1CustomersErrorBody]:
        """Through a click (``click_id``, the referral's identity carries over and the partner is whoever owns it) or
        directly to a partner (``partner_id``, recorded as ``tracked_by: api``). Set ``external_customer_id`` so charges
        you send later match.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/customers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomerCreate | CustomerCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Customer],
            error_mapper=post_v1_customers_error_mapper,
            request_options=request_options,
        )

    def post_v1_customers_by_id(
        self,
        id_: str,
        body: CustomerUpdate | CustomerUpdateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Customer, PostV1CustomersByIdErrorBody]:
        """``partner_id`` reassigns the customer; the change is recorded as manual attribution and shown to both
        partners.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``cus_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/customers/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomerUpdate | CustomerUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Customer],
            error_mapper=post_v1_customers_by_id_error_mapper,
            request_options=request_options,
        )


class AsyncCustomersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_v1_customers_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Deleted, DeleteV1CustomersByIdErrorBody]:
        """Refused once the customer has sales: money that moved stays on the ledger.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``cus_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/customers/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Deleted],
            error_mapper=delete_v1_customers_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_v1_customers(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        status: StatusRefundedOrStr | None = None,
        email: str | None = None,
        external_customer_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomerList, GetV1CustomersErrorBody]:
        """Six explicit statuses, ``refunded`` included. The envelope is the same flat ``{ data, has_more, total_count
        }`` as every other list.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, referral, link
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            status: Value sent with the request.
            email: Value sent with the request.
            external_customer_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/customers"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[str | None]("partner_id", partner_id),
                param[StatusRefundedOrStr | None]("status", status),
                param[str | None]("email", email),
                param[str | None]("external_customer_id", external_customer_id),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[CustomerList],
            error_mapper=get_v1_customers_error_mapper,
            request_options=request_options,
        )

    async def get_v1_customers_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Customer, GetV1CustomersByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``cus_…``)
            expand: Relations to embed: partner, referral, link
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/customers/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Customer],
            error_mapper=get_v1_customers_by_id_error_mapper,
            request_options=request_options,
        )

    async def post_v1_customers(
        self, body: CustomerCreate | CustomerCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Customer, PostV1CustomersErrorBody]:
        """Through a click (``click_id``, the referral's identity carries over and the partner is whoever owns it) or
        directly to a partner (``partner_id``, recorded as ``tracked_by: api``). Set ``external_customer_id`` so charges
        you send later match.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/customers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomerCreate | CustomerCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Customer],
            error_mapper=post_v1_customers_error_mapper,
            request_options=request_options,
        )

    async def post_v1_customers_by_id(
        self,
        id_: str,
        body: CustomerUpdate | CustomerUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Customer, PostV1CustomersByIdErrorBody]:
        """``partner_id`` reassigns the customer; the change is recorded as manual attribution and shown to both
        partners.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``cus_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/customers/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomerUpdate | CustomerUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Customer],
            error_mapper=post_v1_customers_by_id_error_mapper,
            request_options=request_options,
        )
