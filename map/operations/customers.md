<!-- Generated file — do not edit; regenerated with the SDK. -->

# Customers — operations

Accessor: `client.customers` · Source: `affiliaterail_com/apis/customers.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.customers.delete_v1_customers_by_id

- **Route**: `DELETE /v1/customers/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def delete_v1_customers_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Deleted`
- **Returns (raw)**: `ApiResult[Deleted, DeleteV1CustomersByIdErrorBody]`
- **Error**: `DeleteV1CustomersByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Deleted` | `affiliaterail_com/models/deleted.py` |
| `DeleteV1CustomersByIdErrorBody` | `affiliaterail_com/errors/delete_v1_customers_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.customers.get_v1_customers

- **Route**: `GET /v1/customers`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_customers(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, partner_id: str | None = None, status: StatusRefundedOrStr | None = None, email: str | None = None, external_customer_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `program_id`
- **Params**: `program_id` — query · `limit` — query · `starting_after` — query · `ending_before` — query · `expand` — query `expand[]` · `include` — query `include[]` · `partner_id` — query · `status` — query · `email` — query · `external_customer_id` — query
- **Returns (parsed)**: `CustomerList`
- **Returns (raw)**: `ApiResult[CustomerList, GetV1CustomersErrorBody]`
- **Error**: `GetV1CustomersErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `StatusRefundedOrStr` | `affiliaterail_com/models/enums/status_refunded.py` |
| `CustomerList` | `affiliaterail_com/models/customer_list.py` |
| `GetV1CustomersErrorBody` | `affiliaterail_com/errors/get_v1_customers_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.customers.get_v1_customers_by_id

- **Route**: `GET /v1/customers/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_customers_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `expand` — query `expand[]` · `include` — query `include[]`
- **Returns (parsed)**: `Customer`
- **Returns (raw)**: `ApiResult[Customer, GetV1CustomersByIdErrorBody]`
- **Error**: `GetV1CustomersByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `Customer` | `affiliaterail_com/models/customer.py` |
| `GetV1CustomersByIdErrorBody` | `affiliaterail_com/errors/get_v1_customers_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.customers.post_v1_customers

- **Route**: `POST /v1/customers`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_customers(body: CustomerCreate | CustomerCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Customer`
- **Returns (raw)**: `ApiResult[Customer, PostV1CustomersErrorBody]`
- **Error**: `PostV1CustomersErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomerCreate` | `affiliaterail_com/models/customer_create.py` |
| `CustomerCreateDict` | `affiliaterail_com/models/customer_create.py` |
| `Customer` | `affiliaterail_com/models/customer.py` |
| `PostV1CustomersErrorBody` | `affiliaterail_com/errors/post_v1_customers_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.customers.post_v1_customers_by_id

- **Route**: `POST /v1/customers/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_customers_by_id(id_: str, body: CustomerUpdate | CustomerUpdateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Customer`
- **Returns (raw)**: `ApiResult[Customer, PostV1CustomersByIdErrorBody]`
- **Error**: `PostV1CustomersByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomerUpdate` | `affiliaterail_com/models/customer_update.py` |
| `CustomerUpdateDict` | `affiliaterail_com/models/customer_update.py` |
| `Customer` | `affiliaterail_com/models/customer.py` |
| `PostV1CustomersByIdErrorBody` | `affiliaterail_com/errors/post_v1_customers_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

