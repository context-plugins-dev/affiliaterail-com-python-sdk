<!-- Generated file — do not edit; regenerated with the SDK. -->

# Sales — operations

Accessor: `client.sales` · Source: `affiliaterail_com/apis/sales.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.sales.get_v1_sales

- **Route**: `GET /v1/sales`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_sales(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, partner_id: str | None = None, customer_id: str | None = None, occurred_after: str | None = None, occurred_before: str | None = None, refunded: RefundedOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `program_id`
- **Params**: `program_id` — query · `limit` — query · `starting_after` — query · `ending_before` — query · `expand` — query `expand[]` · `include` — query `include[]` · `partner_id` — query · `customer_id` — query · `occurred_after` — query · `occurred_before` — query · `refunded` — query
- **Returns (parsed)**: `SaleList`
- **Returns (raw)**: `ApiResult[SaleList, GetV1SalesErrorBody]`
- **Error**: `GetV1SalesErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `RefundedOrStr` | `affiliaterail_com/models/enums/refunded.py` |
| `SaleList` | `affiliaterail_com/models/sale_list.py` |
| `GetV1SalesErrorBody` | `affiliaterail_com/errors/get_v1_sales_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.sales.get_v1_sales_by_id

- **Route**: `GET /v1/sales/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_sales_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `expand` — query `expand[]` · `include` — query `include[]`
- **Returns (parsed)**: `Sale`
- **Returns (raw)**: `ApiResult[Sale, GetV1SalesByIdErrorBody]`
- **Error**: `GetV1SalesByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `Sale` | `affiliaterail_com/models/sale.py` |
| `GetV1SalesByIdErrorBody` | `affiliaterail_com/errors/get_v1_sales_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.sales.post_v1_sales

- **Route**: `POST /v1/sales`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_sales(body: SaleCreate | SaleCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SaleWithOutcome`
- **Returns (raw)**: `ApiResult[SaleWithOutcome, PostV1SalesErrorBody]`
- **Error**: `PostV1SalesErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 409, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SaleCreate` | `affiliaterail_com/models/sale_create.py` |
| `SaleCreateDict` | `affiliaterail_com/models/sale_create.py` |
| `SaleWithOutcome` | `affiliaterail_com/models/sale_with_outcome.py` |
| `PostV1SalesErrorBody` | `affiliaterail_com/errors/post_v1_sales_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.sales.post_v1_sales_by_id_refund

- **Route**: `POST /v1/sales/{id}/refund`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_sales_by_id_refund(id_: str, *, body: V1SalesRefundRequest | V1SalesRefundRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `RefundResult`
- **Returns (raw)**: `ApiResult[RefundResult, PostV1SalesByIdRefundErrorBody]`
- **Error**: `PostV1SalesByIdRefundErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SalesRefundRequest` | `affiliaterail_com/models/v1_sales_refund_request.py` |
| `V1SalesRefundRequestDict` | `affiliaterail_com/models/v1_sales_refund_request.py` |
| `RefundResult` | `affiliaterail_com/models/refund_result.py` |
| `PostV1SalesByIdRefundErrorBody` | `affiliaterail_com/errors/post_v1_sales_by_id_refund_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

