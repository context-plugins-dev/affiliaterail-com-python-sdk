<!-- Generated file — do not edit; regenerated with the SDK. -->

# Payouts — operations

Accessor: `client.payouts` · Source: `affiliaterail_com/apis/payouts.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.payouts.get_v1_payouts

- **Route**: `GET /v1/payouts`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_payouts(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, partner_id: str | None = None, batch_id: str | None = None, status: StatusAffiliaterailComPayoutsApiOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `program_id`
- **Params**: `program_id` — query · `limit` — query · `starting_after` — query · `ending_before` — query · `expand` — query `expand[]` · `include` — query `include[]` · `partner_id` — query · `batch_id` — query · `status` — query
- **Returns (parsed)**: `PayoutList`
- **Returns (raw)**: `ApiResult[PayoutList, GetV1PayoutsErrorBody]`
- **Error**: `GetV1PayoutsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `StatusAffiliaterailComPayoutsApiOrStr` | `affiliaterail_com/models/enums/status_affiliaterail_com_payouts_api.py` |
| `PayoutList` | `affiliaterail_com/models/payout_list.py` |
| `GetV1PayoutsErrorBody` | `affiliaterail_com/errors/get_v1_payouts_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.payouts.get_v1_payouts_by_id

- **Route**: `GET /v1/payouts/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_payouts_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `expand` — query `expand[]` · `include` — query `include[]`
- **Returns (parsed)**: `Payout`
- **Returns (raw)**: `ApiResult[Payout, GetV1PayoutsByIdErrorBody]`
- **Error**: `GetV1PayoutsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `Payout` | `affiliaterail_com/models/payout.py` |
| `GetV1PayoutsByIdErrorBody` | `affiliaterail_com/errors/get_v1_payouts_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.payouts.post_v1_payouts_by_id_mark_paid

- **Route**: `POST /v1/payouts/{id}/mark_paid`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_payouts_by_id_mark_paid(id_: str, *, body: PayoutMarkPaid | PayoutMarkPaidDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Payout`
- **Returns (raw)**: `ApiResult[Payout, PostV1PayoutsByIdMarkPaidErrorBody]`
- **Error**: `PostV1PayoutsByIdMarkPaidErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PayoutMarkPaid` | `affiliaterail_com/models/payout_mark_paid.py` |
| `PayoutMarkPaidDict` | `affiliaterail_com/models/payout_mark_paid.py` |
| `Payout` | `affiliaterail_com/models/payout.py` |
| `PostV1PayoutsByIdMarkPaidErrorBody` | `affiliaterail_com/errors/post_v1_payouts_by_id_mark_paid_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

