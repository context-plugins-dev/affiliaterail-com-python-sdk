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
from ..errors.delete_v1_rules_by_id_error import DeleteV1RulesByIdErrorBody, delete_v1_rules_by_id_error_mapper
from ..errors.get_v1_rules_by_id_error import GetV1RulesByIdErrorBody, get_v1_rules_by_id_error_mapper
from ..errors.get_v1_rules_by_id_revisions_error import (
    GetV1RulesByIdRevisionsErrorBody,
    get_v1_rules_by_id_revisions_error_mapper,
)
from ..errors.get_v1_rules_error import GetV1RulesErrorBody, get_v1_rules_error_mapper
from ..errors.post_v1_rules_by_id_error import PostV1RulesByIdErrorBody, post_v1_rules_by_id_error_mapper
from ..errors.post_v1_rules_error import PostV1RulesErrorBody, post_v1_rules_error_mapper
from ..models.deleted import Deleted
from ..models.enums.status_affiliaterail_com_commission_rules_api import StatusAffiliaterailComCommissionRulesApiOrStr
from ..models.rule import Rule
from ..models.rule_create import RuleCreate, RuleCreateDict
from ..models.rule_list import RuleList
from ..models.rule_revision_list import RuleRevisionList
from ..models.rule_update import RuleUpdate, RuleUpdateDict
from ..models.unions.expand import Expand, ExpandDict
from ..models.unions.include import Include, IncludeDict
from ..server.server import Server


