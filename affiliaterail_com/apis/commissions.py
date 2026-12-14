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
from ..errors.get_v1_commissions_by_id_error import GetV1CommissionsByIdErrorBody, get_v1_commissions_by_id_error_mapper
from ..errors.get_v1_commissions_error import GetV1CommissionsErrorBody, get_v1_commissions_error_mapper
from ..errors.get_v1_commissions_maturing_error import (
    GetV1CommissionsMaturingErrorBody,
    get_v1_commissions_maturing_error_mapper,
)
from ..errors.post_v1_commissions_by_id_approve_error import (
    PostV1CommissionsByIdApproveErrorBody,
    post_v1_commissions_by_id_approve_error_mapper,
)
from ..errors.post_v1_commissions_by_id_reject_error import (
    PostV1CommissionsByIdRejectErrorBody,
    post_v1_commissions_by_id_reject_error_mapper,
)
from ..errors.post_v1_commissions_error import PostV1CommissionsErrorBody, post_v1_commissions_error_mapper
from ..models.commission import Commission
from ..models.commission_create import CommissionCreate, CommissionCreateDict
from ..models.commission_decision import CommissionDecision, CommissionDecisionDict
from ..models.commission_list import CommissionList
from ..models.commission_reject import CommissionReject, CommissionRejectDict
from ..models.enums.kind import KindOrStr
from ..models.enums.status_affiliaterail_com_commissions_api import StatusAffiliaterailComCommissionsApiOrStr
from ..models.enums.status_get_v1_commissions_maturing import StatusGetV1CommissionsMaturingOrStr
from ..models.maturing_commission_list import MaturingCommissionList
from ..models.unions.expand import Expand, ExpandDict
from ..models.unions.include import Include, IncludeDict
from ..server.server import Server


