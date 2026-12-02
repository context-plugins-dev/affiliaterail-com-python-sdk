<!-- Generated file — do not edit; regenerated with the SDK. -->

# Applications — operations

Accessor: `client.applications` · Source: `affiliaterail_com/apis/applications.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.applications.get_v1_applications

- **Route**: `GET /v1/applications`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_applications(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, status: StatusOrStr | None = None, partner_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `program_id`
- **Params**: `program_id` — query · `limit` — query · `starting_after` — query · `ending_before` — query · `expand` — query `expand[]` · `include` — query `include[]` · `status` — query · `partner_id` — query
- **Returns (parsed)**: `ApplicationList`
- **Returns (raw)**: `ApiResult[ApplicationList, GetV1ApplicationsErrorBody]`
- **Error**: `GetV1ApplicationsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `StatusOrStr` | `affiliaterail_com/models/enums/status.py` |
| `ApplicationList` | `affiliaterail_com/models/application_list.py` |
| `GetV1ApplicationsErrorBody` | `affiliaterail_com/errors/get_v1_applications_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.applications.get_v1_applications_by_id

- **Route**: `GET /v1/applications/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_applications_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `expand` — query `expand[]` · `include` — query `include[]`
- **Returns (parsed)**: `Application`
- **Returns (raw)**: `ApiResult[Application, GetV1ApplicationsByIdErrorBody]`
- **Error**: `GetV1ApplicationsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `Application` | `affiliaterail_com/models/application.py` |
| `GetV1ApplicationsByIdErrorBody` | `affiliaterail_com/errors/get_v1_applications_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.applications.post_v1_applications_by_id_approve

- **Route**: `POST /v1/applications/{id}/approve`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_applications_by_id_approve(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Application`
- **Returns (raw)**: `ApiResult[Application, PostV1ApplicationsByIdApproveErrorBody]`
- **Error**: `PostV1ApplicationsByIdApproveErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Application` | `affiliaterail_com/models/application.py` |
| `PostV1ApplicationsByIdApproveErrorBody` | `affiliaterail_com/errors/post_v1_applications_by_id_approve_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.applications.post_v1_applications_by_id_reject

- **Route**: `POST /v1/applications/{id}/reject`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_applications_by_id_reject(id_: str, *, body: ApplicationReject | ApplicationRejectDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Application`
- **Returns (raw)**: `ApiResult[Application, PostV1ApplicationsByIdRejectErrorBody]`
- **Error**: `PostV1ApplicationsByIdRejectErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApplicationReject` | `affiliaterail_com/models/application_reject.py` |
| `ApplicationRejectDict` | `affiliaterail_com/models/application_reject.py` |
| `Application` | `affiliaterail_com/models/application.py` |
| `PostV1ApplicationsByIdRejectErrorBody` | `affiliaterail_com/errors/post_v1_applications_by_id_reject_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