class CommissionRules:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CommissionRulesWithRawResponse(client, server, auth)

    def delete_v1_rules_by_id(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Deleted:
        """Commissions it produced keep their ``rule_id`` for the audit trail.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``flw_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.delete_v1_rules_by_id(id_, request_options=request_options))

    def get_v1_rules(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        status: StatusAffiliaterailComCommissionRulesApiOrStr | None = None,
        group_id: str | None = None,
        partner_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RuleList:
        """Ordered by ``priority`` then specificity (partner beats group beats program-wide). Each rule carries its
        ordered ``branches``; the first matching branch wins, falling back to the rule's own rate.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: group, partner
            include: Nothing to include on this resource
            status: Value sent with the request.
            group_id: Value sent with the request.
            partner_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Commission rules

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_rules(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                status=status,
                group_id=group_id,
                partner_id=partner_id,
                request_options=request_options,
            ),
        )

    def get_v1_rules_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Rule:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``flw_…``)
            expand: Relations to embed: group, partner
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The rule

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_rules_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    def get_v1_rules_by_id_revisions(
        self, id_: str, *, limit: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> RuleRevisionList:
        """Every version this rule has been in, newest first. A revision holds the rule as it stood BEFORE one edit, so
        the revisions plus the live rule are its whole history: ``created_at`` is the moment that version stopped being
        true, and the version before it ran until then. A rule nobody has edited has no revisions. Rate changes here are
        forward-only and are never grandfathered, so this is a record and not an undo.

        **Scope:** ``read``

        Args:
            id_: Prefixed id (``flw_…``)
            limit: 1 to 100, default 25
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Revisions, newest first

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_rules_by_id_revisions(id_, limit=limit, request_options=request_options)
        )

    def post_v1_rules(
        self, body: RuleCreate | RuleCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Rule:
        """Counts against the plan's commission-rule quota. Scope to a group or a partner, not both.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new rule

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_rules(body, request_options=request_options))

    def post_v1_rules_by_id(
        self, id_: str, body: RuleUpdate | RuleUpdateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Rule:
        """Send the whole rule. ``branches`` replaces the list: branches with an ``id`` are kept (and the commissions
        citing them keep pointing at them), the rest are created, omitted ones are deleted.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``flw_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated rule

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_rules_by_id(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> CommissionRulesWithRawResponse:
        return self._with_raw_response


class AsyncCommissionRules:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCommissionRulesWithRawResponse(client, server, auth)

    async def delete_v1_rules_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Deleted:
        """Commissions it produced keep their ``rule_id`` for the audit trail.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``flw_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_v1_rules_by_id(id_, request_options=request_options))

    async def get_v1_rules(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        status: StatusAffiliaterailComCommissionRulesApiOrStr | None = None,
        group_id: str | None = None,
        partner_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RuleList:
        """Ordered by ``priority`` then specificity (partner beats group beats program-wide). Each rule carries its
        ordered ``branches``; the first matching branch wins, falling back to the rule's own rate.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: group, partner
            include: Nothing to include on this resource
            status: Value sent with the request.
            group_id: Value sent with the request.
            partner_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Commission rules

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_rules(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                status=status,
                group_id=group_id,
                partner_id=partner_id,
                request_options=request_options,
            ),
        )

    async def get_v1_rules_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Rule:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``flw_…``)
            expand: Relations to embed: group, partner
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The rule

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_rules_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    async def get_v1_rules_by_id_revisions(
        self, id_: str, *, limit: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> RuleRevisionList:
        """Every version this rule has been in, newest first. A revision holds the rule as it stood BEFORE one edit, so
        the revisions plus the live rule are its whole history: ``created_at`` is the moment that version stopped being
        true, and the version before it ran until then. A rule nobody has edited has no revisions. Rate changes here are
        forward-only and are never grandfathered, so this is a record and not an undo.

        **Scope:** ``read``

        Args:
            id_: Prefixed id (``flw_…``)
            limit: 1 to 100, default 25
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Revisions, newest first

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_rules_by_id_revisions(
                id_, limit=limit, request_options=request_options
            ),
        )

    async def post_v1_rules(
        self, body: RuleCreate | RuleCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Rule:
        """Counts against the plan's commission-rule quota. Scope to a group or a partner, not both.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new rule

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.post_v1_rules(body, request_options=request_options))

    async def post_v1_rules_by_id(
        self, id_: str, body: RuleUpdate | RuleUpdateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Rule:
        """Send the whole rule. ``branches`` replaces the list: branches with an ``id`` are kept (and the commissions
        citing them keep pointing at them), the rest are created, omitted ones are deleted.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``flw_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated rule

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.post_v1_rules_by_id(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCommissionRulesWithRawResponse:
        return self._with_raw_response


class CommissionRulesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_v1_rules_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Deleted, DeleteV1RulesByIdErrorBody]:
        """Commissions it produced keep their ``rule_id`` for the audit trail.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``flw_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/rules/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Deleted],
            error_mapper=delete_v1_rules_by_id_error_mapper,
            request_options=request_options,
        )

    def get_v1_rules(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        status: StatusAffiliaterailComCommissionRulesApiOrStr | None = None,
        group_id: str | None = None,
        partner_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RuleList, GetV1RulesErrorBody]:
        """Ordered by ``priority`` then specificity (partner beats group beats program-wide). Each rule carries its
        ordered ``branches``; the first matching branch wins, falling back to the rule's own rate.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: group, partner
            include: Nothing to include on this resource
            status: Value sent with the request.
            group_id: Value sent with the request.
            partner_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/rules"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[StatusAffiliaterailComCommissionRulesApiOrStr | None]("status", status),
                param[str | None]("group_id", group_id),
                param[str | None]("partner_id", partner_id),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[RuleList],
            error_mapper=get_v1_rules_error_mapper,
            request_options=request_options,
        )

    def get_v1_rules_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Rule, GetV1RulesByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``flw_…``)
            expand: Relations to embed: group, partner
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/rules/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Rule],
            error_mapper=get_v1_rules_by_id_error_mapper,
            request_options=request_options,
        )

    def get_v1_rules_by_id_revisions(
        self, id_: str, *, limit: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RuleRevisionList, GetV1RulesByIdRevisionsErrorBody]:
        """Every version this rule has been in, newest first. A revision holds the rule as it stood BEFORE one edit, so
        the revisions plus the live rule are its whole history: ``created_at`` is the moment that version stopped being
        true, and the version before it ran until then. A rule nobody has edited has no revisions. Rate changes here are
        forward-only and are never grandfathered, so this is a record and not an undo.

        **Scope:** ``read``

        Args:
            id_: Prefixed id (``flw_…``)
            limit: 1 to 100, default 25
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/rules/{id}/revisions"),
            path_params=[param[str]("id", id_)],
            query_params=[param[str | None]("limit", limit)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[RuleRevisionList],
            error_mapper=get_v1_rules_by_id_revisions_error_mapper,
            request_options=request_options,
        )

    def post_v1_rules(
        self, body: RuleCreate | RuleCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Rule, PostV1RulesErrorBody]:
        """Counts against the plan's commission-rule quota. Scope to a group or a partner, not both.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/rules"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RuleCreate | RuleCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Rule],
            error_mapper=post_v1_rules_error_mapper,
            request_options=request_options,
        )

    def post_v1_rules_by_id(
        self, id_: str, body: RuleUpdate | RuleUpdateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Rule, PostV1RulesByIdErrorBody]:
        """Send the whole rule. ``branches`` replaces the list: branches with an ``id`` are kept (and the commissions
        citing them keep pointing at them), the rest are created, omitted ones are deleted.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``flw_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/rules/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RuleUpdate | RuleUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Rule],
            error_mapper=post_v1_rules_by_id_error_mapper,
            request_options=request_options,
        )


class AsyncCommissionRulesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_v1_rules_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Deleted, DeleteV1RulesByIdErrorBody]:
        """Commissions it produced keep their ``rule_id`` for the audit trail.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``flw_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/rules/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Deleted],
            error_mapper=delete_v1_rules_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_v1_rules(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        status: StatusAffiliaterailComCommissionRulesApiOrStr | None = None,
        group_id: str | None = None,
        partner_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RuleList, GetV1RulesErrorBody]:
        """Ordered by ``priority`` then specificity (partner beats group beats program-wide). Each rule carries its
        ordered ``branches``; the first matching branch wins, falling back to the rule's own rate.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: group, partner
            include: Nothing to include on this resource
            status: Value sent with the request.
            group_id: Value sent with the request.
            partner_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/rules"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[StatusAffiliaterailComCommissionRulesApiOrStr | None]("status", status),
                param[str | None]("group_id", group_id),
                param[str | None]("partner_id", partner_id),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[RuleList],
            error_mapper=get_v1_rules_error_mapper,
            request_options=request_options,
        )

    async def get_v1_rules_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Rule, GetV1RulesByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``flw_…``)
            expand: Relations to embed: group, partner
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/rules/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Rule],
            error_mapper=get_v1_rules_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_v1_rules_by_id_revisions(
        self, id_: str, *, limit: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RuleRevisionList, GetV1RulesByIdRevisionsErrorBody]:
        """Every version this rule has been in, newest first. A revision holds the rule as it stood BEFORE one edit, so
        the revisions plus the live rule are its whole history: ``created_at`` is the moment that version stopped being
        true, and the version before it ran until then. A rule nobody has edited has no revisions. Rate changes here are
        forward-only and are never grandfathered, so this is a record and not an undo.

        **Scope:** ``read``

        Args:
            id_: Prefixed id (``flw_…``)
            limit: 1 to 100, default 25
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/rules/{id}/revisions"),
            path_params=[param[str]("id", id_)],
            query_params=[param[str | None]("limit", limit)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[RuleRevisionList],
            error_mapper=get_v1_rules_by_id_revisions_error_mapper,
            request_options=request_options,
        )

    async def post_v1_rules(
        self, body: RuleCreate | RuleCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Rule, PostV1RulesErrorBody]:
        """Counts against the plan's commission-rule quota. Scope to a group or a partner, not both.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/rules"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RuleCreate | RuleCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Rule],
            error_mapper=post_v1_rules_error_mapper,
            request_options=request_options,
        )

    async def post_v1_rules_by_id(
        self, id_: str, body: RuleUpdate | RuleUpdateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Rule, PostV1RulesByIdErrorBody]:
        """Send the whole rule. ``branches`` replaces the list: branches with an ``id`` are kept (and the commissions
        citing them keep pointing at them), the rest are created, omitted ones are deleted.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``flw_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/rules/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RuleUpdate | RuleUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Rule],
            error_mapper=post_v1_rules_by_id_error_mapper,
            request_options=request_options,
        )
