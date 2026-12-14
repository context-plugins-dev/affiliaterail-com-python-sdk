<!-- Generated file — do not edit; regenerated with the SDK. -->

# RecruitAffiliatesAi — operations

Accessor: `client.recruit_affiliates_ai` · Source: `affiliaterail_com/apis/recruit_affiliates_ai.py` · 50 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.recruit_affiliates_ai.get_v1_finder_activity

- **Route**: `GET /v1/finder/activity`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_activity(*, brand_id: str | None = None, verb: str | None = None, actor: str | None = None, prospect_id: str | None = None, since: RFC3339DateTime | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `brand_id` — query · `verb` — query · `actor` — query · `prospect_id` — query · `since` — query · `limit` — query · `cursor` — query
- **Returns (parsed)**: `FinderActivityPage`
- **Returns (raw)**: `ApiResult[FinderActivityPage, GetV1FinderActivityErrorBody]`
- **Error**: `GetV1FinderActivityErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderActivityPage` | `affiliaterail_com/models/finder_activity_page.py` |
| `GetV1FinderActivityErrorBody` | `affiliaterail_com/errors/get_v1_finder_activity_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_brands

- **Route**: `GET /v1/finder/brands`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_brands(*, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `cursor` — query
- **Returns (parsed)**: `FinderBrandPage`
- **Returns (raw)**: `ApiResult[FinderBrandPage, GetV1FinderBrandsErrorBody]`
- **Error**: `GetV1FinderBrandsErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderBrandPage` | `affiliaterail_com/models/finder_brand_page.py` |
| `GetV1FinderBrandsErrorBody` | `affiliaterail_com/errors/get_v1_finder_brands_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_brands_by_id

- **Route**: `GET /v1/finder/brands/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_brands_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `FinderBrandDetail`
- **Returns (raw)**: `ApiResult[FinderBrandDetail, GetV1FinderBrandsByIdErrorBody]`
- **Error**: `GetV1FinderBrandsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderBrandDetail` | `affiliaterail_com/models/finder_brand_detail.py` |
| `GetV1FinderBrandsByIdErrorBody` | `affiliaterail_com/errors/get_v1_finder_brands_by_id_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_campaigns

- **Route**: `GET /v1/finder/campaigns`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_campaigns(*, brand_id: str | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `brand_id` — query · `limit` — query · `cursor` — query
- **Returns (parsed)**: `FinderCampaignPage`
- **Returns (raw)**: `ApiResult[FinderCampaignPage, GetV1FinderCampaignsErrorBody]`
- **Error**: `GetV1FinderCampaignsErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderCampaignPage` | `affiliaterail_com/models/finder_campaign_page.py` |
| `GetV1FinderCampaignsErrorBody` | `affiliaterail_com/errors/get_v1_finder_campaigns_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_campaigns_by_id

- **Route**: `GET /v1/finder/campaigns/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_campaigns_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `FinderCampaignDetail`
- **Returns (raw)**: `ApiResult[FinderCampaignDetail, GetV1FinderCampaignsByIdErrorBody]`
- **Error**: `GetV1FinderCampaignsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderCampaignDetail` | `affiliaterail_com/models/finder_campaign_detail.py` |
| `GetV1FinderCampaignsByIdErrorBody` | `affiliaterail_com/errors/get_v1_finder_campaigns_by_id_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_credits

- **Route**: `GET /v1/finder/credits`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_credits(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `FinderCredits`
- **Returns (raw)**: `ApiResult[FinderCredits, GetV1FinderCreditsErrorBody]`
- **Error**: `GetV1FinderCreditsErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderCredits` | `affiliaterail_com/models/finder_credits.py` |
| `GetV1FinderCreditsErrorBody` | `affiliaterail_com/errors/get_v1_finder_credits_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_credits_ledger

- **Route**: `GET /v1/finder/credits/ledger`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_credits_ledger(*, kind: KindSearchOrStr | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `kind` — query · `limit` — query · `cursor` — query
- **Returns (parsed)**: `FinderCreditEntryPage`
- **Returns (raw)**: `ApiResult[FinderCreditEntryPage, GetV1FinderCreditsLedgerErrorBody]`
- **Error**: `GetV1FinderCreditsLedgerErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KindSearchOrStr` | `affiliaterail_com/models/enums/kind_search.py` |
| `FinderCreditEntryPage` | `affiliaterail_com/models/finder_credit_entry_page.py` |
| `GetV1FinderCreditsLedgerErrorBody` | `affiliaterail_com/errors/get_v1_finder_credits_ledger_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_deals

- **Route**: `GET /v1/finder/deals`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_deals(*, brand_id: str | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `brand_id` — query · `limit` — query · `cursor` — query
- **Returns (parsed)**: `FinderDealPage`
- **Returns (raw)**: `ApiResult[FinderDealPage, GetV1FinderDealsErrorBody]`
- **Error**: `GetV1FinderDealsErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderDealPage` | `affiliaterail_com/models/finder_deal_page.py` |
| `GetV1FinderDealsErrorBody` | `affiliaterail_com/errors/get_v1_finder_deals_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_deals_by_id

- **Route**: `GET /v1/finder/deals/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_deals_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `FinderDealDetail`
- **Returns (raw)**: `ApiResult[FinderDealDetail, GetV1FinderDealsByIdErrorBody]`
- **Error**: `GetV1FinderDealsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderDealDetail` | `affiliaterail_com/models/finder_deal_detail.py` |
| `GetV1FinderDealsByIdErrorBody` | `affiliaterail_com/errors/get_v1_finder_deals_by_id_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_exclusions

- **Route**: `GET /v1/finder/exclusions`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_exclusions(*, brand_id: str | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `brand_id` — query · `limit` — query · `cursor` — query
- **Returns (parsed)**: `FinderExclusionPage`
- **Returns (raw)**: `ApiResult[FinderExclusionPage, GetV1FinderExclusionsErrorBody]`
- **Error**: `GetV1FinderExclusionsErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderExclusionPage` | `affiliaterail_com/models/finder_exclusion_page.py` |
| `GetV1FinderExclusionsErrorBody` | `affiliaterail_com/errors/get_v1_finder_exclusions_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_lanes

- **Route**: `GET /v1/finder/lanes`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_lanes(*, brand_id: str | None = None, stage: StageGetV1FinderLanesOrStr | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `brand_id` — query · `stage` — query · `limit` — query · `cursor` — query
- **Returns (parsed)**: `FinderLanePage`
- **Returns (raw)**: `ApiResult[FinderLanePage, GetV1FinderLanesErrorBody]`
- **Error**: `GetV1FinderLanesErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StageGetV1FinderLanesOrStr` | `affiliaterail_com/models/enums/stage_get_v1_finder_lanes.py` |
| `FinderLanePage` | `affiliaterail_com/models/finder_lane_page.py` |
| `GetV1FinderLanesErrorBody` | `affiliaterail_com/errors/get_v1_finder_lanes_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_lists

- **Route**: `GET /v1/finder/lists`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_lists(*, brand_id: str | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `brand_id` — query · `limit` — query · `cursor` — query
- **Returns (parsed)**: `FinderListPage`
- **Returns (raw)**: `ApiResult[FinderListPage, GetV1FinderListsErrorBody]`
- **Error**: `GetV1FinderListsErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderListPage` | `affiliaterail_com/models/finder_list_page.py` |
| `GetV1FinderListsErrorBody` | `affiliaterail_com/errors/get_v1_finder_lists_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_notifications

- **Route**: `GET /v1/finder/notifications`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_notifications(*, user_id: str | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `user_id` — query · `limit` — query · `cursor` — query
- **Returns (parsed)**: `FinderNotificationPage`
- **Returns (raw)**: `ApiResult[FinderNotificationPage, GetV1FinderNotificationsErrorBody]`
- **Error**: `GetV1FinderNotificationsErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderNotificationPage` | `affiliaterail_com/models/finder_notification_page.py` |
| `GetV1FinderNotificationsErrorBody` | `affiliaterail_com/errors/get_v1_finder_notifications_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_pipeline

- **Route**: `GET /v1/finder/pipeline`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_pipeline(*, brand_id: str | None = None, channel: ChannelOrStr | None = None, country: str | None = None, assignee: str | None = None, list_id: str | None = None, tag: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `brand_id` — query · `channel` — query · `country` — query · `assignee` — query · `list_id` — query · `tag` — query
- **Returns (parsed)**: `FinderPipeline`
- **Returns (raw)**: `ApiResult[FinderPipeline, GetV1FinderPipelineErrorBody]`
- **Error**: `GetV1FinderPipelineErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ChannelOrStr` | `affiliaterail_com/models/enums/channel.py` |
| `FinderPipeline` | `affiliaterail_com/models/finder_pipeline.py` |
| `GetV1FinderPipelineErrorBody` | `affiliaterail_com/errors/get_v1_finder_pipeline_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_prospects

- **Route**: `GET /v1/finder/prospects`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_prospects(*, brand_id: str | None = None, view: ViewOrStr | None = None, channel: ChannelOrStr | None = None, fit: FitOrStr | None = None, search: str | None = None, country: str | None = None, language: str | None = None, competitor: str | None = None, stage: StageOrStr | None = None, has_email: HasEmailOrStr | None = None, assignee: str | None = None, list_id: str | None = None, sort: SortOrStr | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `brand_id` — query · `view` — query · `channel` — query · `fit` — query · `search` — query · `country` — query · `language` — query · `competitor` — query · `stage` — query · `has_email` — query · `assignee` — query · `list_id` — query · `sort` — query · `limit` — query · `cursor` — query
- **Returns (parsed)**: `FinderProspectPage`
- **Returns (raw)**: `ApiResult[FinderProspectPage, GetV1FinderProspectsErrorBody]`
- **Error**: `GetV1FinderProspectsErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ViewOrStr` | `affiliaterail_com/models/enums/view.py` |
| `ChannelOrStr` | `affiliaterail_com/models/enums/channel.py` |
| `FitOrStr` | `affiliaterail_com/models/enums/fit.py` |
| `StageOrStr` | `affiliaterail_com/models/enums/stage.py` |
| `HasEmailOrStr` | `affiliaterail_com/models/enums/has_email.py` |
| `SortOrStr` | `affiliaterail_com/models/enums/sort.py` |
| `FinderProspectPage` | `affiliaterail_com/models/finder_prospect_page.py` |
| `GetV1FinderProspectsErrorBody` | `affiliaterail_com/errors/get_v1_finder_prospects_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_prospects_by_id

- **Route**: `GET /v1/finder/prospects/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_prospects_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `FinderProspectDetail`
- **Returns (raw)**: `ApiResult[FinderProspectDetail, GetV1FinderProspectsByIdErrorBody]`
- **Error**: `GetV1FinderProspectsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderProspectDetail` | `affiliaterail_com/models/finder_prospect_detail.py` |
| `GetV1FinderProspectsByIdErrorBody` | `affiliaterail_com/errors/get_v1_finder_prospects_by_id_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_prospects_by_id_activity

- **Route**: `GET /v1/finder/prospects/{id}/activity`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_prospects_by_id_activity(id_: str, *, verb: str | None = None, since: RFC3339DateTime | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `verb` — query · `since` — query · `limit` — query · `cursor` — query
- **Returns (parsed)**: `FinderActivityPage`
- **Returns (raw)**: `ApiResult[FinderActivityPage, GetV1FinderProspectsByIdActivityErrorBody]`
- **Error**: `GetV1FinderProspectsByIdActivityErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderActivityPage` | `affiliaterail_com/models/finder_activity_page.py` |
| `GetV1FinderProspectsByIdActivityErrorBody` | `affiliaterail_com/errors/get_v1_finder_prospects_by_id_activity_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_prospects_by_id_notes

- **Route**: `GET /v1/finder/prospects/{id}/notes`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_prospects_by_id_notes(id_: str, *, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `limit` — query · `cursor` — query
- **Returns (parsed)**: `FinderNotePage`
- **Returns (raw)**: `ApiResult[FinderNotePage, GetV1FinderProspectsByIdNotesErrorBody]`
- **Error**: `GetV1FinderProspectsByIdNotesErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderNotePage` | `affiliaterail_com/models/finder_note_page.py` |
| `GetV1FinderProspectsByIdNotesErrorBody` | `affiliaterail_com/errors/get_v1_finder_prospects_by_id_notes_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_requests

- **Route**: `GET /v1/finder/requests`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_requests(*, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `cursor` — query
- **Returns (parsed)**: `FinderRequestPage`
- **Returns (raw)**: `ApiResult[FinderRequestPage, GetV1FinderRequestsErrorBody]`
- **Error**: `GetV1FinderRequestsErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderRequestPage` | `affiliaterail_com/models/finder_request_page.py` |
| `GetV1FinderRequestsErrorBody` | `affiliaterail_com/errors/get_v1_finder_requests_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_saved

- **Route**: `GET /v1/finder/saved`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_saved(*, brand_id: str | None = None, view: ViewGetV1FinderSavedOrStr | None = None, channel: ChannelOrStr | None = None, fit: FitOrStr | None = None, search: str | None = None, country: str | None = None, language: str | None = None, competitor: str | None = None, stage: StageOrStr | None = None, has_email: HasEmailOrStr | None = None, assignee: str | None = None, list_id: str | None = None, sort: SortOrStr | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `brand_id` — query · `view` — query · `channel` — query · `fit` — query · `search` — query · `country` — query · `language` — query · `competitor` — query · `stage` — query · `has_email` — query · `assignee` — query · `list_id` — query · `sort` — query · `limit` — query · `cursor` — query
- **Returns (parsed)**: `FinderSavedProspectPage`
- **Returns (raw)**: `ApiResult[FinderSavedProspectPage, GetV1FinderSavedErrorBody]`
- **Error**: `GetV1FinderSavedErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ViewGetV1FinderSavedOrStr` | `affiliaterail_com/models/enums/view_get_v1_finder_saved.py` |
| `ChannelOrStr` | `affiliaterail_com/models/enums/channel.py` |
| `FitOrStr` | `affiliaterail_com/models/enums/fit.py` |
| `StageOrStr` | `affiliaterail_com/models/enums/stage.py` |
| `HasEmailOrStr` | `affiliaterail_com/models/enums/has_email.py` |
| `SortOrStr` | `affiliaterail_com/models/enums/sort.py` |
| `FinderSavedProspectPage` | `affiliaterail_com/models/finder_saved_prospect_page.py` |
| `GetV1FinderSavedErrorBody` | `affiliaterail_com/errors/get_v1_finder_saved_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_searches

- **Route**: `GET /v1/finder/searches`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_searches(*, brand_id: str | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `brand_id` — query · `limit` — query · `cursor` — query
- **Returns (parsed)**: `FinderSearchPage`
- **Returns (raw)**: `ApiResult[FinderSearchPage, GetV1FinderSearchesErrorBody]`
- **Error**: `GetV1FinderSearchesErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderSearchPage` | `affiliaterail_com/models/finder_search_page.py` |
| `GetV1FinderSearchesErrorBody` | `affiliaterail_com/errors/get_v1_finder_searches_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_searches_by_id

- **Route**: `GET /v1/finder/searches/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_searches_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `FinderSearch`
- **Returns (raw)**: `ApiResult[FinderSearch, GetV1FinderSearchesByIdErrorBody]`
- **Error**: `GetV1FinderSearchesByIdErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderSearch` | `affiliaterail_com/models/finder_search.py` |
| `GetV1FinderSearchesByIdErrorBody` | `affiliaterail_com/errors/get_v1_finder_searches_by_id_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_segments

- **Route**: `GET /v1/finder/segments`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_segments(*, brand_id: str | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `brand_id` — query · `limit` — query · `cursor` — query
- **Returns (parsed)**: `FinderSegmentPage`
- **Returns (raw)**: `ApiResult[FinderSegmentPage, GetV1FinderSegmentsErrorBody]`
- **Error**: `GetV1FinderSegmentsErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderSegmentPage` | `affiliaterail_com/models/finder_segment_page.py` |
| `GetV1FinderSegmentsErrorBody` | `affiliaterail_com/errors/get_v1_finder_segments_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_segments_by_id_members

- **Route**: `GET /v1/finder/segments/{id}/members`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_segments_by_id_members(id_: str, *, sort: SortOrStr | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `sort` — query · `limit` — query · `cursor` — query
- **Returns (parsed)**: `FinderProspectPage`
- **Returns (raw)**: `ApiResult[FinderProspectPage, GetV1FinderSegmentsByIdMembersErrorBody]`
- **Error**: `GetV1FinderSegmentsByIdMembersErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortOrStr` | `affiliaterail_com/models/enums/sort.py` |
| `FinderProspectPage` | `affiliaterail_com/models/finder_prospect_page.py` |
| `GetV1FinderSegmentsByIdMembersErrorBody` | `affiliaterail_com/errors/get_v1_finder_segments_by_id_members_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_settings

- **Route**: `GET /v1/finder/settings`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_settings(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `FinderSettings`
- **Returns (raw)**: `ApiResult[FinderSettings, GetV1FinderSettingsErrorBody]`
- **Error**: `GetV1FinderSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderSettings` | `affiliaterail_com/models/finder_settings.py` |
| `GetV1FinderSettingsErrorBody` | `affiliaterail_com/errors/get_v1_finder_settings_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_team

- **Route**: `GET /v1/finder/team`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_team(*, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `cursor` — query
- **Returns (parsed)**: `FinderTeamMemberPage`
- **Returns (raw)**: `ApiResult[FinderTeamMemberPage, GetV1FinderTeamErrorBody]`
- **Error**: `GetV1FinderTeamErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderTeamMemberPage` | `affiliaterail_com/models/finder_team_member_page.py` |
| `GetV1FinderTeamErrorBody` | `affiliaterail_com/errors/get_v1_finder_team_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_threads

- **Route**: `GET /v1/finder/threads`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_threads(*, view: ViewGetV1FinderThreadsOrStr | None = None, filter_: FilterOrStr | None = None, inbox_id: str | None = None, owner_user_id: str | None = None, stage: StageOrStr | None = None, campaign_id: str | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `view` — query · `filter_` — query `filter` · `inbox_id` — query · `owner_user_id` — query · `stage` — query · `campaign_id` — query · `limit` — query · `cursor` — query
- **Returns (parsed)**: `FinderThreadPage`
- **Returns (raw)**: `ApiResult[FinderThreadPage, GetV1FinderThreadsErrorBody]`
- **Error**: `GetV1FinderThreadsErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ViewGetV1FinderThreadsOrStr` | `affiliaterail_com/models/enums/view_get_v1_finder_threads.py` |
| `FilterOrStr` | `affiliaterail_com/models/enums/filter.py` |
| `StageOrStr` | `affiliaterail_com/models/enums/stage.py` |
| `FinderThreadPage` | `affiliaterail_com/models/finder_thread_page.py` |
| `GetV1FinderThreadsErrorBody` | `affiliaterail_com/errors/get_v1_finder_threads_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.get_v1_finder_threads_by_id

- **Route**: `GET /v1/finder/threads/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_threads_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `FinderThreadDetail`
- **Returns (raw)**: `ApiResult[FinderThreadDetail, GetV1FinderThreadsByIdErrorBody]`
- **Error**: `GetV1FinderThreadsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderThreadDetail` | `affiliaterail_com/models/finder_thread_detail.py` |
| `GetV1FinderThreadsByIdErrorBody` | `affiliaterail_com/errors/get_v1_finder_threads_by_id_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.post_v1_finder_ask

- **Route**: `POST /v1/finder/ask`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_ask(body: FinderAskCreate | FinderAskCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `FinderAsk`
- **Returns (raw)**: `ApiResult[FinderAsk, PostV1FinderAskErrorBody]`
- **Error**: `PostV1FinderAskErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderAskCreate` | `affiliaterail_com/models/finder_ask_create.py` |
| `FinderAskCreateDict` | `affiliaterail_com/models/finder_ask_create.py` |
| `FinderAsk` | `affiliaterail_com/models/finder_ask.py` |
| `PostV1FinderAskErrorBody` | `affiliaterail_com/errors/post_v1_finder_ask_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.post_v1_finder_brands_by_id

- **Route**: `POST /v1/finder/brands/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_brands_by_id(id_: str, body: FinderBrandUpdate | FinderBrandUpdateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `FinderBrand`
- **Returns (raw)**: `ApiResult[FinderBrand, PostV1FinderBrandsByIdErrorBody]`
- **Error**: `PostV1FinderBrandsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderBrandUpdate` | `affiliaterail_com/models/finder_brand_update.py` |
| `FinderBrandUpdateDict` | `affiliaterail_com/models/finder_brand_update.py` |
| `FinderBrand` | `affiliaterail_com/models/finder_brand.py` |
| `PostV1FinderBrandsByIdErrorBody` | `affiliaterail_com/errors/post_v1_finder_brands_by_id_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.post_v1_finder_campaigns

- **Route**: `POST /v1/finder/campaigns`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_campaigns(body: FinderCampaignCreate | FinderCampaignCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `FinderCampaignDetail`
- **Returns (raw)**: `ApiResult[FinderCampaignDetail, PostV1FinderCampaignsErrorBody]`
- **Error**: `PostV1FinderCampaignsErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderCampaignCreate` | `affiliaterail_com/models/finder_campaign_create.py` |
| `FinderCampaignCreateDict` | `affiliaterail_com/models/finder_campaign_create.py` |
| `FinderCampaignDetail` | `affiliaterail_com/models/finder_campaign_detail.py` |
| `PostV1FinderCampaignsErrorBody` | `affiliaterail_com/errors/post_v1_finder_campaigns_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.post_v1_finder_campaigns_by_id_pause

- **Route**: `POST /v1/finder/campaigns/{id}/pause`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_campaigns_by_id_pause(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `FinderCampaignDetail`
- **Returns (raw)**: `ApiResult[FinderCampaignDetail, PostV1FinderCampaignsByIdPauseErrorBody]`
- **Error**: `PostV1FinderCampaignsByIdPauseErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderCampaignDetail` | `affiliaterail_com/models/finder_campaign_detail.py` |
| `PostV1FinderCampaignsByIdPauseErrorBody` | `affiliaterail_com/errors/post_v1_finder_campaigns_by_id_pause_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.post_v1_finder_campaigns_by_id_resume

- **Route**: `POST /v1/finder/campaigns/{id}/resume`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_campaigns_by_id_resume(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `FinderCampaignDetail`
- **Returns (raw)**: `ApiResult[FinderCampaignDetail, PostV1FinderCampaignsByIdResumeErrorBody]`
- **Error**: `PostV1FinderCampaignsByIdResumeErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderCampaignDetail` | `affiliaterail_com/models/finder_campaign_detail.py` |
| `PostV1FinderCampaignsByIdResumeErrorBody` | `affiliaterail_com/errors/post_v1_finder_campaigns_by_id_resume_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.post_v1_finder_campaigns_by_id_stop

- **Route**: `POST /v1/finder/campaigns/{id}/stop`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_campaigns_by_id_stop(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `FinderCampaignDetail`
- **Returns (raw)**: `ApiResult[FinderCampaignDetail, PostV1FinderCampaignsByIdStopErrorBody]`
- **Error**: `PostV1FinderCampaignsByIdStopErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderCampaignDetail` | `affiliaterail_com/models/finder_campaign_detail.py` |
| `PostV1FinderCampaignsByIdStopErrorBody` | `affiliaterail_com/errors/post_v1_finder_campaigns_by_id_stop_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.post_v1_finder_deals

- **Route**: `POST /v1/finder/deals`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_deals(body: FinderDealCreate | FinderDealCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `FinderDealDetail`
- **Returns (raw)**: `ApiResult[FinderDealDetail, PostV1FinderDealsErrorBody]`
- **Error**: `PostV1FinderDealsErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderDealCreate` | `affiliaterail_com/models/finder_deal_create.py` |
| `FinderDealCreateDict` | `affiliaterail_com/models/finder_deal_create.py` |
| `FinderDealDetail` | `affiliaterail_com/models/finder_deal_detail.py` |
| `PostV1FinderDealsErrorBody` | `affiliaterail_com/errors/post_v1_finder_deals_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.post_v1_finder_deals_by_id

- **Route**: `POST /v1/finder/deals/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_deals_by_id(id_: str, body: FinderDealUpdate | FinderDealUpdateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `FinderDealDetail`
- **Returns (raw)**: `ApiResult[FinderDealDetail, PostV1FinderDealsByIdErrorBody]`
- **Error**: `PostV1FinderDealsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderDealUpdate` | `affiliaterail_com/models/finder_deal_update.py` |
| `FinderDealUpdateDict` | `affiliaterail_com/models/finder_deal_update.py` |
| `FinderDealDetail` | `affiliaterail_com/models/finder_deal_detail.py` |
| `PostV1FinderDealsByIdErrorBody` | `affiliaterail_com/errors/post_v1_finder_deals_by_id_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.post_v1_finder_exclusions

- **Route**: `POST /v1/finder/exclusions`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_exclusions(body: FinderExclusionCreate | FinderExclusionCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `FinderExclusionResult`
- **Returns (raw)**: `ApiResult[FinderExclusionResult, PostV1FinderExclusionsErrorBody]`
- **Error**: `PostV1FinderExclusionsErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderExclusionCreate` | `affiliaterail_com/models/finder_exclusion_create.py` |
| `FinderExclusionCreateDict` | `affiliaterail_com/models/finder_exclusion_create.py` |
| `FinderExclusionResult` | `affiliaterail_com/models/finder_exclusion_result.py` |
| `PostV1FinderExclusionsErrorBody` | `affiliaterail_com/errors/post_v1_finder_exclusions_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.post_v1_finder_lists

- **Route**: `POST /v1/finder/lists`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_lists(body: FinderListCreate | FinderListCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `FinderList`
- **Returns (raw)**: `ApiResult[FinderList, PostV1FinderListsErrorBody]`
- **Error**: `PostV1FinderListsErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderListCreate` | `affiliaterail_com/models/finder_list_create.py` |
| `FinderListCreateDict` | `affiliaterail_com/models/finder_list_create.py` |
| `FinderList` | `affiliaterail_com/models/finder_list.py` |
| `PostV1FinderListsErrorBody` | `affiliaterail_com/errors/post_v1_finder_lists_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.post_v1_finder_lists_by_id_members

- **Route**: `POST /v1/finder/lists/{id}/members`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_lists_by_id_members(id_: str, body: FinderListMembers | FinderListMembersDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `FinderListMembersResult`
- **Returns (raw)**: `ApiResult[FinderListMembersResult, PostV1FinderListsByIdMembersErrorBody]`
- **Error**: `PostV1FinderListsByIdMembersErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderListMembers` | `affiliaterail_com/models/finder_list_members.py` |
| `FinderListMembersDict` | `affiliaterail_com/models/finder_list_members.py` |
| `FinderListMembersResult` | `affiliaterail_com/models/finder_list_members_result.py` |
| `PostV1FinderListsByIdMembersErrorBody` | `affiliaterail_com/errors/post_v1_finder_lists_by_id_members_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.post_v1_finder_pipeline_by_discovery_id_lane

- **Route**: `POST /v1/finder/pipeline/{discovery_id}/lane`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_pipeline_by_discovery_id_lane(discovery_id: str, body: FinderLanePlacement | FinderLanePlacementDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `discovery_id`, `body`
- **Params**: `discovery_id` — path · `body` — JSON body
- **Returns (parsed)**: `FinderLaneResult`
- **Returns (raw)**: `ApiResult[FinderLaneResult, PostV1FinderPipelineByDiscoveryIdLaneErrorBody]`
- **Error**: `PostV1FinderPipelineByDiscoveryIdLaneErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderLanePlacement` | `affiliaterail_com/models/finder_lane_placement.py` |
| `FinderLanePlacementDict` | `affiliaterail_com/models/finder_lane_placement.py` |
| `FinderLaneResult` | `affiliaterail_com/models/finder_lane_result.py` |
| `PostV1FinderPipelineByDiscoveryIdLaneErrorBody` | `affiliaterail_com/errors/post_v1_finder_pipeline_by_discovery_id_lane_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.post_v1_finder_pipeline_by_discovery_id_stage

- **Route**: `POST /v1/finder/pipeline/{discovery_id}/stage`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_pipeline_by_discovery_id_stage(discovery_id: str, body: FinderStageChange | FinderStageChangeDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `discovery_id`, `body`
- **Params**: `discovery_id` — path · `body` — JSON body
- **Returns (parsed)**: `FinderStageResult`
- **Returns (raw)**: `ApiResult[FinderStageResult, PostV1FinderPipelineByDiscoveryIdStageErrorBody]`
- **Error**: `PostV1FinderPipelineByDiscoveryIdStageErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderStageChange` | `affiliaterail_com/models/finder_stage_change.py` |
| `FinderStageChangeDict` | `affiliaterail_com/models/finder_stage_change.py` |
| `FinderStageResult` | `affiliaterail_com/models/finder_stage_result.py` |
| `PostV1FinderPipelineByDiscoveryIdStageErrorBody` | `affiliaterail_com/errors/post_v1_finder_pipeline_by_discovery_id_stage_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.post_v1_finder_prospects_by_id

- **Route**: `POST /v1/finder/prospects/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_prospects_by_id(id_: str, body: FinderProspectUpdate | FinderProspectUpdateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `FinderProspectDetail`
- **Returns (raw)**: `ApiResult[FinderProspectDetail, PostV1FinderProspectsByIdErrorBody]`
- **Error**: `PostV1FinderProspectsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderProspectUpdate` | `affiliaterail_com/models/finder_prospect_update.py` |
| `FinderProspectUpdateDict` | `affiliaterail_com/models/finder_prospect_update.py` |
| `FinderProspectDetail` | `affiliaterail_com/models/finder_prospect_detail.py` |
| `PostV1FinderProspectsByIdErrorBody` | `affiliaterail_com/errors/post_v1_finder_prospects_by_id_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.post_v1_finder_prospects_by_id_notes

- **Route**: `POST /v1/finder/prospects/{id}/notes`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_prospects_by_id_notes(id_: str, body: FinderNoteCreate | FinderNoteCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `FinderNote`
- **Returns (raw)**: `ApiResult[FinderNote, PostV1FinderProspectsByIdNotesErrorBody]`
- **Error**: `PostV1FinderProspectsByIdNotesErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderNoteCreate` | `affiliaterail_com/models/finder_note_create.py` |
| `FinderNoteCreateDict` | `affiliaterail_com/models/finder_note_create.py` |
| `FinderNote` | `affiliaterail_com/models/finder_note.py` |
| `PostV1FinderProspectsByIdNotesErrorBody` | `affiliaterail_com/errors/post_v1_finder_prospects_by_id_notes_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.post_v1_finder_prospects_by_id_reveal_email

- **Route**: `POST /v1/finder/prospects/{id}/reveal_email`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_prospects_by_id_reveal_email(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `FinderRevealResult`
- **Returns (raw)**: `ApiResult[FinderRevealResult, PostV1FinderProspectsByIdRevealEmailErrorBody]`
- **Error**: `PostV1FinderProspectsByIdRevealEmailErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderRevealResult` | `affiliaterail_com/models/finder_reveal_result.py` |
| `PostV1FinderProspectsByIdRevealEmailErrorBody` | `affiliaterail_com/errors/post_v1_finder_prospects_by_id_reveal_email_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.post_v1_finder_prospects_hide

- **Route**: `POST /v1/finder/prospects/hide`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_prospects_hide(body: FinderProspectHide | FinderProspectHideDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `FinderHideResult`
- **Returns (raw)**: `ApiResult[FinderHideResult, PostV1FinderProspectsHideErrorBody]`
- **Error**: `PostV1FinderProspectsHideErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderProspectHide` | `affiliaterail_com/models/finder_prospect_hide.py` |
| `FinderProspectHideDict` | `affiliaterail_com/models/finder_prospect_hide.py` |
| `FinderHideResult` | `affiliaterail_com/models/finder_hide_result.py` |
| `PostV1FinderProspectsHideErrorBody` | `affiliaterail_com/errors/post_v1_finder_prospects_hide_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.post_v1_finder_prospects_restore

- **Route**: `POST /v1/finder/prospects/restore`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_prospects_restore(body: FinderProspectRestore | FinderProspectRestoreDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `FinderRestoreResult`
- **Returns (raw)**: `ApiResult[FinderRestoreResult, PostV1FinderProspectsRestoreErrorBody]`
- **Error**: `PostV1FinderProspectsRestoreErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderProspectRestore` | `affiliaterail_com/models/finder_prospect_restore.py` |
| `FinderProspectRestoreDict` | `affiliaterail_com/models/finder_prospect_restore.py` |
| `FinderRestoreResult` | `affiliaterail_com/models/finder_restore_result.py` |
| `PostV1FinderProspectsRestoreErrorBody` | `affiliaterail_com/errors/post_v1_finder_prospects_restore_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.post_v1_finder_prospects_save

- **Route**: `POST /v1/finder/prospects/save`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_prospects_save(body: FinderProspectSave | FinderProspectSaveDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `FinderSaveResult`
- **Returns (raw)**: `ApiResult[FinderSaveResult, PostV1FinderProspectsSaveErrorBody]`
- **Error**: `PostV1FinderProspectsSaveErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderProspectSave` | `affiliaterail_com/models/finder_prospect_save.py` |
| `FinderProspectSaveDict` | `affiliaterail_com/models/finder_prospect_save.py` |
| `FinderSaveResult` | `affiliaterail_com/models/finder_save_result.py` |
| `PostV1FinderProspectsSaveErrorBody` | `affiliaterail_com/errors/post_v1_finder_prospects_save_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.post_v1_finder_searches

- **Route**: `POST /v1/finder/searches`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_searches(body: FinderSearchCreate | FinderSearchCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `FinderSearch`
- **Returns (raw)**: `ApiResult[FinderSearch, PostV1FinderSearchesErrorBody]`
- **Error**: `PostV1FinderSearchesErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderSearchCreate` | `affiliaterail_com/models/finder_search_create.py` |
| `FinderSearchCreateDict` | `affiliaterail_com/models/finder_search_create.py` |
| `FinderSearch` | `affiliaterail_com/models/finder_search.py` |
| `PostV1FinderSearchesErrorBody` | `affiliaterail_com/errors/post_v1_finder_searches_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.post_v1_finder_searches_clone

- **Route**: `POST /v1/finder/searches/clone`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_searches_clone(body: FinderCloneSearchCreate | FinderCloneSearchCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `FinderSearch`
- **Returns (raw)**: `ApiResult[FinderSearch, PostV1FinderSearchesCloneErrorBody]`
- **Error**: `PostV1FinderSearchesCloneErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderCloneSearchCreate` | `affiliaterail_com/models/finder_clone_search_create.py` |
| `FinderCloneSearchCreateDict` | `affiliaterail_com/models/finder_clone_search_create.py` |
| `FinderSearch` | `affiliaterail_com/models/finder_search.py` |
| `PostV1FinderSearchesCloneErrorBody` | `affiliaterail_com/errors/post_v1_finder_searches_clone_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_ai.post_v1_finder_searches_clone_profile

- **Route**: `POST /v1/finder/searches/clone-profile`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_searches_clone_profile(body: FinderCloneProfileCreate | FinderCloneProfileCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `FinderCloneProfile`
- **Returns (raw)**: `ApiResult[FinderCloneProfile, PostV1FinderSearchesCloneProfileErrorBody]`
- **Error**: `PostV1FinderSearchesCloneProfileErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderCloneProfileCreate` | `affiliaterail_com/models/finder_clone_profile_create.py` |
| `FinderCloneProfileCreateDict` | `affiliaterail_com/models/finder_clone_profile_create.py` |
| `FinderCloneProfile` | `affiliaterail_com/models/finder_clone_profile.py` |
| `PostV1FinderSearchesCloneProfileErrorBody` | `affiliaterail_com/errors/post_v1_finder_searches_clone_profile_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

