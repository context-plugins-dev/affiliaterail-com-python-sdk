<!-- Generated file — do not edit; regenerated with the SDK. -->

# PayoutBatches — operations

Accessor: `client.payout_batches` · Source: `affiliaterail_com/apis/payout_batches.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.payout_batches.get_v1_payout_batches

- **Route**: `GET /v1/payout_batches`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_payout_batches(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `program_id`
- **Params**: `program_id` — query · `limit` — query · `starting_after` — query · `ending_before` — query · `expand` — query `expand[]` · `include` — query `include[]`
- **Returns (parsed)**: `PayoutBatchList`
- **Returns (raw)**: `ApiResult[PayoutBatchList, GetV1PayoutBatchesErrorBody]`
- **Error**: `GetV1PayoutBatchesErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `PayoutBatchList` | `affiliaterail_com/models/payout_batch_list.py` |
| `GetV1PayoutBatchesErrorBody` | `affiliaterail_com/errors/get_v1_payout_batches_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.payout_batches.get_v1_payout_batches_by_id

- **Route**: `GET /v1/payout_batches/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_payout_batches_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `PayoutBatch`
- **Returns (raw)**: `ApiResult[PayoutBatch, GetV1PayoutBatchesByIdErrorBody]`
- **Error**: `GetV1PayoutBatchesByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PayoutBatch` | `affiliaterail_com/models/payout_batch.py` |
| `GetV1PayoutBatchesByIdErrorBody` | `affiliaterail_com/errors/get_v1_payout_batches_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.payout_batches.post_v1_payout_batches

- **Route**: `POST /v1/payout_batches`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_payout_batches(body: PayoutBatchCreate | PayoutBatchCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `PayoutBatchRun`
- **Returns (raw)**: `ApiResult[PayoutBatchRun, PostV1PayoutBatchesErrorBody]`
- **Error**: `PostV1PayoutBatchesErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PayoutBatchCreate` | `affiliaterail_com/models/payout_batch_create.py` |
| `PayoutBatchCreateDict` | `affiliaterail_com/models/payout_batch_create.py` |
| `PayoutBatchRun` | `affiliaterail_com/models/payout_batch_run.py` |
| `PostV1PayoutBatchesErrorBody` | `affiliaterail_com/errors/post_v1_payout_batches_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