class Commissions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CommissionsWithRawResponse(client, server, auth)

    def get_v1_commissions(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        status: StatusAffiliaterailComCommissionsApiOrStr | None = None,
        sale_id: str | None = None,
        payout_id: str | None = None,
        kind: KindOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CommissionList:
        """Every commission says which rule and which branch produced it.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, customer, sale, payout, rule
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            status: Value sent with the request.
            sale_id: Value sent with the request.
            payout_id: Value sent with the request.
            kind: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Commissions

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_commissions(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                partner_id=partner_id,
                status=status,
                sale_id=sale_id,
                payout_id=payout_id,
                kind=kind,
                request_options=request_options,
            ),
        )

    def get_v1_commissions_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Commission:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``com_…``)
            expand: Relations to embed: partner, customer, sale, payout, rule
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The commission

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_commissions_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    def get_v1_commissions_maturing(
        self,
        program_id: str,
        from_: str,
        to: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        status: StatusGetV1CommissionsMaturingOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MaturingCommissionList:
        """Commissions whose ``mature_at`` falls inside the inclusive range, oldest first, straight off the maturity
        index. This answers the most common partner question, when am I paid: ``approved`` commissions become payable at
        ``mature_at``; ``pending`` ones still need approval first, so filter by ``status`` when you only want the
        certain money. Amounts are integer minor units with their currency, as everywhere.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            from_: ISO-8601, inclusive. Required.
            to: ISO-8601, inclusive. Required.
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, customer, sale, payout, rule
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            status: Default: both
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Commissions in maturity order

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_commissions_maturing(
                program_id,
                from_,
                to,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                partner_id=partner_id,
                status=status,
                request_options=request_options,
            ),
        )

    def post_v1_commissions(
        self, body: CommissionCreate | CommissionCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Commission:
        """A commission the engine did not produce: a bonus, or a missed referral attached to a sale. Approved on
        creation, held for the program's holding period, audited with your reason.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new commission

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.post_v1_commissions(body, request_options=request_options))

    def post_v1_commissions_by_id_approve(
        self,
        id_: str,
        *,
        body: CommissionDecision | CommissionDecisionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Commission:
        """``pending`` -> ``approved``, or straight to ``due`` when the holding period has already run. Anything else is
        refused with the reason.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``com_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The commission

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_commissions_by_id_approve(id_, body=body, request_options=request_options)
        )

    def post_v1_commissions_by_id_reject(
        self,
        id_: str,
        body: CommissionReject | CommissionRejectDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Commission:
        """Unpaid only. The reason is required and lands in the audit log and the partner's view.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``com_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The commission

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_commissions_by_id_reject(id_, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CommissionsWithRawResponse:
        return self._with_raw_response


class AsyncCommissions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCommissionsWithRawResponse(client, server, auth)

    async def get_v1_commissions(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        status: StatusAffiliaterailComCommissionsApiOrStr | None = None,
        sale_id: str | None = None,
        payout_id: str | None = None,
        kind: KindOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CommissionList:
        """Every commission says which rule and which branch produced it.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, customer, sale, payout, rule
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            status: Value sent with the request.
            sale_id: Value sent with the request.
            payout_id: Value sent with the request.
            kind: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Commissions

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_commissions(
                program_id,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                partner_id=partner_id,
                status=status,
                sale_id=sale_id,
                payout_id=payout_id,
                kind=kind,
                request_options=request_options,
            ),
        )

    async def get_v1_commissions_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Commission:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``com_…``)
            expand: Relations to embed: partner, customer, sale, payout, rule
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The commission

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_commissions_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    async def get_v1_commissions_maturing(
        self,
        program_id: str,
        from_: str,
        to: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        status: StatusGetV1CommissionsMaturingOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MaturingCommissionList:
        """Commissions whose ``mature_at`` falls inside the inclusive range, oldest first, straight off the maturity
        index. This answers the most common partner question, when am I paid: ``approved`` commissions become payable at
        ``mature_at``; ``pending`` ones still need approval first, so filter by ``status`` when you only want the
        certain money. Amounts are integer minor units with their currency, as everywhere.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            from_: ISO-8601, inclusive. Required.
            to: ISO-8601, inclusive. Required.
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, customer, sale, payout, rule
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            status: Default: both
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Commissions in maturity order

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_commissions_maturing(
                program_id,
                from_,
                to,
                limit=limit,
                starting_after=starting_after,
                ending_before=ending_before,
                expand=expand,
                include=include,
                partner_id=partner_id,
                status=status,
                request_options=request_options,
            ),
        )

    async def post_v1_commissions(
        self, body: CommissionCreate | CommissionCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Commission:
        """A commission the engine did not produce: a bonus, or a missed referral attached to a sale. Approved on
        creation, held for the program's holding period, audited with your reason.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new commission

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.post_v1_commissions(body, request_options=request_options))

    async def post_v1_commissions_by_id_approve(
        self,
        id_: str,
        *,
        body: CommissionDecision | CommissionDecisionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Commission:
        """``pending`` -> ``approved``, or straight to ``due`` when the holding period has already run. Anything else is
        refused with the reason.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``com_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The commission

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_commissions_by_id_approve(
                id_, body=body, request_options=request_options
            ),
        )

    async def post_v1_commissions_by_id_reject(
        self,
        id_: str,
        body: CommissionReject | CommissionRejectDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Commission:
        """Unpaid only. The reason is required and lands in the audit log and the partner's view.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``com_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The commission

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_commissions_by_id_reject(id_, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCommissionsWithRawResponse:
        return self._with_raw_response


class CommissionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_v1_commissions(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        status: StatusAffiliaterailComCommissionsApiOrStr | None = None,
        sale_id: str | None = None,
        payout_id: str | None = None,
        kind: KindOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CommissionList, GetV1CommissionsErrorBody]:
        """Every commission says which rule and which branch produced it.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, customer, sale, payout, rule
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            status: Value sent with the request.
            sale_id: Value sent with the request.
            payout_id: Value sent with the request.
            kind: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/commissions"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[str | None]("partner_id", partner_id),
                param[StatusAffiliaterailComCommissionsApiOrStr | None]("status", status),
                param[str | None]("sale_id", sale_id),
                param[str | None]("payout_id", payout_id),
                param[KindOrStr | None]("kind", kind),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[CommissionList],
            error_mapper=get_v1_commissions_error_mapper,
            request_options=request_options,
        )

    def get_v1_commissions_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Commission, GetV1CommissionsByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``com_…``)
            expand: Relations to embed: partner, customer, sale, payout, rule
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/commissions/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Commission],
            error_mapper=get_v1_commissions_by_id_error_mapper,
            request_options=request_options,
        )

    def get_v1_commissions_maturing(
        self,
        program_id: str,
        from_: str,
        to: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        status: StatusGetV1CommissionsMaturingOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MaturingCommissionList, GetV1CommissionsMaturingErrorBody]:
        """Commissions whose ``mature_at`` falls inside the inclusive range, oldest first, straight off the maturity
        index. This answers the most common partner question, when am I paid: ``approved`` commissions become payable at
        ``mature_at``; ``pending`` ones still need approval first, so filter by ``status`` when you only want the
        certain money. Amounts are integer minor units with their currency, as everywhere.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            from_: ISO-8601, inclusive. Required.
            to: ISO-8601, inclusive. Required.
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, customer, sale, payout, rule
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            status: Default: both
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/commissions/maturing"),
            query_params=[
                param[str]("program_id", program_id),
                param[str]("from", from_),
                param[str]("to", to),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[str | None]("partner_id", partner_id),
                param[StatusGetV1CommissionsMaturingOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[MaturingCommissionList],
            error_mapper=get_v1_commissions_maturing_error_mapper,
            request_options=request_options,
        )

    def post_v1_commissions(
        self, body: CommissionCreate | CommissionCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Commission, PostV1CommissionsErrorBody]:
        """A commission the engine did not produce: a bonus, or a missed referral attached to a sale. Approved on
        creation, held for the program's holding period, audited with your reason.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/commissions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CommissionCreate | CommissionCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Commission],
            error_mapper=post_v1_commissions_error_mapper,
            request_options=request_options,
        )

    def post_v1_commissions_by_id_approve(
        self,
        id_: str,
        *,
        body: CommissionDecision | CommissionDecisionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Commission, PostV1CommissionsByIdApproveErrorBody]:
        """``pending`` -> ``approved``, or straight to ``due`` when the holding period has already run. Anything else is
        refused with the reason.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``com_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/commissions/{id}/approve"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CommissionDecision | CommissionDecisionDict | None](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Commission],
            error_mapper=post_v1_commissions_by_id_approve_error_mapper,
            request_options=request_options,
        )

    def post_v1_commissions_by_id_reject(
        self,
        id_: str,
        body: CommissionReject | CommissionRejectDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Commission, PostV1CommissionsByIdRejectErrorBody]:
        """Unpaid only. The reason is required and lands in the audit log and the partner's view.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``com_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/commissions/{id}/reject"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CommissionReject | CommissionRejectDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Commission],
            error_mapper=post_v1_commissions_by_id_reject_error_mapper,
            request_options=request_options,
        )


class AsyncCommissionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_v1_commissions(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        status: StatusAffiliaterailComCommissionsApiOrStr | None = None,
        sale_id: str | None = None,
        payout_id: str | None = None,
        kind: KindOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CommissionList, GetV1CommissionsErrorBody]:
        """Every commission says which rule and which branch produced it.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, customer, sale, payout, rule
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            status: Value sent with the request.
            sale_id: Value sent with the request.
            payout_id: Value sent with the request.
            kind: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/commissions"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[str | None]("partner_id", partner_id),
                param[StatusAffiliaterailComCommissionsApiOrStr | None]("status", status),
                param[str | None]("sale_id", sale_id),
                param[str | None]("payout_id", payout_id),
                param[KindOrStr | None]("kind", kind),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[CommissionList],
            error_mapper=get_v1_commissions_error_mapper,
            request_options=request_options,
        )

    async def get_v1_commissions_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Commission, GetV1CommissionsByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``com_…``)
            expand: Relations to embed: partner, customer, sale, payout, rule
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/commissions/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Commission],
            error_mapper=get_v1_commissions_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_v1_commissions_maturing(
        self,
        program_id: str,
        from_: str,
        to: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        status: StatusGetV1CommissionsMaturingOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MaturingCommissionList, GetV1CommissionsMaturingErrorBody]:
        """Commissions whose ``mature_at`` falls inside the inclusive range, oldest first, straight off the maturity
        index. This answers the most common partner question, when am I paid: ``approved`` commissions become payable at
        ``mature_at``; ``pending`` ones still need approval first, so filter by ``status`` when you only want the
        certain money. Amounts are integer minor units with their currency, as everywhere.

        **Scope:** ``read``

        Args:
            program_id: Required on every list
            from_: ISO-8601, inclusive. Required.
            to: ISO-8601, inclusive. Required.
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner, customer, sale, payout, rule
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            status: Default: both
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/commissions/maturing"),
            query_params=[
                param[str]("program_id", program_id),
                param[str]("from", from_),
                param[str]("to", to),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[str | None]("partner_id", partner_id),
                param[StatusGetV1CommissionsMaturingOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[MaturingCommissionList],
            error_mapper=get_v1_commissions_maturing_error_mapper,
            request_options=request_options,
        )

    async def post_v1_commissions(
        self, body: CommissionCreate | CommissionCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Commission, PostV1CommissionsErrorBody]:
        """A commission the engine did not produce: a bonus, or a missed referral attached to a sale. Approved on
        creation, held for the program's holding period, audited with your reason.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/commissions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CommissionCreate | CommissionCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Commission],
            error_mapper=post_v1_commissions_error_mapper,
            request_options=request_options,
        )

    async def post_v1_commissions_by_id_approve(
        self,
        id_: str,
        *,
        body: CommissionDecision | CommissionDecisionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Commission, PostV1CommissionsByIdApproveErrorBody]:
        """``pending`` -> ``approved``, or straight to ``due`` when the holding period has already run. Anything else is
        refused with the reason.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``com_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/commissions/{id}/approve"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CommissionDecision | CommissionDecisionDict | None](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Commission],
            error_mapper=post_v1_commissions_by_id_approve_error_mapper,
            request_options=request_options,
        )

    async def post_v1_commissions_by_id_reject(
        self,
        id_: str,
        body: CommissionReject | CommissionRejectDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Commission, PostV1CommissionsByIdRejectErrorBody]:
        """Unpaid only. The reason is required and lands in the audit log and the partner's view.

        **Scope:** ``commissions:write`` (or ``write``)

        Args:
            id_: Prefixed id (``com_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/commissions/{id}/reject"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CommissionReject | CommissionRejectDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Commission],
            error_mapper=post_v1_commissions_by_id_reject_error_mapper,
            request_options=request_options,
        )
