<!-- Generated file — do not edit; regenerated with the SDK. -->

# Messaging — operations

Accessor: `client.messaging` · Source: `affiliaterail_com/apis/messaging.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.messaging.get_v1_campaigns

- **Route**: `GET /v1/campaigns`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_campaigns(program_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `program_id`
- **Params**: `program_id` — query
- **Returns (parsed)**: `CampaignList`
- **Returns (raw)**: `ApiResult[CampaignList, GetV1CampaignsErrorBody]`
- **Error**: `GetV1CampaignsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CampaignList` | `affiliaterail_com/models/campaign_list.py` |
| `GetV1CampaignsErrorBody` | `affiliaterail_com/errors/get_v1_campaigns_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.messaging.get_v1_campaigns_by_id

- **Route**: `GET /v1/campaigns/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_campaigns_by_id(id_: str, program_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `program_id`
- **Params**: `id_` — path `id` · `program_id` — query
- **Returns (parsed)**: `Campaign`
- **Returns (raw)**: `ApiResult[Campaign, GetV1CampaignsByIdErrorBody]`
- **Error**: `GetV1CampaignsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Campaign` | `affiliaterail_com/models/campaign.py` |
| `GetV1CampaignsByIdErrorBody` | `affiliaterail_com/errors/get_v1_campaigns_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.messaging.get_v1_sequences

- **Route**: `GET /v1/sequences`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_sequences(program_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `program_id`
- **Params**: `program_id` — query
- **Returns (parsed)**: `SequenceList`
- **Returns (raw)**: `ApiResult[SequenceList, GetV1SequencesErrorBody]`
- **Error**: `GetV1SequencesErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SequenceList` | `affiliaterail_com/models/sequence_list.py` |
| `GetV1SequencesErrorBody` | `affiliaterail_com/errors/get_v1_sequences_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.messaging.post_v1_campaigns_by_id_send

- **Route**: `POST /v1/campaigns/{id}/send`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_campaigns_by_id_send(id_: str, body: CampaignSend | CampaignSendDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Campaign`
- **Returns (raw)**: `ApiResult[Campaign, PostV1CampaignsByIdSendErrorBody]`
- **Error**: `PostV1CampaignsByIdSendErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CampaignSend` | `affiliaterail_com/models/campaign_send.py` |
| `CampaignSendDict` | `affiliaterail_com/models/campaign_send.py` |
| `Campaign` | `affiliaterail_com/models/campaign.py` |
| `PostV1CampaignsByIdSendErrorBody` | `affiliaterail_com/errors/post_v1_campaigns_by_id_send_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.messaging.post_v1_sequences_by_id_pause

- **Route**: `POST /v1/sequences/{id}/pause`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_sequences_by_id_pause(id_: str, body: SequenceAction | SequenceActionDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `SequenceModel`
- **Returns (raw)**: `ApiResult[SequenceModel, PostV1SequencesByIdPauseErrorBody]`
- **Error**: `PostV1SequencesByIdPauseErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SequenceAction` | `affiliaterail_com/models/sequence_action.py` |
| `SequenceActionDict` | `affiliaterail_com/models/sequence_action.py` |
| `SequenceModel` | `affiliaterail_com/models/sequence_model.py` |
| `PostV1SequencesByIdPauseErrorBody` | `affiliaterail_com/errors/post_v1_sequences_by_id_pause_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.messaging.post_v1_sequences_by_id_resume

- **Route**: `POST /v1/sequences/{id}/resume`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_sequences_by_id_resume(id_: str, body: SequenceResume | SequenceResumeDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `SequenceModel`
- **Returns (raw)**: `ApiResult[SequenceModel, PostV1SequencesByIdResumeErrorBody]`
- **Error**: `PostV1SequencesByIdResumeErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SequenceResume` | `affiliaterail_com/models/sequence_resume.py` |
| `SequenceResumeDict` | `affiliaterail_com/models/sequence_resume.py` |
| `SequenceModel` | `affiliaterail_com/models/sequence_model.py` |
| `PostV1SequencesByIdResumeErrorBody` | `affiliaterail_com/errors/post_v1_sequences_by_id_resume_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

