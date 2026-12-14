<!-- Generated file — do not edit; regenerated with the SDK. -->

# Commissions — operations

Accessor: `client.commissions` · Source: `affiliaterail_com/apis/commissions.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.commissions.get_v1_commissions

- **Route**: `GET /v1/commissions`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_commissions(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, partner_id: str | None = None, status: StatusAffiliaterailComCommissionsApiOrStr | None = None, sale_id: str | None = None, payout_id: str | None = None, kind: KindOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `program_id`
- **Params**: `program_id` — query · `limit` — query · `starting_after` — query · `ending_before` — query · `expand` — query `expand[]` · `include` — query `include[]` · `partner_id` — query · `status` — query · `sale_id` — query · `payout_id` — query · `kind` — query
- **Returns (parsed)**: `CommissionList`
- **Returns (raw)**: `ApiResult[CommissionList, GetV1CommissionsErrorBody]`
- **Error**: `GetV1CommissionsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `StatusAffiliaterailComCommissionsApiOrStr` | `affiliaterail_com/models/enums/status_affiliaterail_com_commissions_api.py` |
| `KindOrStr` | `affiliaterail_com/models/enums/kind.py` |
| `CommissionList` | `affiliaterail_com/models/commission_list.py` |
| `GetV1CommissionsErrorBody` | `affiliaterail_com/errors/get_v1_commissions_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.commissions.get_v1_commissions_by_id

- **Route**: `GET /v1/commissions/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_commissions_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `expand` — query `expand[]` · `include` — query `include[]`
- **Returns (parsed)**: `Commission`
- **Returns (raw)**: `ApiResult[Commission, GetV1CommissionsByIdErrorBody]`
- **Error**: `GetV1CommissionsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `Commission` | `affiliaterail_com/models/commission.py` |
| `GetV1CommissionsByIdErrorBody` | `affiliaterail_com/errors/get_v1_commissions_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.commissions.get_v1_commissions_maturing

- **Route**: `GET /v1/commissions/maturing`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_commissions_maturing(program_id: str, from_: str, to: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, partner_id: str | None = None, status: StatusGetV1CommissionsMaturingOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `program_id`, `from_`, `to`
- **Params**: `program_id` — query · `from_` — query `from` · `to` — query · `limit` — query · `starting_after` — query · `ending_before` — query · `expand` — query `expand[]` · `include` — query `include[]` · `partner_id` — query · `status` — query
- **Returns (parsed)**: `MaturingCommissionList`
- **Returns (raw)**: `ApiResult[MaturingCommissionList, GetV1CommissionsMaturingErrorBody]`
- **Error**: `GetV1CommissionsMaturingErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `StatusGetV1CommissionsMaturingOrStr` | `affiliaterail_com/models/enums/status_get_v1_commissions_maturing.py` |
| `MaturingCommissionList` | `affiliaterail_com/models/maturing_commission_list.py` |
| `GetV1CommissionsMaturingErrorBody` | `affiliaterail_com/errors/get_v1_commissions_maturing_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.commissions.post_v1_commissions

- **Route**: `POST /v1/commissions`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_commissions(body: CommissionCreate | CommissionCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Commission`
- **Returns (raw)**: `ApiResult[Commission, PostV1CommissionsErrorBody]`
- **Error**: `PostV1CommissionsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CommissionCreate` | `affiliaterail_com/models/commission_create.py` |
| `CommissionCreateDict` | `affiliaterail_com/models/commission_create.py` |
| `Commission` | `affiliaterail_com/models/commission.py` |
| `PostV1CommissionsErrorBody` | `affiliaterail_com/errors/post_v1_commissions_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.commissions.post_v1_commissions_by_id_approve

- **Route**: `POST /v1/commissions/{id}/approve`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_commissions_by_id_approve(id_: str, *, body: CommissionDecision | CommissionDecisionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Commission`
- **Returns (raw)**: `ApiResult[Commission, PostV1CommissionsByIdApproveErrorBody]`
- **Error**: `PostV1CommissionsByIdApproveErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CommissionDecision` | `affiliaterail_com/models/commission_decision.py` |
| `CommissionDecisionDict` | `affiliaterail_com/models/commission_decision.py` |
| `Commission` | `affiliaterail_com/models/commission.py` |
| `PostV1CommissionsByIdApproveErrorBody` | `affiliaterail_com/errors/post_v1_commissions_by_id_approve_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.commissions.post_v1_commissions_by_id_reject

- **Route**: `POST /v1/commissions/{id}/reject`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_commissions_by_id_reject(id_: str, body: CommissionReject | CommissionRejectDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Commission`
- **Returns (raw)**: `ApiResult[Commission, PostV1CommissionsByIdRejectErrorBody]`
- **Error**: `PostV1CommissionsByIdRejectErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CommissionReject` | `affiliaterail_com/models/commission_reject.py` |
| `CommissionRejectDict` | `affiliaterail_com/models/commission_reject.py` |
| `Commission` | `affiliaterail_com/models/commission.py` |
| `PostV1CommissionsByIdRejectErrorBody` | `affiliaterail_com/errors/post_v1_commissions_by_id_reject_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

