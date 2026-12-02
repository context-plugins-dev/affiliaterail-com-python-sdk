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
from ..errors.delete_v1_partners_by_id_error import DeleteV1PartnersByIdErrorBody, delete_v1_partners_by_id_error_mapper
from ..errors.get_v1_partners_by_id_error import GetV1PartnersByIdErrorBody, get_v1_partners_by_id_error_mapper
from ..errors.get_v1_partners_error import GetV1PartnersErrorBody, get_v1_partners_error_mapper
from ..errors.post_v1_partners_by_id_error import PostV1PartnersByIdErrorBody, post_v1_partners_by_id_error_mapper
from ..errors.post_v1_partners_by_id_sso_error import (
    PostV1PartnersByIdSsoErrorBody,
    post_v1_partners_by_id_sso_error_mapper,
)
from ..errors.post_v1_partners_error import PostV1PartnersErrorBody, post_v1_partners_error_mapper
from ..models.deleted import Deleted
from ..models.enums.status1_affiliaterail_com_partners_api import Status1AffiliaterailComPartnersApiOrStr
from ..models.magic_link import MagicLink
from ..models.partner import Partner
from ..models.partner_create import PartnerCreate, PartnerCreateDict
from ..models.partner_list import PartnerList
from ..models.partner_update import PartnerUpdate, PartnerUpdateDict
from ..models.unions.expand import Expand, ExpandDict
from ..models.unions.include import Include, IncludeDict
from ..models.v1_partners_sso_request import V1PartnersSsoRequest, V1PartnersSsoRequestDict
from ..server.server import Server


