from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    RFC3339DateTime,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_v1_finder_activity_error import GetV1FinderActivityErrorBody, get_v1_finder_activity_error_mapper
from ..errors.get_v1_finder_brands_by_id_error import (
    GetV1FinderBrandsByIdErrorBody,
    get_v1_finder_brands_by_id_error_mapper,
)
from ..errors.get_v1_finder_brands_error import GetV1FinderBrandsErrorBody, get_v1_finder_brands_error_mapper
from ..errors.get_v1_finder_campaigns_by_id_error import (
    GetV1FinderCampaignsByIdErrorBody,
    get_v1_finder_campaigns_by_id_error_mapper,
)
from ..errors.get_v1_finder_campaigns_error import GetV1FinderCampaignsErrorBody, get_v1_finder_campaigns_error_mapper
from ..errors.get_v1_finder_credits_error import GetV1FinderCreditsErrorBody, get_v1_finder_credits_error_mapper
from ..errors.get_v1_finder_credits_ledger_error import (
    GetV1FinderCreditsLedgerErrorBody,
    get_v1_finder_credits_ledger_error_mapper,
)
from ..errors.get_v1_finder_deals_by_id_error import (
    GetV1FinderDealsByIdErrorBody,
    get_v1_finder_deals_by_id_error_mapper,
)
from ..errors.get_v1_finder_deals_error import GetV1FinderDealsErrorBody, get_v1_finder_deals_error_mapper
from ..errors.get_v1_finder_exclusions_error import (
    GetV1FinderExclusionsErrorBody,
    get_v1_finder_exclusions_error_mapper,
)
from ..errors.get_v1_finder_lanes_error import GetV1FinderLanesErrorBody, get_v1_finder_lanes_error_mapper
from ..errors.get_v1_finder_lists_error import GetV1FinderListsErrorBody, get_v1_finder_lists_error_mapper
from ..errors.get_v1_finder_notifications_error import (
    GetV1FinderNotificationsErrorBody,
    get_v1_finder_notifications_error_mapper,
)
from ..errors.get_v1_finder_pipeline_error import GetV1FinderPipelineErrorBody, get_v1_finder_pipeline_error_mapper
from ..errors.get_v1_finder_prospects_by_id_activity_error import (
    GetV1FinderProspectsByIdActivityErrorBody,
    get_v1_finder_prospects_by_id_activity_error_mapper,
)
from ..errors.get_v1_finder_prospects_by_id_error import (
    GetV1FinderProspectsByIdErrorBody,
    get_v1_finder_prospects_by_id_error_mapper,
)
from ..errors.get_v1_finder_prospects_by_id_notes_error import (
    GetV1FinderProspectsByIdNotesErrorBody,
    get_v1_finder_prospects_by_id_notes_error_mapper,
)
from ..errors.get_v1_finder_prospects_error import GetV1FinderProspectsErrorBody, get_v1_finder_prospects_error_mapper
from ..errors.get_v1_finder_requests_error import GetV1FinderRequestsErrorBody, get_v1_finder_requests_error_mapper
from ..errors.get_v1_finder_saved_error import GetV1FinderSavedErrorBody, get_v1_finder_saved_error_mapper
from ..errors.get_v1_finder_searches_by_id_error import (
    GetV1FinderSearchesByIdErrorBody,
    get_v1_finder_searches_by_id_error_mapper,
)
from ..errors.get_v1_finder_searches_error import GetV1FinderSearchesErrorBody, get_v1_finder_searches_error_mapper
from ..errors.get_v1_finder_segments_by_id_members_error import (
    GetV1FinderSegmentsByIdMembersErrorBody,
    get_v1_finder_segments_by_id_members_error_mapper,
)
from ..errors.get_v1_finder_segments_error import GetV1FinderSegmentsErrorBody, get_v1_finder_segments_error_mapper
from ..errors.get_v1_finder_settings_error import GetV1FinderSettingsErrorBody, get_v1_finder_settings_error_mapper
from ..errors.get_v1_finder_team_error import GetV1FinderTeamErrorBody, get_v1_finder_team_error_mapper
from ..errors.get_v1_finder_threads_by_id_error import (
    GetV1FinderThreadsByIdErrorBody,
    get_v1_finder_threads_by_id_error_mapper,
)
from ..errors.get_v1_finder_threads_error import GetV1FinderThreadsErrorBody, get_v1_finder_threads_error_mapper
from ..errors.post_v1_finder_ask_error import PostV1FinderAskErrorBody, post_v1_finder_ask_error_mapper
from ..errors.post_v1_finder_brands_by_id_error import (
    PostV1FinderBrandsByIdErrorBody,
    post_v1_finder_brands_by_id_error_mapper,
)
from ..errors.post_v1_finder_campaigns_by_id_pause_error import (
    PostV1FinderCampaignsByIdPauseErrorBody,
    post_v1_finder_campaigns_by_id_pause_error_mapper,
)
from ..errors.post_v1_finder_campaigns_by_id_resume_error import (
    PostV1FinderCampaignsByIdResumeErrorBody,
    post_v1_finder_campaigns_by_id_resume_error_mapper,
)
from ..errors.post_v1_finder_campaigns_by_id_stop_error import (
    PostV1FinderCampaignsByIdStopErrorBody,
    post_v1_finder_campaigns_by_id_stop_error_mapper,
)
from ..errors.post_v1_finder_campaigns_error import (
    PostV1FinderCampaignsErrorBody,
    post_v1_finder_campaigns_error_mapper,
)
from ..errors.post_v1_finder_deals_by_id_error import (
    PostV1FinderDealsByIdErrorBody,
    post_v1_finder_deals_by_id_error_mapper,
)
from ..errors.post_v1_finder_deals_error import PostV1FinderDealsErrorBody, post_v1_finder_deals_error_mapper
from ..errors.post_v1_finder_exclusions_error import (
    PostV1FinderExclusionsErrorBody,
    post_v1_finder_exclusions_error_mapper,
)
from ..errors.post_v1_finder_lists_by_id_members_error import (
    PostV1FinderListsByIdMembersErrorBody,
    post_v1_finder_lists_by_id_members_error_mapper,
)
from ..errors.post_v1_finder_lists_error import PostV1FinderListsErrorBody, post_v1_finder_lists_error_mapper
from ..errors.post_v1_finder_pipeline_by_discovery_id_lane_error import (
    PostV1FinderPipelineByDiscoveryIdLaneErrorBody,
    post_v1_finder_pipeline_by_discovery_id_lane_error_mapper,
)
from ..errors.post_v1_finder_pipeline_by_discovery_id_stage_error import (
    PostV1FinderPipelineByDiscoveryIdStageErrorBody,
    post_v1_finder_pipeline_by_discovery_id_stage_error_mapper,
)
from ..errors.post_v1_finder_prospects_by_id_error import (
    PostV1FinderProspectsByIdErrorBody,
    post_v1_finder_prospects_by_id_error_mapper,
)
from ..errors.post_v1_finder_prospects_by_id_notes_error import (
    PostV1FinderProspectsByIdNotesErrorBody,
    post_v1_finder_prospects_by_id_notes_error_mapper,
)
from ..errors.post_v1_finder_prospects_by_id_reveal_email_error import (
    PostV1FinderProspectsByIdRevealEmailErrorBody,
    post_v1_finder_prospects_by_id_reveal_email_error_mapper,
)
from ..errors.post_v1_finder_prospects_hide_error import (
    PostV1FinderProspectsHideErrorBody,
    post_v1_finder_prospects_hide_error_mapper,
)
from ..errors.post_v1_finder_prospects_restore_error import (
    PostV1FinderProspectsRestoreErrorBody,
    post_v1_finder_prospects_restore_error_mapper,
)
from ..errors.post_v1_finder_prospects_save_error import (
    PostV1FinderProspectsSaveErrorBody,
    post_v1_finder_prospects_save_error_mapper,
)
from ..errors.post_v1_finder_searches_clone_error import (
    PostV1FinderSearchesCloneErrorBody,
    post_v1_finder_searches_clone_error_mapper,
)
from ..errors.post_v1_finder_searches_clone_profile_error import (
    PostV1FinderSearchesCloneProfileErrorBody,
    post_v1_finder_searches_clone_profile_error_mapper,
)
from ..errors.post_v1_finder_searches_error import PostV1FinderSearchesErrorBody, post_v1_finder_searches_error_mapper
from ..models.enums.channel import ChannelOrStr
from ..models.enums.filter import FilterOrStr
from ..models.enums.fit import FitOrStr
from ..models.enums.has_email import HasEmailOrStr
from ..models.enums.kind_search import KindSearchOrStr
from ..models.enums.sort import SortOrStr
from ..models.enums.stage import StageOrStr
from ..models.enums.stage_get_v1_finder_lanes import StageGetV1FinderLanesOrStr
from ..models.enums.view import ViewOrStr
from ..models.enums.view_get_v1_finder_saved import ViewGetV1FinderSavedOrStr
from ..models.enums.view_get_v1_finder_threads import ViewGetV1FinderThreadsOrStr
from ..models.finder_activity_page import FinderActivityPage
from ..models.finder_ask import FinderAsk
from ..models.finder_ask_create import FinderAskCreate, FinderAskCreateDict
from ..models.finder_brand import FinderBrand
from ..models.finder_brand_detail import FinderBrandDetail
from ..models.finder_brand_page import FinderBrandPage
from ..models.finder_brand_update import FinderBrandUpdate, FinderBrandUpdateDict
from ..models.finder_campaign_create import FinderCampaignCreate, FinderCampaignCreateDict
from ..models.finder_campaign_detail import FinderCampaignDetail
from ..models.finder_campaign_page import FinderCampaignPage
from ..models.finder_clone_profile import FinderCloneProfile
from ..models.finder_clone_profile_create import FinderCloneProfileCreate, FinderCloneProfileCreateDict
from ..models.finder_clone_search_create import FinderCloneSearchCreate, FinderCloneSearchCreateDict
from ..models.finder_credit_entry_page import FinderCreditEntryPage
from ..models.finder_credits import FinderCredits
from ..models.finder_deal_create import FinderDealCreate, FinderDealCreateDict
from ..models.finder_deal_detail import FinderDealDetail
from ..models.finder_deal_page import FinderDealPage
from ..models.finder_deal_update import FinderDealUpdate, FinderDealUpdateDict
from ..models.finder_exclusion_create import FinderExclusionCreate, FinderExclusionCreateDict
from ..models.finder_exclusion_page import FinderExclusionPage
from ..models.finder_exclusion_result import FinderExclusionResult
from ..models.finder_hide_result import FinderHideResult
from ..models.finder_lane_page import FinderLanePage
from ..models.finder_lane_placement import FinderLanePlacement, FinderLanePlacementDict
from ..models.finder_lane_result import FinderLaneResult
from ..models.finder_list import FinderList
from ..models.finder_list_create import FinderListCreate, FinderListCreateDict
from ..models.finder_list_members import FinderListMembers, FinderListMembersDict
from ..models.finder_list_members_result import FinderListMembersResult
from ..models.finder_list_page import FinderListPage
from ..models.finder_note import FinderNote
from ..models.finder_note_create import FinderNoteCreate, FinderNoteCreateDict
from ..models.finder_note_page import FinderNotePage
from ..models.finder_notification_page import FinderNotificationPage
from ..models.finder_pipeline import FinderPipeline
from ..models.finder_prospect_detail import FinderProspectDetail
from ..models.finder_prospect_hide import FinderProspectHide, FinderProspectHideDict
from ..models.finder_prospect_page import FinderProspectPage
from ..models.finder_prospect_restore import FinderProspectRestore, FinderProspectRestoreDict
from ..models.finder_prospect_save import FinderProspectSave, FinderProspectSaveDict
from ..models.finder_prospect_update import FinderProspectUpdate, FinderProspectUpdateDict
from ..models.finder_request_page import FinderRequestPage
from ..models.finder_restore_result import FinderRestoreResult
from ..models.finder_reveal_result import FinderRevealResult
from ..models.finder_save_result import FinderSaveResult
from ..models.finder_saved_prospect_page import FinderSavedProspectPage
from ..models.finder_search import FinderSearch
from ..models.finder_search_create import FinderSearchCreate, FinderSearchCreateDict
from ..models.finder_search_page import FinderSearchPage
from ..models.finder_segment_page import FinderSegmentPage
from ..models.finder_settings import FinderSettings
from ..models.finder_stage_change import FinderStageChange, FinderStageChangeDict
from ..models.finder_stage_result import FinderStageResult
from ..models.finder_team_member_page import FinderTeamMemberPage
from ..models.finder_thread_detail import FinderThreadDetail
from ..models.finder_thread_page import FinderThreadPage
from ..server.server import Server


