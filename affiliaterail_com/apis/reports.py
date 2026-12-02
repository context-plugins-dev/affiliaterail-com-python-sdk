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
from ..errors.get_v1_reports_error import GetV1ReportsErrorBody, get_v1_reports_error_mapper
from ..models.enums.compare import Compare, CompareOrStr
from ..models.enums.dimension import Dimension, DimensionOrStr
from ..models.enums.granularity import Granularity, GranularityOrStr
from ..models.report import Report
from ..server.server import Server


class Reports:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ReportsWithRawResponse(client, server, auth)

    def get_v1_reports(
        self,
        program_id: str,
        *,
        dimension: DimensionOrStr | None = Dimension.PARTNER,
        from_: str | None = None,
        to: str | None = None,
        partner_id: str | None = None,
        group_id: str | None = None,
        tag_id: str | None = None,
        granularity: GranularityOrStr | None = Granularity.MONTH,
        compare: CompareOrStr | None = Compare.PREVIOUS_PERIOD,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Report:
        """Clicks, leads, customers, sales, refunds, revenue and commissions, cut by ``dimension`` over an inclusive
        range. Rows keyed ``direct`` are money that arrived without a partner; filtering by partner, group or tag
        reports that slice of the partner programme and excludes direct money. The window of the same length immediately
        before ``from`` rides along as ``previous_period`` with a basis-point ``delta``, so a chart never needs two
        round trips; pass ``compare=none`` to skip it. ``drill_down_config`` says how a row's key becomes a filter.

        **Scope:** ``read``

        Args:
            program_id: Value sent with the request.
            dimension: Value sent with the request.
            from_: ISO date, inclusive. Defaults to twelve months back.
            to: ISO date, inclusive. Defaults to now.
            partner_id: Value sent with the request.
            group_id: Value sent with the request.
            tag_id: Value sent with the request.
            granularity: Bucket size for the period dimension
            compare: ``previous_period`` (the default) returns the preceding window and the delta in the same response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The report

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_reports(
                program_id,
                dimension=dimension,
                from_=from_,
                to=to,
                partner_id=partner_id,
                group_id=group_id,
                tag_id=tag_id,
                granularity=granularity,
                compare=compare,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ReportsWithRawResponse:
        return self._with_raw_response


class AsyncReports:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncReportsWithRawResponse(client, server, auth)

    async def get_v1_reports(
        self,
        program_id: str,
        *,
        dimension: DimensionOrStr | None = Dimension.PARTNER,
        from_: str | None = None,
        to: str | None = None,
        partner_id: str | None = None,
        group_id: str | None = None,
        tag_id: str | None = None,
        granularity: GranularityOrStr | None = Granularity.MONTH,
        compare: CompareOrStr | None = Compare.PREVIOUS_PERIOD,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Report:
        """Clicks, leads, customers, sales, refunds, revenue and commissions, cut by ``dimension`` over an inclusive
        range. Rows keyed ``direct`` are money that arrived without a partner; filtering by partner, group or tag
        reports that slice of the partner programme and excludes direct money. The window of the same length immediately
        before ``from`` rides along as ``previous_period`` with a basis-point ``delta``, so a chart never needs two
        round trips; pass ``compare=none`` to skip it. ``drill_down_config`` says how a row's key becomes a filter.

        **Scope:** ``read``

        Args:
            program_id: Value sent with the request.
            dimension: Value sent with the request.
            from_: ISO date, inclusive. Defaults to twelve months back.
            to: ISO date, inclusive. Defaults to now.
            partner_id: Value sent with the request.
            group_id: Value sent with the request.
            tag_id: Value sent with the request.
            granularity: Bucket size for the period dimension
            compare: ``previous_period`` (the default) returns the preceding window and the delta in the same response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The report

        Raises:
            ApiError: Invalid request Missing or unknown API key Key lacks the required scope No such object in your
                organization The request was understood and refused Rate limited: see Retry-After ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_reports(
                program_id,
                dimension=dimension,
                from_=from_,
                to=to,
                partner_id=partner_id,
                group_id=group_id,
                tag_id=tag_id,
                granularity=granularity,
                compare=compare,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncReportsWithRawResponse:
        return self._with_raw_response


class ReportsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_v1_reports(
        self,
        program_id: str,
        *,
        dimension: DimensionOrStr | None = Dimension.PARTNER,
        from_: str | None = None,
        to: str | None = None,
        partner_id: str | None = None,
        group_id: str | None = None,
        tag_id: str | None = None,
        granularity: GranularityOrStr | None = Granularity.MONTH,
        compare: CompareOrStr | None = Compare.PREVIOUS_PERIOD,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Report, GetV1ReportsErrorBody]:
        """Clicks, leads, customers, sales, refunds, revenue and commissions, cut by ``dimension`` over an inclusive
        range. Rows keyed ``direct`` are money that arrived without a partner; filtering by partner, group or tag
        reports that slice of the partner programme and excludes direct money. The window of the same length immediately
        before ``from`` rides along as ``previous_period`` with a basis-point ``delta``, so a chart never needs two
        round trips; pass ``compare=none`` to skip it. ``drill_down_config`` says how a row's key becomes a filter.

        **Scope:** ``read``

        Args:
            program_id: Value sent with the request.
            dimension: Value sent with the request.
            from_: ISO date, inclusive. Defaults to twelve months back.
            to: ISO date, inclusive. Defaults to now.
            partner_id: Value sent with the request.
            group_id: Value sent with the request.
            tag_id: Value sent with the request.
            granularity: Bucket size for the period dimension
            compare: ``previous_period`` (the default) returns the preceding window and the delta in the same response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/reports"),
            query_params=[
                param[str]("program_id", program_id),
                param[DimensionOrStr | None]("dimension", dimension),
                param[str | None]("from", from_),
                param[str | None]("to", to),
                param[str | None]("partner_id", partner_id),
                param[str | None]("group_id", group_id),
                param[str | None]("tag_id", tag_id),
                param[GranularityOrStr | None]("granularity", granularity),
                param[CompareOrStr | None]("compare", compare),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Report],
            error_mapper=get_v1_reports_error_mapper,
            request_options=request_options,
        )


class AsyncReportsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_v1_reports(
        self,
        program_id: str,
        *,
        dimension: DimensionOrStr | None = Dimension.PARTNER,
        from_: str | None = None,
        to: str | None = None,
        partner_id: str | None = None,
        group_id: str | None = None,
        tag_id: str | None = None,
        granularity: GranularityOrStr | None = Granularity.MONTH,
        compare: CompareOrStr | None = Compare.PREVIOUS_PERIOD,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Report, GetV1ReportsErrorBody]:
        """Clicks, leads, customers, sales, refunds, revenue and commissions, cut by ``dimension`` over an inclusive
        range. Rows keyed ``direct`` are money that arrived without a partner; filtering by partner, group or tag
        reports that slice of the partner programme and excludes direct money. The window of the same length immediately
        before ``from`` rides along as ``previous_period`` with a basis-point ``delta``, so a chart never needs two
        round trips; pass ``compare=none`` to skip it. ``drill_down_config`` says how a row's key becomes a filter.

        **Scope:** ``read``

        Args:
            program_id: Value sent with the request.
            dimension: Value sent with the request.
            from_: ISO date, inclusive. Defaults to twelve months back.
            to: ISO date, inclusive. Defaults to now.
            partner_id: Value sent with the request.
            group_id: Value sent with the request.
            tag_id: Value sent with the request.
            granularity: Bucket size for the period dimension
            compare: ``previous_period`` (the default) returns the preceding window and the delta in the same response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/reports"),
            query_params=[
                param[str]("program_id", program_id),
                param[DimensionOrStr | None]("dimension", dimension),
                param[str | None]("from", from_),
                param[str | None]("to", to),
                param[str | None]("partner_id", partner_id),
                param[str | None]("group_id", group_id),
                param[str | None]("tag_id", tag_id),
                param[GranularityOrStr | None]("granularity", granularity),
                param[CompareOrStr | None]("compare", compare),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Report],
            error_mapper=get_v1_reports_error_mapper,
            request_options=request_options,
        )
