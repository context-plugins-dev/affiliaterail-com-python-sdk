<!-- Generated file — do not edit; regenerated with the SDK. -->

# Risk — operations

Accessor: `client.risk` · Source: `affiliaterail_com/apis/risk.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.risk.get_v1_risk_flags

- **Route**: `GET /v1/risk_flags`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_risk_flags(program_id: str, *, status: Status1AffiliaterailComRiskApiOrStr | None = None, partner_id: str | None = None, limit: str | None = None, offset: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `program_id`
- **Params**: `program_id` — query · `status` — query · `partner_id` — query · `limit` — query · `offset` — query
- **Returns (parsed)**: `RiskFlagList`
- **Returns (raw)**: `ApiResult[RiskFlagList, GetV1RiskFlagsErrorBody]`
- **Error**: `GetV1RiskFlagsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Status1AffiliaterailComRiskApiOrStr` | `affiliaterail_com/models/enums/status1_affiliaterail_com_risk_api.py` |
| `RiskFlagList` | `affiliaterail_com/models/risk_flag_list.py` |
| `GetV1RiskFlagsErrorBody` | `affiliaterail_com/errors/get_v1_risk_flags_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.risk.get_v1_risk_flags_by_id

- **Route**: `GET /v1/risk_flags/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_risk_flags_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `RiskFlag`
- **Returns (raw)**: `ApiResult[RiskFlag, GetV1RiskFlagsByIdErrorBody]`
- **Error**: `GetV1RiskFlagsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RiskFlag` | `affiliaterail_com/models/risk_flag.py` |
| `GetV1RiskFlagsByIdErrorBody` | `affiliaterail_com/errors/get_v1_risk_flags_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.risk.post_v1_risk_flags_by_id_resolve

- **Route**: `POST /v1/risk_flags/{id}/resolve`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_risk_flags_by_id_resolve(id_: str, body: RiskFlagResolve | RiskFlagResolveDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `RiskFlag`
- **Returns (raw)**: `ApiResult[RiskFlag, PostV1RiskFlagsByIdResolveErrorBody]`
- **Error**: `PostV1RiskFlagsByIdResolveErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RiskFlagResolve` | `affiliaterail_com/models/risk_flag_resolve.py` |
| `RiskFlagResolveDict` | `affiliaterail_com/models/risk_flag_resolve.py` |
| `RiskFlag` | `affiliaterail_com/models/risk_flag.py` |
| `PostV1RiskFlagsByIdResolveErrorBody` | `affiliaterail_com/errors/post_v1_risk_flags_by_id_resolve_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