class RecruitAffiliatesAi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RecruitAffiliatesAiWithRawResponse(client, server, auth)

    def get_v1_finder_activity(
        self,
        *,
        brand_id: str | None = None,
        verb: str | None = None,
        actor: str | None = None,
        prospect_id: str | None = None,
        since: RFC3339DateTime | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderActivityPage:
        """What your team and the product did on a brand, newest first: stage moves, notes, owners, replies, invites and
        more. Filter by ``verb``, ``actor``, ``prospect_id`` and ``since``. A test key sees only lines about sample
        prospects.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            verb: Only this kind of line, like ``note.added``. Send several separated by commas.
            actor: One teammate's ``id`` from ``GET /team``, or ``system`` for what the product did on its own
            prospect_id: One prospect's lines
            since: Only lines from this time on, ISO 8601
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Activity

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_finder_activity(
                brand_id=brand_id,
                verb=verb,
                actor=actor,
                prospect_id=prospect_id,
                since=since,
                limit=limit,
                cursor=cursor,
                request_options=request_options,
            ),
        )

    def get_v1_finder_brands(
        self,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderBrandPage:
        """Every brand of the organization, oldest first. The oldest is the default wherever a ``brand_id`` is left out.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Brands

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_finder_brands(limit=limit, cursor=cursor, request_options=request_options)
        )

    def get_v1_finder_brands_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> FinderBrandDetail:
        """The brand's profile and its scans: the latest, the one running now if any, and when the next weekly scan is
        due.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fbr_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The brand

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(self._with_raw_response.get_v1_finder_brands_by_id(id_, request_options=request_options))

    def get_v1_finder_campaigns(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderCampaignPage:
        """The brand's campaigns, newest first.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Campaigns

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_finder_campaigns(
                brand_id=brand_id, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    def get_v1_finder_campaigns_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> FinderCampaignDetail:
        """One campaign with its numbers: members, enrolled, sent, replied, bounced and unsubscribed.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fca_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The campaign

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(self._with_raw_response.get_v1_finder_campaigns_by_id(id_, request_options=request_options))

    def get_v1_finder_credits(self, *, request_options: RequestOptionsOrDict | None = None) -> FinderCredits:
        """Email and search credits: this period's allowance, what's spent (net of refunds), what's left and when it
        resets.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Balances

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(self._with_raw_response.get_v1_finder_credits(request_options=request_options))

    def get_v1_finder_credits_ledger(
        self,
        *,
        kind: KindSearchOrStr | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderCreditEntryPage:
        """Every credit spent, refunded or granted, newest first. A refund names the spend it gives back in
        ``refund_of``.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            kind: Value sent with the request.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ledger entries

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_finder_credits_ledger(
                kind=kind, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    def get_v1_finder_deals(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderDealPage:
        """Saved prospects with a deal, best fit first: the Deals view.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deals

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_finder_deals(
                brand_id=brand_id, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    def get_v1_finder_deals_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> FinderDealDetail:
        """One deal with every version of its terms, oldest first.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fdl_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deal

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(self._with_raw_response.get_v1_finder_deals_by_id(id_, request_options=request_options))

    def get_v1_finder_exclusions(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderExclusionPage:
        """Affiliates the brand already works with, so Discover never offers them. Email addresses marked do not contact
        are left out of this list.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Exclusions

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_finder_exclusions(
                brand_id=brand_id, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    def get_v1_finder_lanes(
        self,
        *,
        brand_id: str | None = None,
        stage: StageGetV1FinderLanesOrStr | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderLanePage:
        """The brand's lanes, by stage and then position. A **lane** is a column your team adds inside a stage, like
        "Sent the sample" inside Interested. A card's ``stage`` is always one of the nine stages, and ``lane_id`` says
        where it sits inside it.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            stage: Only this stage's lanes
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Lanes

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_finder_lanes(
                brand_id=brand_id, stage=stage, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    def get_v1_finder_lists(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderListPage:
        """The brand's lists, oldest first, each with how many saved prospects are on it.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Lists

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_finder_lists(
                brand_id=brand_id, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    def get_v1_finder_notifications(
        self,
        *,
        user_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderNotificationPage:
        """A teammate's notification timeline, newest first, up to 100. A key belongs to the organization, not a person,
        so this reads the account owner's unless ``user_id`` names another teammate.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            user_id: Whose notifications. Defaults to the account owner.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Notifications

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_finder_notifications(
                user_id=user_id, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    def get_v1_finder_pipeline(
        self,
        *,
        brand_id: str | None = None,
        channel: ChannelOrStr | None = None,
        country: str | None = None,
        assignee: str | None = None,
        list_id: str | None = None,
        tag: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderPipeline:
        """The brand's saved prospects by stage, up to 100 cards a stage, with the board's five numbers.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            channel: Value sent with the request.
            country: Value sent with the request.
            assignee: A user id, or ``unassigned``
            list_id: Prefixed id (``fls_…``)
            tag: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The board

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_finder_pipeline(
                brand_id=brand_id,
                channel=channel,
                country=country,
                assignee=assignee,
                list_id=list_id,
                tag=tag,
                request_options=request_options,
            ),
        )

    def get_v1_finder_prospects(
        self,
        *,
        brand_id: str | None = None,
        view: ViewOrStr | None = None,
        channel: ChannelOrStr | None = None,
        fit: FitOrStr | None = None,
        search: str | None = None,
        country: str | None = None,
        language: str | None = None,
        competitor: str | None = None,
        stage: StageOrStr | None = None,
        has_email: HasEmailOrStr | None = None,
        assignee: str | None = None,
        list_id: str | None = None,
        sort: SortOrStr | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderProspectPage:
        """The brand's prospects in one view (``discover`` by default), with the app's filters and sorts.
        ``total_count`` counts the rows matching the filters. With the one list on, ``discover`` holds every row the
        scans kept, best fit first, and ``possible`` is always empty.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            view: Default ``discover``: matches scoring 60 and over, not saved-away, not hidden
            channel: Value sent with the request.
            fit: Value sent with the request.
            search: Matches a name, domain or handle
            country: Value sent with the request.
            language: Value sent with the request.
            competitor: Only prospects whose content names this competitor
            stage: Value sent with the request.
            has_email: Value sent with the request.
            assignee: A user id, or ``unassigned``
            list_id: Prefixed id (``fls_…``)
            sort: Default ``fit``: best score first
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Prospects

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_finder_prospects(
                brand_id=brand_id,
                view=view,
                channel=channel,
                fit=fit,
                search=search,
                country=country,
                language=language,
                competitor=competitor,
                stage=stage,
                has_email=has_email,
                assignee=assignee,
                list_id=list_id,
                sort=sort,
                limit=limit,
                cursor=cursor,
                request_options=request_options,
            ),
        )

    def get_v1_finder_prospects_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> FinderProspectDetail:
        """One prospect with the lists it is on.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fdi_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The prospect

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(self._with_raw_response.get_v1_finder_prospects_by_id(id_, request_options=request_options))

    def get_v1_finder_prospects_by_id_activity(
        self,
        id_: str,
        *,
        verb: str | None = None,
        since: RFC3339DateTime | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderActivityPage:
        """One prospect's timeline, newest first. Filter by ``verb`` and ``since``.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fdi_…``)
            verb: Only this kind of line, like ``note.added``. Send several separated by commas.
            since: Only lines from this time on, ISO 8601
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Activity

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_finder_prospects_by_id_activity(
                id_, verb=verb, since=since, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    def get_v1_finder_prospects_by_id_notes(
        self,
        id_: str,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderNotePage:
        """The team's notes on one prospect, newest first. A mention of a teammate reads as @Name.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fdi_…``)
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Notes

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_finder_prospects_by_id_notes(
                id_, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    def get_v1_finder_requests(
        self,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderRequestPage:
        """The last 100 requests this key made to the Recruit Affiliates API, newest first: request id, method, path,
        status, error code, duration and time. No bodies or query strings are kept.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Requests

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_finder_requests(limit=limit, cursor=cursor, request_options=request_options)
        )

    def get_v1_finder_saved(
        self,
        *,
        brand_id: str | None = None,
        view: ViewGetV1FinderSavedOrStr | None = None,
        channel: ChannelOrStr | None = None,
        fit: FitOrStr | None = None,
        search: str | None = None,
        country: str | None = None,
        language: str | None = None,
        competitor: str | None = None,
        stage: StageOrStr | None = None,
        has_email: HasEmailOrStr | None = None,
        assignee: str | None = None,
        list_id: str | None = None,
        sort: SortOrStr | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderSavedProspectPage:
        """Saved's three views: ``saved`` (default), ``deals`` (saved with a deal) and ``hidden`` (ruled out,
        restorable).

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            view: Default ``saved``
            channel: Value sent with the request.
            fit: Value sent with the request.
            search: Matches a name, domain or handle
            country: Value sent with the request.
            language: Value sent with the request.
            competitor: Only prospects whose content names this competitor
            stage: Value sent with the request.
            has_email: Value sent with the request.
            assignee: A user id, or ``unassigned``
            list_id: Prefixed id (``fls_…``)
            sort: Default ``fit``: best score first
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Saved prospects

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_finder_saved(
                brand_id=brand_id,
                view=view,
                channel=channel,
                fit=fit,
                search=search,
                country=country,
                language=language,
                competitor=competitor,
                stage=stage,
                has_email=has_email,
                assignee=assignee,
                list_id=list_id,
                sort=sort,
                limit=limit,
                cursor=cursor,
                request_options=request_options,
            ),
        )

    def get_v1_finder_searches(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderSearchPage:
        """The brand's searches, newest first, up to 100, with how far each has got.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Searches

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_finder_searches(
                brand_id=brand_id, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    def get_v1_finder_searches_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> FinderSearch:
        """One search and its state: ``queued``, ``running``, ``done``, ``failed`` (credit refunded) or
        ``stopped_at_ceiling``.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fsc_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The search

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(self._with_raw_response.get_v1_finder_searches_by_id(id_, request_options=request_options))

    def get_v1_finder_segments(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderSegmentPage:
        """The brand's smart segments. A **segment** is a saved filter over your saved prospects, so who is in it
        changes as they do. ``count`` and ``with_email`` are worked out when you ask.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Segments

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_finder_segments(
                brand_id=brand_id, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    def get_v1_finder_segments_by_id_members(
        self,
        id_: str,
        *,
        sort: SortOrStr | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderProspectPage:
        """The saved prospects in a segment right now, in the same shape as ``GET /prospects``. A segment that reads
        ``owner: me`` means whoever made the key.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fseg_…``)
            sort: Default ``fit``: best score first
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Prospects

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_finder_segments_by_id_members(
                id_, sort=sort, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    def get_v1_finder_settings(self, *, request_options: RequestOptionsOrDict | None = None) -> FinderSettings:
        """The plan, the team's seats and the connected inboxes.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Settings

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(self._with_raw_response.get_v1_finder_settings(request_options=request_options))

    def get_v1_finder_team(
        self,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderTeamMemberPage:
        """Everyone who has joined your team, owners first. Use ``user_id`` for a prospect's owner and a note's author;
        webhook events name people by ``id``. Email addresses are shown only when an owner or an admin made the key.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Team members

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_finder_team(limit=limit, cursor=cursor, request_options=request_options)
        )

    def get_v1_finder_threads(
        self,
        *,
        view: ViewGetV1FinderThreadsOrStr | None = None,
        filter_: FilterOrStr | None = None,
        inbox_id: str | None = None,
        owner_user_id: str | None = None,
        stage: StageOrStr | None = None,
        campaign_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderThreadPage:
        """Your Mailroom's threads: the ones that need a reply first, then newest first. A **thread** is one email
        conversation with one person. Message bodies never come back over the API. A test key gets an empty list.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            view: ``replies`` (the default): every thread they've written on. ``needs_reply``: their message is the
                latest and it's interested or a question. ``snoozed``, or ``all`` for everything sent.
            filter_: One kind of reply
            inbox_id: One mailbox, from ``GET /settings``
            owner_user_id: A teammate's ``user_id`` from ``GET /team``, or ``unassigned``
            stage: Value sent with the request.
            campaign_id: Prefixed id (``fca_…``)
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Threads

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.get_v1_finder_threads(
                view=view,
                filter_=filter_,
                inbox_id=inbox_id,
                owner_user_id=owner_user_id,
                stage=stage,
                campaign_id=campaign_id,
                limit=limit,
                cursor=cursor,
                request_options=request_options,
            ),
        )

    def get_v1_finder_threads_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> FinderThreadDetail:
        """One thread and its messages, oldest first: who wrote, what kind of reply it was and when. No message bodies:
        read those in the Mailroom.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fth_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The thread

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(self._with_raw_response.get_v1_finder_threads_by_id(id_, request_options=request_options))

    def post_v1_finder_ask(
        self, body: FinderAskCreate | FinderAskCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> FinderAsk:
        """Turn a sentence such as "UK bloggers who write about baby sleep and already work with my rivals" into the
        filters Discover has, and read the first matches. One model call on the cheap writer model, then a read. Free:
        it spends no credit and starts no search. It is a POST because the question is a body, not because it changes
        anything, so a read key may call it.

        ``understood`` is what the question set, and only that. ``not_understood`` is any part no filter can hold.
        ``matched`` counts every prospect that fits, ``prospects`` is the first ``limit`` of them, best fit first.

        When under 10 match and the question had a topic, ``search_for_the_gap`` names it: pass it to ``POST /searches``
        to look for more, which costs a search credit. Asking never does.

        Answers 404 ``feature_off`` while ask isn't switched on for the deployment, and 501 ``ask_unavailable`` when
        this deployment has no model key. A test key reads the sample prospects only.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The filters the question set and the first matches

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(self._with_raw_response.post_v1_finder_ask(body, request_options=request_options))

    def post_v1_finder_brands_by_id(
        self,
        id_: str,
        body: FinderBrandUpdate | FinderBrandUpdateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderBrand:
        """Each field sent replaces what is there; fields left out are unchanged. Summary, competitors and keywords
        reach the next weekly scan. Targeting re-scores the brand's prospects before this answers.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fbr_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated brand

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(self._with_raw_response.post_v1_finder_brands_by_id(id_, body, request_options=request_options))

    def post_v1_finder_campaigns(
        self,
        body: FinderCampaignCreate | FinderCampaignCreateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderCampaignDetail:
        """A draft, with who's in checked straight away. Nothing sends: someone reviews and approves the emails, then
        starts it, in the app.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The draft

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(self._with_raw_response.post_v1_finder_campaigns(body, request_options=request_options))

    def post_v1_finder_campaigns_by_id_pause(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> FinderCampaignDetail:
        """Only a running campaign pauses. Nothing more sends until it resumes; everything sent is kept. Pausing a
        paused campaign changes nothing.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fca_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The campaign

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_finder_campaigns_by_id_pause(id_, request_options=request_options)
        )

    def post_v1_finder_campaigns_by_id_resume(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> FinderCampaignDetail:
        """Only a paused campaign resumes, and only when every check it passed at launch still passes (a 422
        ``preflight_failed`` names the first that doesn't). The next emails go in the next sending window. Resuming a
        running campaign changes nothing.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fca_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The campaign

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_finder_campaigns_by_id_resume(id_, request_options=request_options)
        )

    def post_v1_finder_campaigns_by_id_stop(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> FinderCampaignDetail:
        """For good: nothing else sends from it. People never reached are cancelled; everything sent is kept. Stopping a
        stopped campaign changes nothing.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fca_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The campaign

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(self._with_raw_response.post_v1_finder_campaigns_by_id_stop(id_, request_options=request_options))

    def post_v1_finder_deals(
        self, body: FinderDealCreate | FinderDealCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> FinderDealDetail:
        """A deal for a saved prospect, from the brand's default offer. Send ``terms`` to offer different ones straight
        away, as the next version. A prospect that already has a deal gets that deal back, with 200 instead of 201.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deal the prospect already had

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(self._with_raw_response.post_v1_finder_deals(body, request_options=request_options))

    def post_v1_finder_deals_by_id(
        self,
        id_: str,
        body: FinderDealUpdate | FinderDealUpdateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderDealDetail:
        """New ``terms`` are written as the next version; once the terms are agreed they can't change (409
        ``deal_frozen``). The verdict, their ask and your notes can always change. Marking terms agreed is done in the
        app.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fdl_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated deal

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(self._with_raw_response.post_v1_finder_deals_by_id(id_, body, request_options=request_options))

    def post_v1_finder_exclusions(
        self,
        body: FinderExclusionCreate | FinderExclusionCreateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderExclusionResult:
        """Adds what is new; an entry already on the list is skipped, so sending the same file twice is safe.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            How many were added

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(self._with_raw_response.post_v1_finder_exclusions(body, request_options=request_options))

    def post_v1_finder_lists(
        self, body: FinderListCreate | FinderListCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> FinderList:
        """A list with the same name (any case) already on the brand is returned as it is, with 200 instead of 201.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The list that already had that name

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(self._with_raw_response.post_v1_finder_lists(body, request_options=request_options))

    def post_v1_finder_lists_by_id_members(
        self,
        id_: str,
        body: FinderListMembers | FinderListMembersDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderListMembersResult:
        """Puts saved prospects on the list (``on: true``, the default) or takes them off. Prospects that aren't saved,
        or belong to another brand, are skipped and not counted in ``changed``.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fls_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            How many changed

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_finder_lists_by_id_members(id_, body, request_options=request_options)
        )

    def post_v1_finder_pipeline_by_discovery_id_lane(
        self,
        discovery_id: str,
        body: FinderLanePlacement | FinderLanePlacementDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderLaneResult:
        """Moves a saved prospect into a lane of the stage it's in, or back to the stage's main column with ``lane_id:
        null``. To change stage too, send ``lane_id`` to the stage move instead.

        **Scope:** ``finder:write``

        Args:
            discovery_id: Prefixed id (``fdi_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Where the card sits now

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_finder_pipeline_by_discovery_id_lane(
                discovery_id, body, request_options=request_options
            ),
        )

    def post_v1_finder_pipeline_by_discovery_id_stage(
        self,
        discovery_id: str,
        body: FinderStageChange | FinderStageChangeDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderStageResult:
        """Moves a saved prospect to another stage, and into one of its lanes if you send ``lane_id``. ``declined`` and
        ``on_hold`` need a ``reason``. ``activated`` is never set by hand: agree the terms and add them to AffiliateRail
        in the app.

        **Scope:** ``finder:write``

        Args:
            discovery_id: Prefixed id (``fdi_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Where it moved from and to

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_finder_pipeline_by_discovery_id_stage(
                discovery_id, body, request_options=request_options
            ),
        )

    def post_v1_finder_prospects_by_id(
        self,
        id_: str,
        body: FinderProspectUpdate | FinderProspectUpdateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderProspectDetail:
        """The notes a team keeps on a prospect: who owns it, its tags, a new note, a follow-up date and the
        do-not-contact mark. Each field sent is written; fields left out are unchanged. ``note`` adds a note to the
        thread rather than replacing one. Stage changes go through the pipeline.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fdi_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated prospect

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_finder_prospects_by_id(id_, body, request_options=request_options)
        )

    def post_v1_finder_prospects_by_id_notes(
        self,
        id_: str,
        body: FinderNoteCreate | FinderNoteCreateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderNote:
        """Adds a note to the prospect's thread. The author is ``author_user_id`` when you send one, otherwise whoever
        made the key, or the account owner if they've left. Mentions aren't sent from the API: an @Name stays as text.

        Your team sees it in the app, and a ``note.added`` webhook goes out. With a test key, on a sample prospect, the
        note is written and the webhook goes to your test endpoints only.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fdi_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new note

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_finder_prospects_by_id_notes(id_, body, request_options=request_options)
        )

    def post_v1_finder_prospects_by_id_reveal_email(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> FinderRevealResult:
        """Looks up the email address of one saved prospect. Spends one email credit, only when a usable address comes
        back: if nothing is found the credit is refunded in the same call, and ``refunded`` says so. A prospect already
        revealed costs nothing.

        Send an ``Idempotency-Key``: a retry with the same key answers the first result and never spends twice.

        A test key answers a sample address and spends nothing.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fdi_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            What the look found

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_finder_prospects_by_id_reveal_email(id_, request_options=request_options)
        )

    def post_v1_finder_prospects_hide(
        self, body: FinderProspectHide | FinderProspectHideDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> FinderHideResult:
        """Not a fit. Soft, never a delete: the rows move to the ``hidden`` view and ``restore`` brings them back.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            What was hidden

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(self._with_raw_response.post_v1_finder_prospects_hide(body, request_options=request_options))

    def post_v1_finder_prospects_restore(
        self,
        body: FinderProspectRestore | FinderProspectRestoreDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderRestoreResult:
        """**Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            What was restored

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(self._with_raw_response.post_v1_finder_prospects_restore(body, request_options=request_options))

    def post_v1_finder_prospects_save(
        self, body: FinderProspectSave | FinderProspectSaveDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> FinderSaveResult:
        """Free: saving never spends a credit. Each newly saved prospect gets a deal from the brand's default offer;
        with no offer yet, ``needs_offer`` is true.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            What was saved

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(self._with_raw_response.post_v1_finder_prospects_save(body, request_options=request_options))

    def post_v1_finder_searches(
        self, body: FinderSearchCreate | FinderSearchCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> FinderSearch:
        """Spends one search credit and starts the search in the background. Poll ``GET /searches/{id}``, then read what
        it found with ``GET /prospects``. If the search can't start, the credit comes back straight away and the search
        answers ``failed`` with ``credit_refunded: true``.

        Send an ``Idempotency-Key``: a retry with the same key answers the first search and never spends twice.

        A test key answers a ``queued`` search that is stored nowhere and never runs. It spends nothing.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The search

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(self._with_raw_response.post_v1_finder_searches(body, request_options=request_options))

    def post_v1_finder_searches_clone(
        self,
        body: FinderCloneSearchCreate | FinderCloneSearchCreateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderSearch:
        """Clone your best affiliates, step two. Spends one search credit and looks for creators like the ones you send,
        on the profile you send. Leave ``profile`` out and the creators are read again first, free, as ``POST
        /searches/clone-profile`` would.

        Poll ``GET /searches/{id}`` like any search. If it can't start, the credit comes back straight away and the
        search answers ``failed`` with ``credit_refunded: true``. A profile with no topic, brand or hashtag is refused
        with ``profile_empty`` before anything is spent.

        Send an ``Idempotency-Key``: a retry with the same key answers the first search and never spends twice.

        A test key answers a ``queued`` search that is stored nowhere and never runs. It spends nothing.

        Answers 404 ``feature_off`` while clone search isn't switched on for the deployment.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The search

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(self._with_raw_response.post_v1_finder_searches_clone(body, request_options=request_options))

    def post_v1_finder_searches_clone_profile(
        self,
        body: FinderCloneProfileCreate | FinderCloneProfileCreateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FinderCloneProfile:
        """Clone your best affiliates, step one. Send one to ten creators you already rate, as links or as your own
        prospects, and get back what they have in common: topics, audience, formats, brands they promote, size and
        hashtags. Free: no credit is spent.

        Check the profile, edit it if you like, and send it to ``POST /searches/clone``. If ``searchable`` is false the
        profile has nothing to search on, so add a topic, a brand or a hashtag first.

        A test key reads nobody. It parses the links like a live key and answers a profile with only the platforms
        filled in.

        Answers 404 ``feature_off`` while clone search isn't switched on for the deployment.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The creators read and their profile

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            self._with_raw_response.post_v1_finder_searches_clone_profile(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> RecruitAffiliatesAiWithRawResponse:
        return self._with_raw_response


class AsyncRecruitAffiliatesAi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRecruitAffiliatesAiWithRawResponse(client, server, auth)

    async def get_v1_finder_activity(
        self,
        *,
        brand_id: str | None = None,
        verb: str | None = None,
        actor: str | None = None,
        prospect_id: str | None = None,
        since: RFC3339DateTime | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderActivityPage:
        """What your team and the product did on a brand, newest first: stage moves, notes, owners, replies, invites and
        more. Filter by ``verb``, ``actor``, ``prospect_id`` and ``since``. A test key sees only lines about sample
        prospects.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            verb: Only this kind of line, like ``note.added``. Send several separated by commas.
            actor: One teammate's ``id`` from ``GET /team``, or ``system`` for what the product did on its own
            prospect_id: One prospect's lines
            since: Only lines from this time on, ISO 8601
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Activity

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_finder_activity(
                brand_id=brand_id,
                verb=verb,
                actor=actor,
                prospect_id=prospect_id,
                since=since,
                limit=limit,
                cursor=cursor,
                request_options=request_options,
            ),
        )

    async def get_v1_finder_brands(
        self,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderBrandPage:
        """Every brand of the organization, oldest first. The oldest is the default wherever a ``brand_id`` is left out.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Brands

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_finder_brands(
                limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    async def get_v1_finder_brands_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FinderBrandDetail:
        """The brand's profile and its scans: the latest, the one running now if any, and when the next weekly scan is
        due.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fbr_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The brand

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(await self._with_raw_response.get_v1_finder_brands_by_id(id_, request_options=request_options))

    async def get_v1_finder_campaigns(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderCampaignPage:
        """The brand's campaigns, newest first.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Campaigns

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_finder_campaigns(
                brand_id=brand_id, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    async def get_v1_finder_campaigns_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FinderCampaignDetail:
        """One campaign with its numbers: members, enrolled, sent, replied, bounced and unsubscribed.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fca_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The campaign

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(await self._with_raw_response.get_v1_finder_campaigns_by_id(id_, request_options=request_options))

    async def get_v1_finder_credits(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> FinderCredits:
        """Email and search credits: this period's allowance, what's spent (net of refunds), what's left and when it
        resets.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Balances

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(await self._with_raw_response.get_v1_finder_credits(request_options=request_options))

    async def get_v1_finder_credits_ledger(
        self,
        *,
        kind: KindSearchOrStr | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderCreditEntryPage:
        """Every credit spent, refunded or granted, newest first. A refund names the spend it gives back in
        ``refund_of``.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            kind: Value sent with the request.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ledger entries

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_finder_credits_ledger(
                kind=kind, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    async def get_v1_finder_deals(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderDealPage:
        """Saved prospects with a deal, best fit first: the Deals view.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deals

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_finder_deals(
                brand_id=brand_id, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    async def get_v1_finder_deals_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FinderDealDetail:
        """One deal with every version of its terms, oldest first.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fdl_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deal

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(await self._with_raw_response.get_v1_finder_deals_by_id(id_, request_options=request_options))

    async def get_v1_finder_exclusions(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderExclusionPage:
        """Affiliates the brand already works with, so Discover never offers them. Email addresses marked do not contact
        are left out of this list.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Exclusions

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_finder_exclusions(
                brand_id=brand_id, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    async def get_v1_finder_lanes(
        self,
        *,
        brand_id: str | None = None,
        stage: StageGetV1FinderLanesOrStr | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderLanePage:
        """The brand's lanes, by stage and then position. A **lane** is a column your team adds inside a stage, like
        "Sent the sample" inside Interested. A card's ``stage`` is always one of the nine stages, and ``lane_id`` says
        where it sits inside it.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            stage: Only this stage's lanes
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Lanes

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_finder_lanes(
                brand_id=brand_id, stage=stage, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    async def get_v1_finder_lists(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderListPage:
        """The brand's lists, oldest first, each with how many saved prospects are on it.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Lists

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_finder_lists(
                brand_id=brand_id, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    async def get_v1_finder_notifications(
        self,
        *,
        user_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderNotificationPage:
        """A teammate's notification timeline, newest first, up to 100. A key belongs to the organization, not a person,
        so this reads the account owner's unless ``user_id`` names another teammate.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            user_id: Whose notifications. Defaults to the account owner.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Notifications

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_finder_notifications(
                user_id=user_id, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    async def get_v1_finder_pipeline(
        self,
        *,
        brand_id: str | None = None,
        channel: ChannelOrStr | None = None,
        country: str | None = None,
        assignee: str | None = None,
        list_id: str | None = None,
        tag: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderPipeline:
        """The brand's saved prospects by stage, up to 100 cards a stage, with the board's five numbers.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            channel: Value sent with the request.
            country: Value sent with the request.
            assignee: A user id, or ``unassigned``
            list_id: Prefixed id (``fls_…``)
            tag: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The board

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_finder_pipeline(
                brand_id=brand_id,
                channel=channel,
                country=country,
                assignee=assignee,
                list_id=list_id,
                tag=tag,
                request_options=request_options,
            ),
        )

    async def get_v1_finder_prospects(
        self,
        *,
        brand_id: str | None = None,
        view: ViewOrStr | None = None,
        channel: ChannelOrStr | None = None,
        fit: FitOrStr | None = None,
        search: str | None = None,
        country: str | None = None,
        language: str | None = None,
        competitor: str | None = None,
        stage: StageOrStr | None = None,
        has_email: HasEmailOrStr | None = None,
        assignee: str | None = None,
        list_id: str | None = None,
        sort: SortOrStr | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderProspectPage:
        """The brand's prospects in one view (``discover`` by default), with the app's filters and sorts.
        ``total_count`` counts the rows matching the filters. With the one list on, ``discover`` holds every row the
        scans kept, best fit first, and ``possible`` is always empty.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            view: Default ``discover``: matches scoring 60 and over, not saved-away, not hidden
            channel: Value sent with the request.
            fit: Value sent with the request.
            search: Matches a name, domain or handle
            country: Value sent with the request.
            language: Value sent with the request.
            competitor: Only prospects whose content names this competitor
            stage: Value sent with the request.
            has_email: Value sent with the request.
            assignee: A user id, or ``unassigned``
            list_id: Prefixed id (``fls_…``)
            sort: Default ``fit``: best score first
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Prospects

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_finder_prospects(
                brand_id=brand_id,
                view=view,
                channel=channel,
                fit=fit,
                search=search,
                country=country,
                language=language,
                competitor=competitor,
                stage=stage,
                has_email=has_email,
                assignee=assignee,
                list_id=list_id,
                sort=sort,
                limit=limit,
                cursor=cursor,
                request_options=request_options,
            ),
        )

    async def get_v1_finder_prospects_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FinderProspectDetail:
        """One prospect with the lists it is on.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fdi_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The prospect

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(await self._with_raw_response.get_v1_finder_prospects_by_id(id_, request_options=request_options))

    async def get_v1_finder_prospects_by_id_activity(
        self,
        id_: str,
        *,
        verb: str | None = None,
        since: RFC3339DateTime | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderActivityPage:
        """One prospect's timeline, newest first. Filter by ``verb`` and ``since``.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fdi_…``)
            verb: Only this kind of line, like ``note.added``. Send several separated by commas.
            since: Only lines from this time on, ISO 8601
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Activity

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_finder_prospects_by_id_activity(
                id_, verb=verb, since=since, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    async def get_v1_finder_prospects_by_id_notes(
        self,
        id_: str,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderNotePage:
        """The team's notes on one prospect, newest first. A mention of a teammate reads as @Name.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fdi_…``)
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Notes

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_finder_prospects_by_id_notes(
                id_, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    async def get_v1_finder_requests(
        self,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderRequestPage:
        """The last 100 requests this key made to the Recruit Affiliates API, newest first: request id, method, path,
        status, error code, duration and time. No bodies or query strings are kept.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Requests

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_finder_requests(
                limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    async def get_v1_finder_saved(
        self,
        *,
        brand_id: str | None = None,
        view: ViewGetV1FinderSavedOrStr | None = None,
        channel: ChannelOrStr | None = None,
        fit: FitOrStr | None = None,
        search: str | None = None,
        country: str | None = None,
        language: str | None = None,
        competitor: str | None = None,
        stage: StageOrStr | None = None,
        has_email: HasEmailOrStr | None = None,
        assignee: str | None = None,
        list_id: str | None = None,
        sort: SortOrStr | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderSavedProspectPage:
        """Saved's three views: ``saved`` (default), ``deals`` (saved with a deal) and ``hidden`` (ruled out,
        restorable).

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            view: Default ``saved``
            channel: Value sent with the request.
            fit: Value sent with the request.
            search: Matches a name, domain or handle
            country: Value sent with the request.
            language: Value sent with the request.
            competitor: Only prospects whose content names this competitor
            stage: Value sent with the request.
            has_email: Value sent with the request.
            assignee: A user id, or ``unassigned``
            list_id: Prefixed id (``fls_…``)
            sort: Default ``fit``: best score first
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Saved prospects

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_finder_saved(
                brand_id=brand_id,
                view=view,
                channel=channel,
                fit=fit,
                search=search,
                country=country,
                language=language,
                competitor=competitor,
                stage=stage,
                has_email=has_email,
                assignee=assignee,
                list_id=list_id,
                sort=sort,
                limit=limit,
                cursor=cursor,
                request_options=request_options,
            ),
        )

    async def get_v1_finder_searches(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderSearchPage:
        """The brand's searches, newest first, up to 100, with how far each has got.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Searches

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_finder_searches(
                brand_id=brand_id, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    async def get_v1_finder_searches_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FinderSearch:
        """One search and its state: ``queued``, ``running``, ``done``, ``failed`` (credit refunded) or
        ``stopped_at_ceiling``.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fsc_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The search

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(await self._with_raw_response.get_v1_finder_searches_by_id(id_, request_options=request_options))

    async def get_v1_finder_segments(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderSegmentPage:
        """The brand's smart segments. A **segment** is a saved filter over your saved prospects, so who is in it
        changes as they do. ``count`` and ``with_email`` are worked out when you ask.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Segments

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_finder_segments(
                brand_id=brand_id, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    async def get_v1_finder_segments_by_id_members(
        self,
        id_: str,
        *,
        sort: SortOrStr | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderProspectPage:
        """The saved prospects in a segment right now, in the same shape as ``GET /prospects``. A segment that reads
        ``owner: me`` means whoever made the key.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fseg_…``)
            sort: Default ``fit``: best score first
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Prospects

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_finder_segments_by_id_members(
                id_, sort=sort, limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    async def get_v1_finder_settings(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FinderSettings:
        """The plan, the team's seats and the connected inboxes.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Settings

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(await self._with_raw_response.get_v1_finder_settings(request_options=request_options))

    async def get_v1_finder_team(
        self,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderTeamMemberPage:
        """Everyone who has joined your team, owners first. Use ``user_id`` for a prospect's owner and a note's author;
        webhook events name people by ``id``. Email addresses are shown only when an owner or an admin made the key.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Team members

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_finder_team(
                limit=limit, cursor=cursor, request_options=request_options
            ),
        )

    async def get_v1_finder_threads(
        self,
        *,
        view: ViewGetV1FinderThreadsOrStr | None = None,
        filter_: FilterOrStr | None = None,
        inbox_id: str | None = None,
        owner_user_id: str | None = None,
        stage: StageOrStr | None = None,
        campaign_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderThreadPage:
        """Your Mailroom's threads: the ones that need a reply first, then newest first. A **thread** is one email
        conversation with one person. Message bodies never come back over the API. A test key gets an empty list.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            view: ``replies`` (the default): every thread they've written on. ``needs_reply``: their message is the
                latest and it's interested or a question. ``snoozed``, or ``all`` for everything sent.
            filter_: One kind of reply
            inbox_id: One mailbox, from ``GET /settings``
            owner_user_id: A teammate's ``user_id`` from ``GET /team``, or ``unassigned``
            stage: Value sent with the request.
            campaign_id: Prefixed id (``fca_…``)
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Threads

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v1_finder_threads(
                view=view,
                filter_=filter_,
                inbox_id=inbox_id,
                owner_user_id=owner_user_id,
                stage=stage,
                campaign_id=campaign_id,
                limit=limit,
                cursor=cursor,
                request_options=request_options,
            ),
        )

    async def get_v1_finder_threads_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FinderThreadDetail:
        """One thread and its messages, oldest first: who wrote, what kind of reply it was and when. No message bodies:
        read those in the Mailroom.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fth_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The thread

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(await self._with_raw_response.get_v1_finder_threads_by_id(id_, request_options=request_options))

    async def post_v1_finder_ask(
        self, body: FinderAskCreate | FinderAskCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FinderAsk:
        """Turn a sentence such as "UK bloggers who write about baby sleep and already work with my rivals" into the
        filters Discover has, and read the first matches. One model call on the cheap writer model, then a read. Free:
        it spends no credit and starts no search. It is a POST because the question is a body, not because it changes
        anything, so a read key may call it.

        ``understood`` is what the question set, and only that. ``not_understood`` is any part no filter can hold.
        ``matched`` counts every prospect that fits, ``prospects`` is the first ``limit`` of them, best fit first.

        When under 10 match and the question had a topic, ``search_for_the_gap`` names it: pass it to ``POST /searches``
        to look for more, which costs a search credit. Asking never does.

        Answers 404 ``feature_off`` while ask isn't switched on for the deployment, and 501 ``ask_unavailable`` when
        this deployment has no model key. A test key reads the sample prospects only.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The filters the question set and the first matches

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(await self._with_raw_response.post_v1_finder_ask(body, request_options=request_options))

    async def post_v1_finder_brands_by_id(
        self,
        id_: str,
        body: FinderBrandUpdate | FinderBrandUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderBrand:
        """Each field sent replaces what is there; fields left out are unchanged. Summary, competitors and keywords
        reach the next weekly scan. Targeting re-scores the brand's prospects before this answers.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fbr_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated brand

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_finder_brands_by_id(id_, body, request_options=request_options)
        )

    async def post_v1_finder_campaigns(
        self,
        body: FinderCampaignCreate | FinderCampaignCreateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderCampaignDetail:
        """A draft, with who's in checked straight away. Nothing sends: someone reviews and approves the emails, then
        starts it, in the app.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The draft

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(await self._with_raw_response.post_v1_finder_campaigns(body, request_options=request_options))

    async def post_v1_finder_campaigns_by_id_pause(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FinderCampaignDetail:
        """Only a running campaign pauses. Nothing more sends until it resumes; everything sent is kept. Pausing a
        paused campaign changes nothing.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fca_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The campaign

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_finder_campaigns_by_id_pause(id_, request_options=request_options)
        )

    async def post_v1_finder_campaigns_by_id_resume(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FinderCampaignDetail:
        """Only a paused campaign resumes, and only when every check it passed at launch still passes (a 422
        ``preflight_failed`` names the first that doesn't). The next emails go in the next sending window. Resuming a
        running campaign changes nothing.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fca_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The campaign

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_finder_campaigns_by_id_resume(id_, request_options=request_options)
        )

    async def post_v1_finder_campaigns_by_id_stop(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FinderCampaignDetail:
        """For good: nothing else sends from it. People never reached are cancelled; everything sent is kept. Stopping a
        stopped campaign changes nothing.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fca_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The campaign

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_finder_campaigns_by_id_stop(id_, request_options=request_options)
        )

    async def post_v1_finder_deals(
        self, body: FinderDealCreate | FinderDealCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FinderDealDetail:
        """A deal for a saved prospect, from the brand's default offer. Send ``terms`` to offer different ones straight
        away, as the next version. A prospect that already has a deal gets that deal back, with 200 instead of 201.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The deal the prospect already had

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(await self._with_raw_response.post_v1_finder_deals(body, request_options=request_options))

    async def post_v1_finder_deals_by_id(
        self,
        id_: str,
        body: FinderDealUpdate | FinderDealUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderDealDetail:
        """New ``terms`` are written as the next version; once the terms are agreed they can't change (409
        ``deal_frozen``). The verdict, their ask and your notes can always change. Marking terms agreed is done in the
        app.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fdl_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated deal

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_finder_deals_by_id(id_, body, request_options=request_options)
        )

    async def post_v1_finder_exclusions(
        self,
        body: FinderExclusionCreate | FinderExclusionCreateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderExclusionResult:
        """Adds what is new; an entry already on the list is skipped, so sending the same file twice is safe.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            How many were added

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(await self._with_raw_response.post_v1_finder_exclusions(body, request_options=request_options))

    async def post_v1_finder_lists(
        self, body: FinderListCreate | FinderListCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FinderList:
        """A list with the same name (any case) already on the brand is returned as it is, with 200 instead of 201.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The list that already had that name

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(await self._with_raw_response.post_v1_finder_lists(body, request_options=request_options))

    async def post_v1_finder_lists_by_id_members(
        self,
        id_: str,
        body: FinderListMembers | FinderListMembersDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderListMembersResult:
        """Puts saved prospects on the list (``on: true``, the default) or takes them off. Prospects that aren't saved,
        or belong to another brand, are skipped and not counted in ``changed``.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fls_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            How many changed

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_finder_lists_by_id_members(id_, body, request_options=request_options)
        )

    async def post_v1_finder_pipeline_by_discovery_id_lane(
        self,
        discovery_id: str,
        body: FinderLanePlacement | FinderLanePlacementDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderLaneResult:
        """Moves a saved prospect into a lane of the stage it's in, or back to the stage's main column with ``lane_id:
        null``. To change stage too, send ``lane_id`` to the stage move instead.

        **Scope:** ``finder:write``

        Args:
            discovery_id: Prefixed id (``fdi_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Where the card sits now

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_finder_pipeline_by_discovery_id_lane(
                discovery_id, body, request_options=request_options
            ),
        )

    async def post_v1_finder_pipeline_by_discovery_id_stage(
        self,
        discovery_id: str,
        body: FinderStageChange | FinderStageChangeDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderStageResult:
        """Moves a saved prospect to another stage, and into one of its lanes if you send ``lane_id``. ``declined`` and
        ``on_hold`` need a ``reason``. ``activated`` is never set by hand: agree the terms and add them to AffiliateRail
        in the app.

        **Scope:** ``finder:write``

        Args:
            discovery_id: Prefixed id (``fdi_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Where it moved from and to

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_finder_pipeline_by_discovery_id_stage(
                discovery_id, body, request_options=request_options
            ),
        )

    async def post_v1_finder_prospects_by_id(
        self,
        id_: str,
        body: FinderProspectUpdate | FinderProspectUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderProspectDetail:
        """The notes a team keeps on a prospect: who owns it, its tags, a new note, a follow-up date and the
        do-not-contact mark. Each field sent is written; fields left out are unchanged. ``note`` adds a note to the
        thread rather than replacing one. Stage changes go through the pipeline.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fdi_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The updated prospect

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_finder_prospects_by_id(id_, body, request_options=request_options)
        )

    async def post_v1_finder_prospects_by_id_notes(
        self,
        id_: str,
        body: FinderNoteCreate | FinderNoteCreateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderNote:
        """Adds a note to the prospect's thread. The author is ``author_user_id`` when you send one, otherwise whoever
        made the key, or the account owner if they've left. Mentions aren't sent from the API: an @Name stays as text.

        Your team sees it in the app, and a ``note.added`` webhook goes out. With a test key, on a sample prospect, the
        note is written and the webhook goes to your test endpoints only.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fdi_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The new note

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_finder_prospects_by_id_notes(
                id_, body, request_options=request_options
            ),
        )

    async def post_v1_finder_prospects_by_id_reveal_email(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FinderRevealResult:
        """Looks up the email address of one saved prospect. Spends one email credit, only when a usable address comes
        back: if nothing is found the credit is refunded in the same call, and ``refunded`` says so. A prospect already
        revealed costs nothing.

        Send an ``Idempotency-Key``: a retry with the same key answers the first result and never spends twice.

        A test key answers a sample address and spends nothing.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fdi_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            What the look found

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_finder_prospects_by_id_reveal_email(
                id_, request_options=request_options
            ),
        )

    async def post_v1_finder_prospects_hide(
        self,
        body: FinderProspectHide | FinderProspectHideDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderHideResult:
        """Not a fit. Soft, never a delete: the rows move to the ``hidden`` view and ``restore`` brings them back.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            What was hidden

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_finder_prospects_hide(body, request_options=request_options)
        )

    async def post_v1_finder_prospects_restore(
        self,
        body: FinderProspectRestore | FinderProspectRestoreDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderRestoreResult:
        """**Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            What was restored

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_finder_prospects_restore(body, request_options=request_options)
        )

    async def post_v1_finder_prospects_save(
        self,
        body: FinderProspectSave | FinderProspectSaveDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderSaveResult:
        """Free: saving never spends a credit. Each newly saved prospect gets a deal from the brand's default offer;
        with no offer yet, ``needs_offer`` is true.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            What was saved

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_finder_prospects_save(body, request_options=request_options)
        )

    async def post_v1_finder_searches(
        self,
        body: FinderSearchCreate | FinderSearchCreateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderSearch:
        """Spends one search credit and starts the search in the background. Poll ``GET /searches/{id}``, then read what
        it found with ``GET /prospects``. If the search can't start, the credit comes back straight away and the search
        answers ``failed`` with ``credit_refunded: true``.

        Send an ``Idempotency-Key``: a retry with the same key answers the first search and never spends twice.

        A test key answers a ``queued`` search that is stored nowhere and never runs. It spends nothing.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The search

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(await self._with_raw_response.post_v1_finder_searches(body, request_options=request_options))

    async def post_v1_finder_searches_clone(
        self,
        body: FinderCloneSearchCreate | FinderCloneSearchCreateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderSearch:
        """Clone your best affiliates, step two. Spends one search credit and looks for creators like the ones you send,
        on the profile you send. Leave ``profile`` out and the creators are read again first, free, as ``POST
        /searches/clone-profile`` would.

        Poll ``GET /searches/{id}`` like any search. If it can't start, the credit comes back straight away and the
        search answers ``failed`` with ``credit_refunded: true``. A profile with no topic, brand or hashtag is refused
        with ``profile_empty`` before anything is spent.

        Send an ``Idempotency-Key``: a retry with the same key answers the first search and never spends twice.

        A test key answers a ``queued`` search that is stored nowhere and never runs. It spends nothing.

        Answers 404 ``feature_off`` while clone search isn't switched on for the deployment.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The search

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_finder_searches_clone(body, request_options=request_options)
        )

    async def post_v1_finder_searches_clone_profile(
        self,
        body: FinderCloneProfileCreate | FinderCloneProfileCreateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FinderCloneProfile:
        """Clone your best affiliates, step one. Send one to ten creators you already rate, as links or as your own
        prospects, and get back what they have in common: topics, audience, formats, brands they promote, size and
        hashtags. Free: no credit is spent.

        Check the profile, edit it if you like, and send it to ``POST /searches/clone``. If ``searchable`` is false the
        profile has nothing to search on, so add a topic, a brand or a hashtag first.

        A test key reads nobody. It parses the links like a live key and answers a profile with only the platforms
        filled in.

        Answers 404 ``feature_off`` while clone search isn't switched on for the deployment.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The creators read and their profile

        Raises:
            ApiError: Invalid request Missing or unknown API key The organization's Recruit Affiliates plan does not
                include the API Key lacks the required scope No such object in your organization In conflict with the
                object's state, or the same idempotent request is still running The request was understood and refused
                Rate limited, by key or by organization: see Retry-After and X-RateLimit-Scope Not available to a test
                key (``sandbox_no_send``) ``error`` is ``FinderError | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v1_finder_searches_clone_profile(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncRecruitAffiliatesAiWithRawResponse:
        return self._with_raw_response


class RecruitAffiliatesAiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_v1_finder_activity(
        self,
        *,
        brand_id: str | None = None,
        verb: str | None = None,
        actor: str | None = None,
        prospect_id: str | None = None,
        since: RFC3339DateTime | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderActivityPage, GetV1FinderActivityErrorBody]:
        """What your team and the product did on a brand, newest first: stage moves, notes, owners, replies, invites and
        more. Filter by ``verb``, ``actor``, ``prospect_id`` and ``since``. A test key sees only lines about sample
        prospects.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            verb: Only this kind of line, like ``note.added``. Send several separated by commas.
            actor: One teammate's ``id`` from ``GET /team``, or ``system`` for what the product did on its own
            prospect_id: One prospect's lines
            since: Only lines from this time on, ISO 8601
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/activity"),
            query_params=[
                param[str | None]("brand_id", brand_id),
                param[str | None]("verb", verb),
                param[str | None]("actor", actor),
                param[str | None]("prospect_id", prospect_id),
                param[RFC3339DateTime | None]("since", since),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderActivityPage],
            error_mapper=get_v1_finder_activity_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_brands(
        self,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderBrandPage, GetV1FinderBrandsErrorBody]:
        """Every brand of the organization, oldest first. The oldest is the default wherever a ``brand_id`` is left out.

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
            url_template=self._server.default("/v1/finder/brands"),
            query_params=[param[str | None]("limit", limit), param[str | None]("cursor", cursor)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderBrandPage],
            error_mapper=get_v1_finder_brands_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_brands_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FinderBrandDetail, GetV1FinderBrandsByIdErrorBody]:
        """The brand's profile and its scans: the latest, the one running now if any, and when the next weekly scan is
        due.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fbr_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/brands/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderBrandDetail],
            error_mapper=get_v1_finder_brands_by_id_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_campaigns(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderCampaignPage, GetV1FinderCampaignsErrorBody]:
        """The brand's campaigns, newest first.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/campaigns"),
            query_params=[
                param[str | None]("brand_id", brand_id),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderCampaignPage],
            error_mapper=get_v1_finder_campaigns_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_campaigns_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FinderCampaignDetail, GetV1FinderCampaignsByIdErrorBody]:
        """One campaign with its numbers: members, enrolled, sent, replied, bounced and unsubscribed.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fca_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/campaigns/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderCampaignDetail],
            error_mapper=get_v1_finder_campaigns_by_id_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_credits(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FinderCredits, GetV1FinderCreditsErrorBody]:
        """Email and search credits: this period's allowance, what's spent (net of refunds), what's left and when it
        resets.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/credits"),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderCredits],
            error_mapper=get_v1_finder_credits_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_credits_ledger(
        self,
        *,
        kind: KindSearchOrStr | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderCreditEntryPage, GetV1FinderCreditsLedgerErrorBody]:
        """Every credit spent, refunded or granted, newest first. A refund names the spend it gives back in
        ``refund_of``.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            kind: Value sent with the request.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/credits/ledger"),
            query_params=[
                param[KindSearchOrStr | None]("kind", kind),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderCreditEntryPage],
            error_mapper=get_v1_finder_credits_ledger_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_deals(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderDealPage, GetV1FinderDealsErrorBody]:
        """Saved prospects with a deal, best fit first: the Deals view.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/deals"),
            query_params=[
                param[str | None]("brand_id", brand_id),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderDealPage],
            error_mapper=get_v1_finder_deals_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_deals_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FinderDealDetail, GetV1FinderDealsByIdErrorBody]:
        """One deal with every version of its terms, oldest first.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fdl_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/deals/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderDealDetail],
            error_mapper=get_v1_finder_deals_by_id_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_exclusions(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderExclusionPage, GetV1FinderExclusionsErrorBody]:
        """Affiliates the brand already works with, so Discover never offers them. Email addresses marked do not contact
        are left out of this list.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/exclusions"),
            query_params=[
                param[str | None]("brand_id", brand_id),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderExclusionPage],
            error_mapper=get_v1_finder_exclusions_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_lanes(
        self,
        *,
        brand_id: str | None = None,
        stage: StageGetV1FinderLanesOrStr | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderLanePage, GetV1FinderLanesErrorBody]:
        """The brand's lanes, by stage and then position. A **lane** is a column your team adds inside a stage, like
        "Sent the sample" inside Interested. A card's ``stage`` is always one of the nine stages, and ``lane_id`` says
        where it sits inside it.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            stage: Only this stage's lanes
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/lanes"),
            query_params=[
                param[str | None]("brand_id", brand_id),
                param[StageGetV1FinderLanesOrStr | None]("stage", stage),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderLanePage],
            error_mapper=get_v1_finder_lanes_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_lists(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderListPage, GetV1FinderListsErrorBody]:
        """The brand's lists, oldest first, each with how many saved prospects are on it.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/lists"),
            query_params=[
                param[str | None]("brand_id", brand_id),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderListPage],
            error_mapper=get_v1_finder_lists_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_notifications(
        self,
        *,
        user_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderNotificationPage, GetV1FinderNotificationsErrorBody]:
        """A teammate's notification timeline, newest first, up to 100. A key belongs to the organization, not a person,
        so this reads the account owner's unless ``user_id`` names another teammate.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            user_id: Whose notifications. Defaults to the account owner.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/notifications"),
            query_params=[
                param[str | None]("user_id", user_id),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderNotificationPage],
            error_mapper=get_v1_finder_notifications_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_pipeline(
        self,
        *,
        brand_id: str | None = None,
        channel: ChannelOrStr | None = None,
        country: str | None = None,
        assignee: str | None = None,
        list_id: str | None = None,
        tag: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderPipeline, GetV1FinderPipelineErrorBody]:
        """The brand's saved prospects by stage, up to 100 cards a stage, with the board's five numbers.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            channel: Value sent with the request.
            country: Value sent with the request.
            assignee: A user id, or ``unassigned``
            list_id: Prefixed id (``fls_…``)
            tag: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/pipeline"),
            query_params=[
                param[str | None]("brand_id", brand_id),
                param[ChannelOrStr | None]("channel", channel),
                param[str | None]("country", country),
                param[str | None]("assignee", assignee),
                param[str | None]("list_id", list_id),
                param[str | None]("tag", tag),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderPipeline],
            error_mapper=get_v1_finder_pipeline_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_prospects(
        self,
        *,
        brand_id: str | None = None,
        view: ViewOrStr | None = None,
        channel: ChannelOrStr | None = None,
        fit: FitOrStr | None = None,
        search: str | None = None,
        country: str | None = None,
        language: str | None = None,
        competitor: str | None = None,
        stage: StageOrStr | None = None,
        has_email: HasEmailOrStr | None = None,
        assignee: str | None = None,
        list_id: str | None = None,
        sort: SortOrStr | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderProspectPage, GetV1FinderProspectsErrorBody]:
        """The brand's prospects in one view (``discover`` by default), with the app's filters and sorts.
        ``total_count`` counts the rows matching the filters. With the one list on, ``discover`` holds every row the
        scans kept, best fit first, and ``possible`` is always empty.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            view: Default ``discover``: matches scoring 60 and over, not saved-away, not hidden
            channel: Value sent with the request.
            fit: Value sent with the request.
            search: Matches a name, domain or handle
            country: Value sent with the request.
            language: Value sent with the request.
            competitor: Only prospects whose content names this competitor
            stage: Value sent with the request.
            has_email: Value sent with the request.
            assignee: A user id, or ``unassigned``
            list_id: Prefixed id (``fls_…``)
            sort: Default ``fit``: best score first
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/prospects"),
            query_params=[
                param[str | None]("brand_id", brand_id),
                param[ViewOrStr | None]("view", view),
                param[ChannelOrStr | None]("channel", channel),
                param[FitOrStr | None]("fit", fit),
                param[str | None]("search", search),
                param[str | None]("country", country),
                param[str | None]("language", language),
                param[str | None]("competitor", competitor),
                param[StageOrStr | None]("stage", stage),
                param[HasEmailOrStr | None]("has_email", has_email),
                param[str | None]("assignee", assignee),
                param[str | None]("list_id", list_id),
                param[SortOrStr | None]("sort", sort),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderProspectPage],
            error_mapper=get_v1_finder_prospects_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_prospects_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FinderProspectDetail, GetV1FinderProspectsByIdErrorBody]:
        """One prospect with the lists it is on.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fdi_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/prospects/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderProspectDetail],
            error_mapper=get_v1_finder_prospects_by_id_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_prospects_by_id_activity(
        self,
        id_: str,
        *,
        verb: str | None = None,
        since: RFC3339DateTime | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderActivityPage, GetV1FinderProspectsByIdActivityErrorBody]:
        """One prospect's timeline, newest first. Filter by ``verb`` and ``since``.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fdi_…``)
            verb: Only this kind of line, like ``note.added``. Send several separated by commas.
            since: Only lines from this time on, ISO 8601
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/prospects/{id}/activity"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[str | None]("verb", verb),
                param[RFC3339DateTime | None]("since", since),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderActivityPage],
            error_mapper=get_v1_finder_prospects_by_id_activity_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_prospects_by_id_notes(
        self,
        id_: str,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderNotePage, GetV1FinderProspectsByIdNotesErrorBody]:
        """The team's notes on one prospect, newest first. A mention of a teammate reads as @Name.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fdi_…``)
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/prospects/{id}/notes"),
            path_params=[param[str]("id", id_)],
            query_params=[param[str | None]("limit", limit), param[str | None]("cursor", cursor)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderNotePage],
            error_mapper=get_v1_finder_prospects_by_id_notes_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_requests(
        self,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderRequestPage, GetV1FinderRequestsErrorBody]:
        """The last 100 requests this key made to the Recruit Affiliates API, newest first: request id, method, path,
        status, error code, duration and time. No bodies or query strings are kept.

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
            url_template=self._server.default("/v1/finder/requests"),
            query_params=[param[str | None]("limit", limit), param[str | None]("cursor", cursor)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderRequestPage],
            error_mapper=get_v1_finder_requests_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_saved(
        self,
        *,
        brand_id: str | None = None,
        view: ViewGetV1FinderSavedOrStr | None = None,
        channel: ChannelOrStr | None = None,
        fit: FitOrStr | None = None,
        search: str | None = None,
        country: str | None = None,
        language: str | None = None,
        competitor: str | None = None,
        stage: StageOrStr | None = None,
        has_email: HasEmailOrStr | None = None,
        assignee: str | None = None,
        list_id: str | None = None,
        sort: SortOrStr | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderSavedProspectPage, GetV1FinderSavedErrorBody]:
        """Saved's three views: ``saved`` (default), ``deals`` (saved with a deal) and ``hidden`` (ruled out,
        restorable).

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            view: Default ``saved``
            channel: Value sent with the request.
            fit: Value sent with the request.
            search: Matches a name, domain or handle
            country: Value sent with the request.
            language: Value sent with the request.
            competitor: Only prospects whose content names this competitor
            stage: Value sent with the request.
            has_email: Value sent with the request.
            assignee: A user id, or ``unassigned``
            list_id: Prefixed id (``fls_…``)
            sort: Default ``fit``: best score first
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/saved"),
            query_params=[
                param[str | None]("brand_id", brand_id),
                param[ViewGetV1FinderSavedOrStr | None]("view", view),
                param[ChannelOrStr | None]("channel", channel),
                param[FitOrStr | None]("fit", fit),
                param[str | None]("search", search),
                param[str | None]("country", country),
                param[str | None]("language", language),
                param[str | None]("competitor", competitor),
                param[StageOrStr | None]("stage", stage),
                param[HasEmailOrStr | None]("has_email", has_email),
                param[str | None]("assignee", assignee),
                param[str | None]("list_id", list_id),
                param[SortOrStr | None]("sort", sort),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderSavedProspectPage],
            error_mapper=get_v1_finder_saved_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_searches(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderSearchPage, GetV1FinderSearchesErrorBody]:
        """The brand's searches, newest first, up to 100, with how far each has got.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/searches"),
            query_params=[
                param[str | None]("brand_id", brand_id),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderSearchPage],
            error_mapper=get_v1_finder_searches_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_searches_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FinderSearch, GetV1FinderSearchesByIdErrorBody]:
        """One search and its state: ``queued``, ``running``, ``done``, ``failed`` (credit refunded) or
        ``stopped_at_ceiling``.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fsc_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/searches/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderSearch],
            error_mapper=get_v1_finder_searches_by_id_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_segments(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderSegmentPage, GetV1FinderSegmentsErrorBody]:
        """The brand's smart segments. A **segment** is a saved filter over your saved prospects, so who is in it
        changes as they do. ``count`` and ``with_email`` are worked out when you ask.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/segments"),
            query_params=[
                param[str | None]("brand_id", brand_id),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderSegmentPage],
            error_mapper=get_v1_finder_segments_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_segments_by_id_members(
        self,
        id_: str,
        *,
        sort: SortOrStr | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderProspectPage, GetV1FinderSegmentsByIdMembersErrorBody]:
        """The saved prospects in a segment right now, in the same shape as ``GET /prospects``. A segment that reads
        ``owner: me`` means whoever made the key.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fseg_…``)
            sort: Default ``fit``: best score first
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/segments/{id}/members"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[SortOrStr | None]("sort", sort),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderProspectPage],
            error_mapper=get_v1_finder_segments_by_id_members_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_settings(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FinderSettings, GetV1FinderSettingsErrorBody]:
        """The plan, the team's seats and the connected inboxes.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/settings"),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderSettings],
            error_mapper=get_v1_finder_settings_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_team(
        self,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderTeamMemberPage, GetV1FinderTeamErrorBody]:
        """Everyone who has joined your team, owners first. Use ``user_id`` for a prospect's owner and a note's author;
        webhook events name people by ``id``. Email addresses are shown only when an owner or an admin made the key.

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
            url_template=self._server.default("/v1/finder/team"),
            query_params=[param[str | None]("limit", limit), param[str | None]("cursor", cursor)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderTeamMemberPage],
            error_mapper=get_v1_finder_team_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_threads(
        self,
        *,
        view: ViewGetV1FinderThreadsOrStr | None = None,
        filter_: FilterOrStr | None = None,
        inbox_id: str | None = None,
        owner_user_id: str | None = None,
        stage: StageOrStr | None = None,
        campaign_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderThreadPage, GetV1FinderThreadsErrorBody]:
        """Your Mailroom's threads: the ones that need a reply first, then newest first. A **thread** is one email
        conversation with one person. Message bodies never come back over the API. A test key gets an empty list.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            view: ``replies`` (the default): every thread they've written on. ``needs_reply``: their message is the
                latest and it's interested or a question. ``snoozed``, or ``all`` for everything sent.
            filter_: One kind of reply
            inbox_id: One mailbox, from ``GET /settings``
            owner_user_id: A teammate's ``user_id`` from ``GET /team``, or ``unassigned``
            stage: Value sent with the request.
            campaign_id: Prefixed id (``fca_…``)
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/threads"),
            query_params=[
                param[ViewGetV1FinderThreadsOrStr | None]("view", view),
                param[FilterOrStr | None]("filter", filter_),
                param[str | None]("inbox_id", inbox_id),
                param[str | None]("owner_user_id", owner_user_id),
                param[StageOrStr | None]("stage", stage),
                param[str | None]("campaign_id", campaign_id),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderThreadPage],
            error_mapper=get_v1_finder_threads_error_mapper,
            request_options=request_options,
        )

    def get_v1_finder_threads_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FinderThreadDetail, GetV1FinderThreadsByIdErrorBody]:
        """One thread and its messages, oldest first: who wrote, what kind of reply it was and when. No message bodies:
        read those in the Mailroom.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fth_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/threads/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderThreadDetail],
            error_mapper=get_v1_finder_threads_by_id_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_ask(
        self, body: FinderAskCreate | FinderAskCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FinderAsk, PostV1FinderAskErrorBody]:
        """Turn a sentence such as "UK bloggers who write about baby sleep and already work with my rivals" into the
        filters Discover has, and read the first matches. One model call on the cheap writer model, then a read. Free:
        it spends no credit and starts no search. It is a POST because the question is a body, not because it changes
        anything, so a read key may call it.

        ``understood`` is what the question set, and only that. ``not_understood`` is any part no filter can hold.
        ``matched`` counts every prospect that fits, ``prospects`` is the first ``limit`` of them, best fit first.

        When under 10 match and the question had a topic, ``search_for_the_gap`` names it: pass it to ``POST /searches``
        to look for more, which costs a search credit. Asking never does.

        Answers 404 ``feature_off`` while ask isn't switched on for the deployment, and 501 ``ask_unavailable`` when
        this deployment has no model key. A test key reads the sample prospects only.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/ask"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderAskCreate | FinderAskCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderAsk],
            error_mapper=post_v1_finder_ask_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_brands_by_id(
        self,
        id_: str,
        body: FinderBrandUpdate | FinderBrandUpdateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderBrand, PostV1FinderBrandsByIdErrorBody]:
        """Each field sent replaces what is there; fields left out are unchanged. Summary, competitors and keywords
        reach the next weekly scan. Targeting re-scores the brand's prospects before this answers.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fbr_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/brands/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderBrandUpdate | FinderBrandUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderBrand],
            error_mapper=post_v1_finder_brands_by_id_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_campaigns(
        self,
        body: FinderCampaignCreate | FinderCampaignCreateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderCampaignDetail, PostV1FinderCampaignsErrorBody]:
        """A draft, with who's in checked straight away. Nothing sends: someone reviews and approves the emails, then
        starts it, in the app.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/campaigns"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderCampaignCreate | FinderCampaignCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderCampaignDetail],
            error_mapper=post_v1_finder_campaigns_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_campaigns_by_id_pause(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FinderCampaignDetail, PostV1FinderCampaignsByIdPauseErrorBody]:
        """Only a running campaign pauses. Nothing more sends until it resumes; everything sent is kept. Pausing a
        paused campaign changes nothing.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fca_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/campaigns/{id}/pause"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderCampaignDetail],
            error_mapper=post_v1_finder_campaigns_by_id_pause_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_campaigns_by_id_resume(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FinderCampaignDetail, PostV1FinderCampaignsByIdResumeErrorBody]:
        """Only a paused campaign resumes, and only when every check it passed at launch still passes (a 422
        ``preflight_failed`` names the first that doesn't). The next emails go in the next sending window. Resuming a
        running campaign changes nothing.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fca_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/campaigns/{id}/resume"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderCampaignDetail],
            error_mapper=post_v1_finder_campaigns_by_id_resume_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_campaigns_by_id_stop(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FinderCampaignDetail, PostV1FinderCampaignsByIdStopErrorBody]:
        """For good: nothing else sends from it. People never reached are cancelled; everything sent is kept. Stopping a
        stopped campaign changes nothing.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fca_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/campaigns/{id}/stop"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderCampaignDetail],
            error_mapper=post_v1_finder_campaigns_by_id_stop_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_deals(
        self, body: FinderDealCreate | FinderDealCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FinderDealDetail, PostV1FinderDealsErrorBody]:
        """A deal for a saved prospect, from the brand's default offer. Send ``terms`` to offer different ones straight
        away, as the next version. A prospect that already has a deal gets that deal back, with 200 instead of 201.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/deals"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderDealCreate | FinderDealCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderDealDetail],
            error_mapper=post_v1_finder_deals_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_deals_by_id(
        self,
        id_: str,
        body: FinderDealUpdate | FinderDealUpdateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderDealDetail, PostV1FinderDealsByIdErrorBody]:
        """New ``terms`` are written as the next version; once the terms are agreed they can't change (409
        ``deal_frozen``). The verdict, their ask and your notes can always change. Marking terms agreed is done in the
        app.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fdl_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/deals/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderDealUpdate | FinderDealUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderDealDetail],
            error_mapper=post_v1_finder_deals_by_id_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_exclusions(
        self,
        body: FinderExclusionCreate | FinderExclusionCreateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderExclusionResult, PostV1FinderExclusionsErrorBody]:
        """Adds what is new; an entry already on the list is skipped, so sending the same file twice is safe.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/exclusions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderExclusionCreate | FinderExclusionCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderExclusionResult],
            error_mapper=post_v1_finder_exclusions_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_lists(
        self, body: FinderListCreate | FinderListCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FinderList, PostV1FinderListsErrorBody]:
        """A list with the same name (any case) already on the brand is returned as it is, with 200 instead of 201.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/lists"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderListCreate | FinderListCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderList],
            error_mapper=post_v1_finder_lists_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_lists_by_id_members(
        self,
        id_: str,
        body: FinderListMembers | FinderListMembersDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderListMembersResult, PostV1FinderListsByIdMembersErrorBody]:
        """Puts saved prospects on the list (``on: true``, the default) or takes them off. Prospects that aren't saved,
        or belong to another brand, are skipped and not counted in ``changed``.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fls_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/lists/{id}/members"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderListMembers | FinderListMembersDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderListMembersResult],
            error_mapper=post_v1_finder_lists_by_id_members_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_pipeline_by_discovery_id_lane(
        self,
        discovery_id: str,
        body: FinderLanePlacement | FinderLanePlacementDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderLaneResult, PostV1FinderPipelineByDiscoveryIdLaneErrorBody]:
        """Moves a saved prospect into a lane of the stage it's in, or back to the stage's main column with ``lane_id:
        null``. To change stage too, send ``lane_id`` to the stage move instead.

        **Scope:** ``finder:write``

        Args:
            discovery_id: Prefixed id (``fdi_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/pipeline/{discovery_id}/lane"),
            path_params=[param[str]("discovery_id", discovery_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderLanePlacement | FinderLanePlacementDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderLaneResult],
            error_mapper=post_v1_finder_pipeline_by_discovery_id_lane_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_pipeline_by_discovery_id_stage(
        self,
        discovery_id: str,
        body: FinderStageChange | FinderStageChangeDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderStageResult, PostV1FinderPipelineByDiscoveryIdStageErrorBody]:
        """Moves a saved prospect to another stage, and into one of its lanes if you send ``lane_id``. ``declined`` and
        ``on_hold`` need a ``reason``. ``activated`` is never set by hand: agree the terms and add them to AffiliateRail
        in the app.

        **Scope:** ``finder:write``

        Args:
            discovery_id: Prefixed id (``fdi_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/pipeline/{discovery_id}/stage"),
            path_params=[param[str]("discovery_id", discovery_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderStageChange | FinderStageChangeDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderStageResult],
            error_mapper=post_v1_finder_pipeline_by_discovery_id_stage_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_prospects_by_id(
        self,
        id_: str,
        body: FinderProspectUpdate | FinderProspectUpdateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderProspectDetail, PostV1FinderProspectsByIdErrorBody]:
        """The notes a team keeps on a prospect: who owns it, its tags, a new note, a follow-up date and the
        do-not-contact mark. Each field sent is written; fields left out are unchanged. ``note`` adds a note to the
        thread rather than replacing one. Stage changes go through the pipeline.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fdi_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/prospects/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderProspectUpdate | FinderProspectUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderProspectDetail],
            error_mapper=post_v1_finder_prospects_by_id_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_prospects_by_id_notes(
        self,
        id_: str,
        body: FinderNoteCreate | FinderNoteCreateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderNote, PostV1FinderProspectsByIdNotesErrorBody]:
        """Adds a note to the prospect's thread. The author is ``author_user_id`` when you send one, otherwise whoever
        made the key, or the account owner if they've left. Mentions aren't sent from the API: an @Name stays as text.

        Your team sees it in the app, and a ``note.added`` webhook goes out. With a test key, on a sample prospect, the
        note is written and the webhook goes to your test endpoints only.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fdi_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/prospects/{id}/notes"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderNoteCreate | FinderNoteCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderNote],
            error_mapper=post_v1_finder_prospects_by_id_notes_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_prospects_by_id_reveal_email(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FinderRevealResult, PostV1FinderProspectsByIdRevealEmailErrorBody]:
        """Looks up the email address of one saved prospect. Spends one email credit, only when a usable address comes
        back: if nothing is found the credit is refunded in the same call, and ``refunded`` says so. A prospect already
        revealed costs nothing.

        Send an ``Idempotency-Key``: a retry with the same key answers the first result and never spends twice.

        A test key answers a sample address and spends nothing.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fdi_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/prospects/{id}/reveal_email"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderRevealResult],
            error_mapper=post_v1_finder_prospects_by_id_reveal_email_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_prospects_hide(
        self, body: FinderProspectHide | FinderProspectHideDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FinderHideResult, PostV1FinderProspectsHideErrorBody]:
        """Not a fit. Soft, never a delete: the rows move to the ``hidden`` view and ``restore`` brings them back.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/prospects/hide"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderProspectHide | FinderProspectHideDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderHideResult],
            error_mapper=post_v1_finder_prospects_hide_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_prospects_restore(
        self,
        body: FinderProspectRestore | FinderProspectRestoreDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderRestoreResult, PostV1FinderProspectsRestoreErrorBody]:
        """**Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/prospects/restore"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderProspectRestore | FinderProspectRestoreDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderRestoreResult],
            error_mapper=post_v1_finder_prospects_restore_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_prospects_save(
        self, body: FinderProspectSave | FinderProspectSaveDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FinderSaveResult, PostV1FinderProspectsSaveErrorBody]:
        """Free: saving never spends a credit. Each newly saved prospect gets a deal from the brand's default offer;
        with no offer yet, ``needs_offer`` is true.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/prospects/save"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderProspectSave | FinderProspectSaveDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderSaveResult],
            error_mapper=post_v1_finder_prospects_save_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_searches(
        self, body: FinderSearchCreate | FinderSearchCreateDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FinderSearch, PostV1FinderSearchesErrorBody]:
        """Spends one search credit and starts the search in the background. Poll ``GET /searches/{id}``, then read what
        it found with ``GET /prospects``. If the search can't start, the credit comes back straight away and the search
        answers ``failed`` with ``credit_refunded: true``.

        Send an ``Idempotency-Key``: a retry with the same key answers the first search and never spends twice.

        A test key answers a ``queued`` search that is stored nowhere and never runs. It spends nothing.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/searches"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderSearchCreate | FinderSearchCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderSearch],
            error_mapper=post_v1_finder_searches_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_searches_clone(
        self,
        body: FinderCloneSearchCreate | FinderCloneSearchCreateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderSearch, PostV1FinderSearchesCloneErrorBody]:
        """Clone your best affiliates, step two. Spends one search credit and looks for creators like the ones you send,
        on the profile you send. Leave ``profile`` out and the creators are read again first, free, as ``POST
        /searches/clone-profile`` would.

        Poll ``GET /searches/{id}`` like any search. If it can't start, the credit comes back straight away and the
        search answers ``failed`` with ``credit_refunded: true``. A profile with no topic, brand or hashtag is refused
        with ``profile_empty`` before anything is spent.

        Send an ``Idempotency-Key``: a retry with the same key answers the first search and never spends twice.

        A test key answers a ``queued`` search that is stored nowhere and never runs. It spends nothing.

        Answers 404 ``feature_off`` while clone search isn't switched on for the deployment.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/searches/clone"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderCloneSearchCreate | FinderCloneSearchCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderSearch],
            error_mapper=post_v1_finder_searches_clone_error_mapper,
            request_options=request_options,
        )

    def post_v1_finder_searches_clone_profile(
        self,
        body: FinderCloneProfileCreate | FinderCloneProfileCreateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderCloneProfile, PostV1FinderSearchesCloneProfileErrorBody]:
        """Clone your best affiliates, step one. Send one to ten creators you already rate, as links or as your own
        prospects, and get back what they have in common: topics, audience, formats, brands they promote, size and
        hashtags. Free: no credit is spent.

        Check the profile, edit it if you like, and send it to ``POST /searches/clone``. If ``searchable`` is false the
        profile has nothing to search on, so add a topic, a brand or a hashtag first.

        A test key reads nobody. It parses the links like a live key and answers a profile with only the platforms
        filled in.

        Answers 404 ``feature_off`` while clone search isn't switched on for the deployment.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/searches/clone-profile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderCloneProfileCreate | FinderCloneProfileCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[FinderCloneProfile],
            error_mapper=post_v1_finder_searches_clone_profile_error_mapper,
            request_options=request_options,
        )


class AsyncRecruitAffiliatesAiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_v1_finder_activity(
        self,
        *,
        brand_id: str | None = None,
        verb: str | None = None,
        actor: str | None = None,
        prospect_id: str | None = None,
        since: RFC3339DateTime | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderActivityPage, GetV1FinderActivityErrorBody]:
        """What your team and the product did on a brand, newest first: stage moves, notes, owners, replies, invites and
        more. Filter by ``verb``, ``actor``, ``prospect_id`` and ``since``. A test key sees only lines about sample
        prospects.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            verb: Only this kind of line, like ``note.added``. Send several separated by commas.
            actor: One teammate's ``id`` from ``GET /team``, or ``system`` for what the product did on its own
            prospect_id: One prospect's lines
            since: Only lines from this time on, ISO 8601
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/activity"),
            query_params=[
                param[str | None]("brand_id", brand_id),
                param[str | None]("verb", verb),
                param[str | None]("actor", actor),
                param[str | None]("prospect_id", prospect_id),
                param[RFC3339DateTime | None]("since", since),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderActivityPage],
            error_mapper=get_v1_finder_activity_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_brands(
        self,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderBrandPage, GetV1FinderBrandsErrorBody]:
        """Every brand of the organization, oldest first. The oldest is the default wherever a ``brand_id`` is left out.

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
            url_template=self._server.default("/v1/finder/brands"),
            query_params=[param[str | None]("limit", limit), param[str | None]("cursor", cursor)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderBrandPage],
            error_mapper=get_v1_finder_brands_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_brands_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FinderBrandDetail, GetV1FinderBrandsByIdErrorBody]:
        """The brand's profile and its scans: the latest, the one running now if any, and when the next weekly scan is
        due.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fbr_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/brands/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderBrandDetail],
            error_mapper=get_v1_finder_brands_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_campaigns(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderCampaignPage, GetV1FinderCampaignsErrorBody]:
        """The brand's campaigns, newest first.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/campaigns"),
            query_params=[
                param[str | None]("brand_id", brand_id),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderCampaignPage],
            error_mapper=get_v1_finder_campaigns_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_campaigns_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FinderCampaignDetail, GetV1FinderCampaignsByIdErrorBody]:
        """One campaign with its numbers: members, enrolled, sent, replied, bounced and unsubscribed.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fca_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/campaigns/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderCampaignDetail],
            error_mapper=get_v1_finder_campaigns_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_credits(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FinderCredits, GetV1FinderCreditsErrorBody]:
        """Email and search credits: this period's allowance, what's spent (net of refunds), what's left and when it
        resets.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/credits"),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderCredits],
            error_mapper=get_v1_finder_credits_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_credits_ledger(
        self,
        *,
        kind: KindSearchOrStr | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderCreditEntryPage, GetV1FinderCreditsLedgerErrorBody]:
        """Every credit spent, refunded or granted, newest first. A refund names the spend it gives back in
        ``refund_of``.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            kind: Value sent with the request.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/credits/ledger"),
            query_params=[
                param[KindSearchOrStr | None]("kind", kind),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderCreditEntryPage],
            error_mapper=get_v1_finder_credits_ledger_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_deals(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderDealPage, GetV1FinderDealsErrorBody]:
        """Saved prospects with a deal, best fit first: the Deals view.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/deals"),
            query_params=[
                param[str | None]("brand_id", brand_id),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderDealPage],
            error_mapper=get_v1_finder_deals_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_deals_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FinderDealDetail, GetV1FinderDealsByIdErrorBody]:
        """One deal with every version of its terms, oldest first.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fdl_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/deals/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderDealDetail],
            error_mapper=get_v1_finder_deals_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_exclusions(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderExclusionPage, GetV1FinderExclusionsErrorBody]:
        """Affiliates the brand already works with, so Discover never offers them. Email addresses marked do not contact
        are left out of this list.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/exclusions"),
            query_params=[
                param[str | None]("brand_id", brand_id),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderExclusionPage],
            error_mapper=get_v1_finder_exclusions_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_lanes(
        self,
        *,
        brand_id: str | None = None,
        stage: StageGetV1FinderLanesOrStr | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderLanePage, GetV1FinderLanesErrorBody]:
        """The brand's lanes, by stage and then position. A **lane** is a column your team adds inside a stage, like
        "Sent the sample" inside Interested. A card's ``stage`` is always one of the nine stages, and ``lane_id`` says
        where it sits inside it.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            stage: Only this stage's lanes
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/lanes"),
            query_params=[
                param[str | None]("brand_id", brand_id),
                param[StageGetV1FinderLanesOrStr | None]("stage", stage),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderLanePage],
            error_mapper=get_v1_finder_lanes_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_lists(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderListPage, GetV1FinderListsErrorBody]:
        """The brand's lists, oldest first, each with how many saved prospects are on it.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/lists"),
            query_params=[
                param[str | None]("brand_id", brand_id),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderListPage],
            error_mapper=get_v1_finder_lists_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_notifications(
        self,
        *,
        user_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderNotificationPage, GetV1FinderNotificationsErrorBody]:
        """A teammate's notification timeline, newest first, up to 100. A key belongs to the organization, not a person,
        so this reads the account owner's unless ``user_id`` names another teammate.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            user_id: Whose notifications. Defaults to the account owner.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/notifications"),
            query_params=[
                param[str | None]("user_id", user_id),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderNotificationPage],
            error_mapper=get_v1_finder_notifications_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_pipeline(
        self,
        *,
        brand_id: str | None = None,
        channel: ChannelOrStr | None = None,
        country: str | None = None,
        assignee: str | None = None,
        list_id: str | None = None,
        tag: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderPipeline, GetV1FinderPipelineErrorBody]:
        """The brand's saved prospects by stage, up to 100 cards a stage, with the board's five numbers.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            channel: Value sent with the request.
            country: Value sent with the request.
            assignee: A user id, or ``unassigned``
            list_id: Prefixed id (``fls_…``)
            tag: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/pipeline"),
            query_params=[
                param[str | None]("brand_id", brand_id),
                param[ChannelOrStr | None]("channel", channel),
                param[str | None]("country", country),
                param[str | None]("assignee", assignee),
                param[str | None]("list_id", list_id),
                param[str | None]("tag", tag),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderPipeline],
            error_mapper=get_v1_finder_pipeline_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_prospects(
        self,
        *,
        brand_id: str | None = None,
        view: ViewOrStr | None = None,
        channel: ChannelOrStr | None = None,
        fit: FitOrStr | None = None,
        search: str | None = None,
        country: str | None = None,
        language: str | None = None,
        competitor: str | None = None,
        stage: StageOrStr | None = None,
        has_email: HasEmailOrStr | None = None,
        assignee: str | None = None,
        list_id: str | None = None,
        sort: SortOrStr | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderProspectPage, GetV1FinderProspectsErrorBody]:
        """The brand's prospects in one view (``discover`` by default), with the app's filters and sorts.
        ``total_count`` counts the rows matching the filters. With the one list on, ``discover`` holds every row the
        scans kept, best fit first, and ``possible`` is always empty.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            view: Default ``discover``: matches scoring 60 and over, not saved-away, not hidden
            channel: Value sent with the request.
            fit: Value sent with the request.
            search: Matches a name, domain or handle
            country: Value sent with the request.
            language: Value sent with the request.
            competitor: Only prospects whose content names this competitor
            stage: Value sent with the request.
            has_email: Value sent with the request.
            assignee: A user id, or ``unassigned``
            list_id: Prefixed id (``fls_…``)
            sort: Default ``fit``: best score first
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/prospects"),
            query_params=[
                param[str | None]("brand_id", brand_id),
                param[ViewOrStr | None]("view", view),
                param[ChannelOrStr | None]("channel", channel),
                param[FitOrStr | None]("fit", fit),
                param[str | None]("search", search),
                param[str | None]("country", country),
                param[str | None]("language", language),
                param[str | None]("competitor", competitor),
                param[StageOrStr | None]("stage", stage),
                param[HasEmailOrStr | None]("has_email", has_email),
                param[str | None]("assignee", assignee),
                param[str | None]("list_id", list_id),
                param[SortOrStr | None]("sort", sort),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderProspectPage],
            error_mapper=get_v1_finder_prospects_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_prospects_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FinderProspectDetail, GetV1FinderProspectsByIdErrorBody]:
        """One prospect with the lists it is on.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fdi_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/prospects/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderProspectDetail],
            error_mapper=get_v1_finder_prospects_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_prospects_by_id_activity(
        self,
        id_: str,
        *,
        verb: str | None = None,
        since: RFC3339DateTime | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderActivityPage, GetV1FinderProspectsByIdActivityErrorBody]:
        """One prospect's timeline, newest first. Filter by ``verb`` and ``since``.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fdi_…``)
            verb: Only this kind of line, like ``note.added``. Send several separated by commas.
            since: Only lines from this time on, ISO 8601
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/prospects/{id}/activity"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[str | None]("verb", verb),
                param[RFC3339DateTime | None]("since", since),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderActivityPage],
            error_mapper=get_v1_finder_prospects_by_id_activity_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_prospects_by_id_notes(
        self,
        id_: str,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderNotePage, GetV1FinderProspectsByIdNotesErrorBody]:
        """The team's notes on one prospect, newest first. A mention of a teammate reads as @Name.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fdi_…``)
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/prospects/{id}/notes"),
            path_params=[param[str]("id", id_)],
            query_params=[param[str | None]("limit", limit), param[str | None]("cursor", cursor)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderNotePage],
            error_mapper=get_v1_finder_prospects_by_id_notes_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_requests(
        self,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderRequestPage, GetV1FinderRequestsErrorBody]:
        """The last 100 requests this key made to the Recruit Affiliates API, newest first: request id, method, path,
        status, error code, duration and time. No bodies or query strings are kept.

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
            url_template=self._server.default("/v1/finder/requests"),
            query_params=[param[str | None]("limit", limit), param[str | None]("cursor", cursor)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderRequestPage],
            error_mapper=get_v1_finder_requests_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_saved(
        self,
        *,
        brand_id: str | None = None,
        view: ViewGetV1FinderSavedOrStr | None = None,
        channel: ChannelOrStr | None = None,
        fit: FitOrStr | None = None,
        search: str | None = None,
        country: str | None = None,
        language: str | None = None,
        competitor: str | None = None,
        stage: StageOrStr | None = None,
        has_email: HasEmailOrStr | None = None,
        assignee: str | None = None,
        list_id: str | None = None,
        sort: SortOrStr | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderSavedProspectPage, GetV1FinderSavedErrorBody]:
        """Saved's three views: ``saved`` (default), ``deals`` (saved with a deal) and ``hidden`` (ruled out,
        restorable).

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            view: Default ``saved``
            channel: Value sent with the request.
            fit: Value sent with the request.
            search: Matches a name, domain or handle
            country: Value sent with the request.
            language: Value sent with the request.
            competitor: Only prospects whose content names this competitor
            stage: Value sent with the request.
            has_email: Value sent with the request.
            assignee: A user id, or ``unassigned``
            list_id: Prefixed id (``fls_…``)
            sort: Default ``fit``: best score first
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/saved"),
            query_params=[
                param[str | None]("brand_id", brand_id),
                param[ViewGetV1FinderSavedOrStr | None]("view", view),
                param[ChannelOrStr | None]("channel", channel),
                param[FitOrStr | None]("fit", fit),
                param[str | None]("search", search),
                param[str | None]("country", country),
                param[str | None]("language", language),
                param[str | None]("competitor", competitor),
                param[StageOrStr | None]("stage", stage),
                param[HasEmailOrStr | None]("has_email", has_email),
                param[str | None]("assignee", assignee),
                param[str | None]("list_id", list_id),
                param[SortOrStr | None]("sort", sort),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderSavedProspectPage],
            error_mapper=get_v1_finder_saved_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_searches(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderSearchPage, GetV1FinderSearchesErrorBody]:
        """The brand's searches, newest first, up to 100, with how far each has got.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/searches"),
            query_params=[
                param[str | None]("brand_id", brand_id),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderSearchPage],
            error_mapper=get_v1_finder_searches_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_searches_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FinderSearch, GetV1FinderSearchesByIdErrorBody]:
        """One search and its state: ``queued``, ``running``, ``done``, ``failed`` (credit refunded) or
        ``stopped_at_ceiling``.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fsc_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/searches/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderSearch],
            error_mapper=get_v1_finder_searches_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_segments(
        self,
        *,
        brand_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderSegmentPage, GetV1FinderSegmentsErrorBody]:
        """The brand's smart segments. A **segment** is a saved filter over your saved prospects, so who is in it
        changes as they do. ``count`` and ``with_email`` are worked out when you ask.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            brand_id: Which brand. Defaults to the organization's oldest.
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/segments"),
            query_params=[
                param[str | None]("brand_id", brand_id),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderSegmentPage],
            error_mapper=get_v1_finder_segments_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_segments_by_id_members(
        self,
        id_: str,
        *,
        sort: SortOrStr | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderProspectPage, GetV1FinderSegmentsByIdMembersErrorBody]:
        """The saved prospects in a segment right now, in the same shape as ``GET /prospects``. A segment that reads
        ``owner: me`` means whoever made the key.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fseg_…``)
            sort: Default ``fit``: best score first
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/segments/{id}/members"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[SortOrStr | None]("sort", sort),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderProspectPage],
            error_mapper=get_v1_finder_segments_by_id_members_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_settings(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FinderSettings, GetV1FinderSettingsErrorBody]:
        """The plan, the team's seats and the connected inboxes.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/settings"),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderSettings],
            error_mapper=get_v1_finder_settings_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_team(
        self,
        *,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderTeamMemberPage, GetV1FinderTeamErrorBody]:
        """Everyone who has joined your team, owners first. Use ``user_id`` for a prospect's owner and a note's author;
        webhook events name people by ``id``. Email addresses are shown only when an owner or an admin made the key.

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
            url_template=self._server.default("/v1/finder/team"),
            query_params=[param[str | None]("limit", limit), param[str | None]("cursor", cursor)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderTeamMemberPage],
            error_mapper=get_v1_finder_team_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_threads(
        self,
        *,
        view: ViewGetV1FinderThreadsOrStr | None = None,
        filter_: FilterOrStr | None = None,
        inbox_id: str | None = None,
        owner_user_id: str | None = None,
        stage: StageOrStr | None = None,
        campaign_id: str | None = None,
        limit: str | None = None,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderThreadPage, GetV1FinderThreadsErrorBody]:
        """Your Mailroom's threads: the ones that need a reply first, then newest first. A **thread** is one email
        conversation with one person. Message bodies never come back over the API. A test key gets an empty list.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            view: ``replies`` (the default): every thread they've written on. ``needs_reply``: their message is the
                latest and it's interested or a question. ``snoozed``, or ``all`` for everything sent.
            filter_: One kind of reply
            inbox_id: One mailbox, from ``GET /settings``
            owner_user_id: A teammate's ``user_id`` from ``GET /team``, or ``unassigned``
            stage: Value sent with the request.
            campaign_id: Prefixed id (``fca_…``)
            limit: 1 to 100, default 25
            cursor: ``next_cursor`` from the previous page, with the same filters
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/threads"),
            query_params=[
                param[ViewGetV1FinderThreadsOrStr | None]("view", view),
                param[FilterOrStr | None]("filter", filter_),
                param[str | None]("inbox_id", inbox_id),
                param[str | None]("owner_user_id", owner_user_id),
                param[StageOrStr | None]("stage", stage),
                param[str | None]("campaign_id", campaign_id),
                param[str | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderThreadPage],
            error_mapper=get_v1_finder_threads_error_mapper,
            request_options=request_options,
        )

    async def get_v1_finder_threads_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FinderThreadDetail, GetV1FinderThreadsByIdErrorBody]:
        """One thread and its messages, oldest first: who wrote, what kind of reply it was and when. No message bodies:
        read those in the Mailroom.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            id_: Prefixed id (``fth_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/finder/threads/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderThreadDetail],
            error_mapper=get_v1_finder_threads_by_id_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_ask(
        self, body: FinderAskCreate | FinderAskCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FinderAsk, PostV1FinderAskErrorBody]:
        """Turn a sentence such as "UK bloggers who write about baby sleep and already work with my rivals" into the
        filters Discover has, and read the first matches. One model call on the cheap writer model, then a read. Free:
        it spends no credit and starts no search. It is a POST because the question is a body, not because it changes
        anything, so a read key may call it.

        ``understood`` is what the question set, and only that. ``not_understood`` is any part no filter can hold.
        ``matched`` counts every prospect that fits, ``prospects`` is the first ``limit`` of them, best fit first.

        When under 10 match and the question had a topic, ``search_for_the_gap`` names it: pass it to ``POST /searches``
        to look for more, which costs a search credit. Asking never does.

        Answers 404 ``feature_off`` while ask isn't switched on for the deployment, and 501 ``ask_unavailable`` when
        this deployment has no model key. A test key reads the sample prospects only.

        **Scope:** ``finder:read`` (or ``finder:write``)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/ask"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderAskCreate | FinderAskCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderAsk],
            error_mapper=post_v1_finder_ask_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_brands_by_id(
        self,
        id_: str,
        body: FinderBrandUpdate | FinderBrandUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderBrand, PostV1FinderBrandsByIdErrorBody]:
        """Each field sent replaces what is there; fields left out are unchanged. Summary, competitors and keywords
        reach the next weekly scan. Targeting re-scores the brand's prospects before this answers.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fbr_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/brands/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderBrandUpdate | FinderBrandUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderBrand],
            error_mapper=post_v1_finder_brands_by_id_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_campaigns(
        self,
        body: FinderCampaignCreate | FinderCampaignCreateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderCampaignDetail, PostV1FinderCampaignsErrorBody]:
        """A draft, with who's in checked straight away. Nothing sends: someone reviews and approves the emails, then
        starts it, in the app.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/campaigns"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderCampaignCreate | FinderCampaignCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderCampaignDetail],
            error_mapper=post_v1_finder_campaigns_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_campaigns_by_id_pause(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FinderCampaignDetail, PostV1FinderCampaignsByIdPauseErrorBody]:
        """Only a running campaign pauses. Nothing more sends until it resumes; everything sent is kept. Pausing a
        paused campaign changes nothing.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fca_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/campaigns/{id}/pause"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderCampaignDetail],
            error_mapper=post_v1_finder_campaigns_by_id_pause_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_campaigns_by_id_resume(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FinderCampaignDetail, PostV1FinderCampaignsByIdResumeErrorBody]:
        """Only a paused campaign resumes, and only when every check it passed at launch still passes (a 422
        ``preflight_failed`` names the first that doesn't). The next emails go in the next sending window. Resuming a
        running campaign changes nothing.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fca_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/campaigns/{id}/resume"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderCampaignDetail],
            error_mapper=post_v1_finder_campaigns_by_id_resume_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_campaigns_by_id_stop(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FinderCampaignDetail, PostV1FinderCampaignsByIdStopErrorBody]:
        """For good: nothing else sends from it. People never reached are cancelled; everything sent is kept. Stopping a
        stopped campaign changes nothing.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fca_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/campaigns/{id}/stop"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderCampaignDetail],
            error_mapper=post_v1_finder_campaigns_by_id_stop_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_deals(
        self, body: FinderDealCreate | FinderDealCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FinderDealDetail, PostV1FinderDealsErrorBody]:
        """A deal for a saved prospect, from the brand's default offer. Send ``terms`` to offer different ones straight
        away, as the next version. A prospect that already has a deal gets that deal back, with 200 instead of 201.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/deals"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderDealCreate | FinderDealCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderDealDetail],
            error_mapper=post_v1_finder_deals_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_deals_by_id(
        self,
        id_: str,
        body: FinderDealUpdate | FinderDealUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderDealDetail, PostV1FinderDealsByIdErrorBody]:
        """New ``terms`` are written as the next version; once the terms are agreed they can't change (409
        ``deal_frozen``). The verdict, their ask and your notes can always change. Marking terms agreed is done in the
        app.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fdl_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/deals/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderDealUpdate | FinderDealUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderDealDetail],
            error_mapper=post_v1_finder_deals_by_id_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_exclusions(
        self,
        body: FinderExclusionCreate | FinderExclusionCreateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderExclusionResult, PostV1FinderExclusionsErrorBody]:
        """Adds what is new; an entry already on the list is skipped, so sending the same file twice is safe.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/exclusions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderExclusionCreate | FinderExclusionCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderExclusionResult],
            error_mapper=post_v1_finder_exclusions_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_lists(
        self, body: FinderListCreate | FinderListCreateDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FinderList, PostV1FinderListsErrorBody]:
        """A list with the same name (any case) already on the brand is returned as it is, with 200 instead of 201.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/lists"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderListCreate | FinderListCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderList],
            error_mapper=post_v1_finder_lists_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_lists_by_id_members(
        self,
        id_: str,
        body: FinderListMembers | FinderListMembersDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderListMembersResult, PostV1FinderListsByIdMembersErrorBody]:
        """Puts saved prospects on the list (``on: true``, the default) or takes them off. Prospects that aren't saved,
        or belong to another brand, are skipped and not counted in ``changed``.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fls_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/lists/{id}/members"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderListMembers | FinderListMembersDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderListMembersResult],
            error_mapper=post_v1_finder_lists_by_id_members_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_pipeline_by_discovery_id_lane(
        self,
        discovery_id: str,
        body: FinderLanePlacement | FinderLanePlacementDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderLaneResult, PostV1FinderPipelineByDiscoveryIdLaneErrorBody]:
        """Moves a saved prospect into a lane of the stage it's in, or back to the stage's main column with ``lane_id:
        null``. To change stage too, send ``lane_id`` to the stage move instead.

        **Scope:** ``finder:write``

        Args:
            discovery_id: Prefixed id (``fdi_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/pipeline/{discovery_id}/lane"),
            path_params=[param[str]("discovery_id", discovery_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderLanePlacement | FinderLanePlacementDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderLaneResult],
            error_mapper=post_v1_finder_pipeline_by_discovery_id_lane_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_pipeline_by_discovery_id_stage(
        self,
        discovery_id: str,
        body: FinderStageChange | FinderStageChangeDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderStageResult, PostV1FinderPipelineByDiscoveryIdStageErrorBody]:
        """Moves a saved prospect to another stage, and into one of its lanes if you send ``lane_id``. ``declined`` and
        ``on_hold`` need a ``reason``. ``activated`` is never set by hand: agree the terms and add them to AffiliateRail
        in the app.

        **Scope:** ``finder:write``

        Args:
            discovery_id: Prefixed id (``fdi_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/pipeline/{discovery_id}/stage"),
            path_params=[param[str]("discovery_id", discovery_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderStageChange | FinderStageChangeDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderStageResult],
            error_mapper=post_v1_finder_pipeline_by_discovery_id_stage_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_prospects_by_id(
        self,
        id_: str,
        body: FinderProspectUpdate | FinderProspectUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderProspectDetail, PostV1FinderProspectsByIdErrorBody]:
        """The notes a team keeps on a prospect: who owns it, its tags, a new note, a follow-up date and the
        do-not-contact mark. Each field sent is written; fields left out are unchanged. ``note`` adds a note to the
        thread rather than replacing one. Stage changes go through the pipeline.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fdi_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/prospects/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderProspectUpdate | FinderProspectUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderProspectDetail],
            error_mapper=post_v1_finder_prospects_by_id_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_prospects_by_id_notes(
        self,
        id_: str,
        body: FinderNoteCreate | FinderNoteCreateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderNote, PostV1FinderProspectsByIdNotesErrorBody]:
        """Adds a note to the prospect's thread. The author is ``author_user_id`` when you send one, otherwise whoever
        made the key, or the account owner if they've left. Mentions aren't sent from the API: an @Name stays as text.

        Your team sees it in the app, and a ``note.added`` webhook goes out. With a test key, on a sample prospect, the
        note is written and the webhook goes to your test endpoints only.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fdi_…``)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/prospects/{id}/notes"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderNoteCreate | FinderNoteCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderNote],
            error_mapper=post_v1_finder_prospects_by_id_notes_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_prospects_by_id_reveal_email(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FinderRevealResult, PostV1FinderProspectsByIdRevealEmailErrorBody]:
        """Looks up the email address of one saved prospect. Spends one email credit, only when a usable address comes
        back: if nothing is found the credit is refunded in the same call, and ``refunded`` says so. A prospect already
        revealed costs nothing.

        Send an ``Idempotency-Key``: a retry with the same key answers the first result and never spends twice.

        A test key answers a sample address and spends nothing.

        **Scope:** ``finder:write``

        Args:
            id_: Prefixed id (``fdi_…``)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/prospects/{id}/reveal_email"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderRevealResult],
            error_mapper=post_v1_finder_prospects_by_id_reveal_email_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_prospects_hide(
        self,
        body: FinderProspectHide | FinderProspectHideDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderHideResult, PostV1FinderProspectsHideErrorBody]:
        """Not a fit. Soft, never a delete: the rows move to the ``hidden`` view and ``restore`` brings them back.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/prospects/hide"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderProspectHide | FinderProspectHideDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderHideResult],
            error_mapper=post_v1_finder_prospects_hide_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_prospects_restore(
        self,
        body: FinderProspectRestore | FinderProspectRestoreDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderRestoreResult, PostV1FinderProspectsRestoreErrorBody]:
        """**Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/prospects/restore"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderProspectRestore | FinderProspectRestoreDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderRestoreResult],
            error_mapper=post_v1_finder_prospects_restore_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_prospects_save(
        self,
        body: FinderProspectSave | FinderProspectSaveDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderSaveResult, PostV1FinderProspectsSaveErrorBody]:
        """Free: saving never spends a credit. Each newly saved prospect gets a deal from the brand's default offer;
        with no offer yet, ``needs_offer`` is true.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/prospects/save"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderProspectSave | FinderProspectSaveDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderSaveResult],
            error_mapper=post_v1_finder_prospects_save_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_searches(
        self,
        body: FinderSearchCreate | FinderSearchCreateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderSearch, PostV1FinderSearchesErrorBody]:
        """Spends one search credit and starts the search in the background. Poll ``GET /searches/{id}``, then read what
        it found with ``GET /prospects``. If the search can't start, the credit comes back straight away and the search
        answers ``failed`` with ``credit_refunded: true``.

        Send an ``Idempotency-Key``: a retry with the same key answers the first search and never spends twice.

        A test key answers a ``queued`` search that is stored nowhere and never runs. It spends nothing.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/searches"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderSearchCreate | FinderSearchCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderSearch],
            error_mapper=post_v1_finder_searches_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_searches_clone(
        self,
        body: FinderCloneSearchCreate | FinderCloneSearchCreateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderSearch, PostV1FinderSearchesCloneErrorBody]:
        """Clone your best affiliates, step two. Spends one search credit and looks for creators like the ones you send,
        on the profile you send. Leave ``profile`` out and the creators are read again first, free, as ``POST
        /searches/clone-profile`` would.

        Poll ``GET /searches/{id}`` like any search. If it can't start, the credit comes back straight away and the
        search answers ``failed`` with ``credit_refunded: true``. A profile with no topic, brand or hashtag is refused
        with ``profile_empty`` before anything is spent.

        Send an ``Idempotency-Key``: a retry with the same key answers the first search and never spends twice.

        A test key answers a ``queued`` search that is stored nowhere and never runs. It spends nothing.

        Answers 404 ``feature_off`` while clone search isn't switched on for the deployment.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/searches/clone"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderCloneSearchCreate | FinderCloneSearchCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderSearch],
            error_mapper=post_v1_finder_searches_clone_error_mapper,
            request_options=request_options,
        )

    async def post_v1_finder_searches_clone_profile(
        self,
        body: FinderCloneProfileCreate | FinderCloneProfileCreateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FinderCloneProfile, PostV1FinderSearchesCloneProfileErrorBody]:
        """Clone your best affiliates, step one. Send one to ten creators you already rate, as links or as your own
        prospects, and get back what they have in common: topics, audience, formats, brands they promote, size and
        hashtags. Free: no credit is spent.

        Check the profile, edit it if you like, and send it to ``POST /searches/clone``. If ``searchable`` is false the
        profile has nothing to search on, so add a topic, a brand or a hashtag first.

        A test key reads nobody. It parses the links like a live key and answers a profile with only the platforms
        filled in.

        Answers 404 ``feature_off`` while clone search isn't switched on for the deployment.

        **Scope:** ``finder:write``

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/finder/searches/clone-profile"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FinderCloneProfileCreate | FinderCloneProfileCreateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[FinderCloneProfile],
            error_mapper=post_v1_finder_searches_clone_profile_error_mapper,
            request_options=request_options,
        )
