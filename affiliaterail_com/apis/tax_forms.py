from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_v1_tax_form_statuses_by_id_error import (
    GetV1TaxFormStatusesByIdErrorBody,
    get_v1_tax_form_statuses_by_id_error_mapper,
)
from ..errors.get_v1_tax_form_statuses_error import GetV1TaxFormStatusesErrorBody, get_v1_tax_form_statuses_error_mapper
from ..models.enums.status_affiliaterail_com_tax_forms_api import StatusAffiliaterailComTaxFormsApiOrStr
from ..models.tax_form_status import TaxFormStatus
from ..models.tax_form_status_list import TaxFormStatusList
from ..models.unions.expand import Expand, ExpandDict
from ..models.unions.include import Include, IncludeDict
from ..server.server import Server


class TaxForms:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TaxFormsWithRawResponse(client, server, auth)

    def get_v1_tax_form_statuses(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        status: StatusAffiliaterailComTaxFormsApiOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TaxFormStatusList:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            status: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Statuses

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_tax_form_statuses(
                program_id,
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

    def get_v1_tax_form_statuses_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TaxFormStatus:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``tax_…``)
            expand: Relations to embed: partner
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The status

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_tax_form_statuses_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> TaxFormsWithRawResponse:
        return self._with_raw_response


class AsyncTaxForms:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTaxFormsWithRawResponse(client, server, auth)

    async def get_v1_tax_form_statuses(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        status: StatusAffiliaterailComTaxFormsApiOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TaxFormStatusList:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            status: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Statuses

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_tax_form_statuses(
                program_id,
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

    async def get_v1_tax_form_statuses_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TaxFormStatus:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``tax_…``)
            expand: Relations to embed: partner
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The status

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_tax_form_statuses_by_id(
                id_, expand=expand, include=include, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTaxFormsWithRawResponse:
        return self._with_raw_response


class TaxFormsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_v1_tax_form_statuses(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        status: StatusAffiliaterailComTaxFormsApiOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TaxFormStatusList, GetV1TaxFormStatusesErrorBody]:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            status: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/tax_form_statuses"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[str | None]("partner_id", partner_id),
                param[StatusAffiliaterailComTaxFormsApiOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[TaxFormStatusList],
            error_mapper=get_v1_tax_form_statuses_error_mapper,
            request_options=request_options,
        )

    def get_v1_tax_form_statuses_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TaxFormStatus, GetV1TaxFormStatusesByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``tax_…``)
            expand: Relations to embed: partner
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/tax_form_statuses/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[TaxFormStatus],
            error_mapper=get_v1_tax_form_statuses_by_id_error_mapper,
            request_options=request_options,
        )


class AsyncTaxFormsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_v1_tax_form_statuses(
        self,
        program_id: str,
        *,
        limit: str | None = None,
        starting_after: str | None = None,
        ending_before: str | None = None,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        partner_id: str | None = None,
        status: StatusAffiliaterailComTaxFormsApiOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TaxFormStatusList, GetV1TaxFormStatusesErrorBody]:
        """**Scope:** ``read``

        Args:
            program_id: Required on every list
            limit: 1 to 100, default 25
            starting_after: Object id; returns the page after it (older)
            ending_before: Object id; returns the page before it (newer)
            expand: Relations to embed: partner
            include: Nothing to include on this resource
            partner_id: Value sent with the request.
            status: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/tax_form_statuses"),
            query_params=[
                param[str]("program_id", program_id),
                param[str | None]("limit", limit),
                param[str | None]("starting_after", starting_after),
                param[str | None]("ending_before", ending_before),
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
                param[str | None]("partner_id", partner_id),
                param[StatusAffiliaterailComTaxFormsApiOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[TaxFormStatusList],
            error_mapper=get_v1_tax_form_statuses_error_mapper,
            request_options=request_options,
        )

    async def get_v1_tax_form_statuses_by_id(
        self,
        id_: str,
        *,
        expand: Expand | ExpandDict | None = None,
        include: Include | IncludeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TaxFormStatus, GetV1TaxFormStatusesByIdErrorBody]:
        """**Scope:** ``read``

        Args:
            id_: Prefixed id (``tax_…``)
            expand: Relations to embed: partner
            include: Nothing to include on this resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/tax_form_statuses/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[Expand | ExpandDict | None]("expand[]", expand),
                param[Include | IncludeDict | None]("include[]", include),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[TaxFormStatus],
            error_mapper=get_v1_tax_form_statuses_by_id_error_mapper,
            request_options=request_options,
        )