class Partners:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PartnersWithRawResponse(client, server, auth)

    def delete_v1_partners_by_id(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Deleted:
        """Removes the partner and everything attributed to them: links, referrals, customers, commissions, payouts. Not
        reversible.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``part_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.delete_v1_partners_by_id(id_, request_options=request_options))

    def get_v1_partners(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        status: Status1AffiliaterailComPartnersApiOrStr | None = None,
        group_id: str | None = None,
        email: str | None = None,
        handle: str | None = None,
        search: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PartnerList:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: group
            include: Extras to include: stats, tags
            status: Value sent with the request.
            group_id: Value sent with the request.
            email: Value sent with the request.
            handle: Value sent with the request.
            search: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Partners

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_partners(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                status=status,
                group_id=group_id,
                email=email,
                handle=handle,
                search=search,
                request_options=request_options,
            ),
        )

    def get_v1_partners_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Partner:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``part_…``)
            expand: Relations to embed: group
            include: Extras to include: stats, tags
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The partner

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_partners_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    def post_v1_partners(
        self, body: PartnerCreate | PartnerCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Partner:
        """Adds a partner directly (``status: active``) or into the review queue (``status: pending``). The handle is
        derived from the email when omitted. A duplicate answers 409 WITH the existing partner under ``existing``, so
        you can connect it to your system without a second lookup.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new partner

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization Email or handle already in use; the record you collided with rides along The request was
                understood and refused Rate limited: see Retry-After ``error`` is ``Error | V1Partners409Error1 |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_partners(body, request_options=request_options))

    def post_v1_partners_by_id(
        self, id_: str, body: PartnerUpdate | PartnerUpdateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Partner:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``part_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated partner

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_partners_by_id(id_, body, request_options=request_options))

    def post_v1_partners_by_id_sso(
        self,
        id_: str,
        *,
        body: V1PartnersSsoRequest | V1PartnersSsoRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MagicLink:
        """A single-use magic link that signs the partner straight into their portal. Fifteen-minute life. Drop it into
        your own emails or app. Needs the umbrella ``write`` scope: a sign-in link is a session on the partner's portal,
        not a partner record, so no narrower scope hands one out.

        **Scope:** ``write``

        Args:
            id_: Prefixed id (``part_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The link

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After Magic links are not
                available yet ``error`` is ``Error | Any | RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_partners_by_id_sso(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> PartnersWithRawResponse:
        return self._with_raw_response


class AsyncPartners:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPartnersWithRawResponse(client, server, auth)

    async def delete_v1_partners_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Deleted:
        """Removes the partner and everything attributed to them: links, referrals, customers, commissions, payouts. Not
        reversible.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``part_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_v1_partners_by_id(id_, request_options=request_options))

    async def get_v1_partners(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        status: Status1AffiliaterailComPartnersApiOrStr | None = None,
        group_id: str | None = None,
        email: str | None = None,
        handle: str | None = None,
        search: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PartnerList:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: group
            include: Extras to include: stats, tags
            status: Value sent with the request.
            group_id: Value sent with the request.
            email: Value sent with the request.
            handle: Value sent with the request.
            search: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Partners

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_partners(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                status=status,
                group_id=group_id,
                email=email,
                handle=handle,
                search=search,
                request_options=request_options,
            ),
        )

    async def get_v1_partners_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Partner:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``part_…``)
            expand: Relations to embed: group
            include: Extras to include: stats, tags
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The partner

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_partners_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    async def post_v1_partners(
        self, body: PartnerCreate | PartnerCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Partner:
        """Adds a partner directly (``status: active``) or into the review queue (``status: pending``). The handle is
        derived from the email when omitted. A duplicate answers 409 WITH the existing partner under ``existing``, so
        you can connect it to your system without a second lookup.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new partner

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization Email or handle already in use; the record you collided with rides along The request was
                understood and refused Rate limited: see Retry-After ``error`` is ``Error | V1Partners409Error1 |
                RawError``."""
        return unwrap(await self._with_raw_response.post_v1_partners(body, request_options=request_options))

    async def post_v1_partners_by_id(
        self,
        id_: str,
        body: PartnerUpdate | PartnerUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Partner:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``part_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated partner

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.post_v1_partners_by_id(id_, body, request_options=request_options))

    async def post_v1_partners_by_id_sso(
        self,
        id_: str,
        *,
        body: V1PartnersSsoRequest | V1PartnersSsoRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MagicLink:
        """A single-use magic link that signs the partner straight into their portal. Fifteen-minute life. Drop it into
        your own emails or app. Needs the umbrella ``write`` scope: a sign-in link is a session on the partner's portal,
        not a partner record, so no narrower scope hands one out.

        **Scope:** ``write``

        Args:
            id_: Prefixed id (``part_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The link

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After Magic links are not
                available yet ``error`` is ``Error | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_partners_by_id_sso(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncPartnersWithRawResponse:
        return self._with_raw_response


class PartnersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_v1_partners_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Deleted, DeleteV1PartnersByIdErrorBody]:
        """Removes the partner and everything attributed to them: links, referrals, customers, commissions, payouts. Not
        reversible.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``part_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/partners/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Deleted],
            error_mapper=delete_v1_partners_by_id_error_mapper,
            request_options=request_options,
        )

    def get_v1_partners(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        status: Status1AffiliaterailComPartnersApiOrStr | None = None,
        group_id: str | None = None,
        email: str | None = None,
        handle: str | None = None,
        search: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PartnerList, GetV1PartnersErrorBody]:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: group
            include: Extras to include: stats, tags
            status: Value sent with the request.
            group_id: Value sent with the request.
            email: Value sent with the request.
            handle: Value sent with the request.
            search: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/partners"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[Status1AffiliaterailComPartnersApiOrStr | None]("status", status),
                param[str | None]("group_id", group_id),
                param[str | None]("email", email),
                param[str | None]("handle", handle),
                param[str | None]("search", search),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[PartnerList],
            error_mapper=get_v1_partners_error_mapper,
            request_options=request_options,
        )

    def get_v1_partners_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Partner, GetV1PartnersByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``part_…``)
            expand: Relations to embed: group
            include: Extras to include: stats, tags
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/partners/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Partner],
            error_mapper=get_v1_partners_by_id_error_mapper,
            request_options=request_options,
        )

    def post_v1_partners(
        self, body: PartnerCreate | PartnerCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Partner, PostV1PartnersErrorBody]:
        """Adds a partner directly (``status: active``) or into the review queue (``status: pending``). The handle is
        derived from the email when omitted. A duplicate answers 409 WITH the existing partner under ``existing``, so
        you can connect it to your system without a second lookup.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/partners"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PartnerCreate | PartnerCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Partner],
            error_mapper=post_v1_partners_error_mapper,
            request_options=request_options,
        )

    def post_v1_partners_by_id(
        self, id_: str, body: PartnerUpdate | PartnerUpdateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Partner, PostV1PartnersByIdErrorBody]:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``part_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/partners/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PartnerUpdate | PartnerUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Partner],
            error_mapper=post_v1_partners_by_id_error_mapper,
            request_options=request_options,
        )

    def post_v1_partners_by_id_sso(
        self,
        id_: str,
        *,
        body: V1PartnersSsoRequest | V1PartnersSsoRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MagicLink, PostV1PartnersByIdSsoErrorBody]:
        """A single-use magic link that signs the partner straight into their portal. Fifteen-minute life. Drop it into
        your own emails or app. Needs the umbrella ``write`` scope: a sign-in link is a session on the partner's portal,
        not a partner record, so no narrower scope hands one out.

        **Scope:** ``write``

        Args:
            id_: Prefixed id (``part_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/partners/{id}/sso"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1PartnersSsoRequest | V1PartnersSsoRequestDict | None](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[MagicLink],
            error_mapper=post_v1_partners_by_id_sso_error_mapper,
            request_options=request_options,
        )


class AsyncPartnersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_v1_partners_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Deleted, DeleteV1PartnersByIdErrorBody]:
        """Removes the partner and everything attributed to them: links, referrals, customers, commissions, payouts. Not
        reversible.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``part_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/partners/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Deleted],
            error_mapper=delete_v1_partners_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_v1_partners(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        status: Status1AffiliaterailComPartnersApiOrStr | None = None,
        group_id: str | None = None,
        email: str | None = None,
        handle: str | None = None,
        search: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PartnerList, GetV1PartnersErrorBody]:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: group
            include: Extras to include: stats, tags
            status: Value sent with the request.
            group_id: Value sent with the request.
            email: Value sent with the request.
            handle: Value sent with the request.
            search: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/partners"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[Status1AffiliaterailComPartnersApiOrStr | None]("status", status),
                param[str | None]("group_id", group_id),
                param[str | None]("email", email),
                param[str | None]("handle", handle),
                param[str | None]("search", search),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[PartnerList],
            error_mapper=get_v1_partners_error_mapper,
            request_options=request_options,
        )

    async def get_v1_partners_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Partner, GetV1PartnersByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``part_…``)
            expand: Relations to embed: group
            include: Extras to include: stats, tags
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/partners/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Partner],
            error_mapper=get_v1_partners_by_id_error_mapper,
            request_options=request_options,
        )

    async def post_v1_partners(
        self, body: PartnerCreate | PartnerCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Partner, PostV1PartnersErrorBody]:
        """Adds a partner directly (``status: active``) or into the review queue (``status: pending``). The handle is
        derived from the email when omitted. A duplicate answers 409 WITH the existing partner under ``existing``, so
        you can connect it to your system without a second lookup.

        **Scope:** ``partners:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/partners"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PartnerCreate | PartnerCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Partner],
            error_mapper=post_v1_partners_error_mapper,
            request_options=request_options,
        )

    async def post_v1_partners_by_id(
        self,
        id_: str,
        body: PartnerUpdate | PartnerUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Partner, PostV1PartnersByIdErrorBody]:
        """**Scope:** ``partners:write`` (or ``write``)

        Args:
            id_: Prefixed id (``part_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/partners/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PartnerUpdate | PartnerUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Partner],
            error_mapper=post_v1_partners_by_id_error_mapper,
            request_options=request_options,
        )

    async def post_v1_partners_by_id_sso(
        self,
        id_: str,
        *,
        body: V1PartnersSsoRequest | V1PartnersSsoRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MagicLink, PostV1PartnersByIdSsoErrorBody]:
        """A single-use magic link that signs the partner straight into their portal. Fifteen-minute life. Drop it into
        your own emails or app. Needs the umbrella ``write`` scope: a sign-in link is a session on the partner's portal,
        not a partner record, so no narrower scope hands one out.

        **Scope:** ``write``

        Args:
            id_: Prefixed id (``part_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/partners/{id}/sso"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1PartnersSsoRequest | V1PartnersSsoRequestDict | None](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[MagicLink],
            error_mapper=post_v1_partners_by_id_sso_error_mapper,
            request_options=request_options,
        )
