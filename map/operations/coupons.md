<!-- Generated file — do not edit; regenerated with the SDK. -->

# Coupons — operations

Accessor: `client.coupons` · Source: `affiliaterail_com/apis/coupons.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.coupons.delete_v1_coupons_by_id

- **Route**: `DELETE /v1/coupons/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def delete_v1_coupons_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Deleted`
- **Returns (raw)**: `ApiResult[Deleted, DeleteV1CouponsByIdErrorBody]`
- **Error**: `DeleteV1CouponsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Deleted` | `affiliaterail_com/models/deleted.py` |
| `DeleteV1CouponsByIdErrorBody` | `affiliaterail_com/errors/delete_v1_coupons_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.coupons.get_v1_coupons

- **Route**: `GET /v1/coupons`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_coupons(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, partner_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `program_id`
- **Params**: `program_id` — query · `limit` — query · `starting_after` — query · `ending_before` — query · `expand` — query `expand[]` · `include` — query `include[]` · `partner_id` — query
- **Returns (parsed)**: `CouponList`
- **Returns (raw)**: `ApiResult[CouponList, GetV1CouponsErrorBody]`
- **Error**: `GetV1CouponsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `CouponList` | `affiliaterail_com/models/coupon_list.py` |
| `GetV1CouponsErrorBody` | `affiliaterail_com/errors/get_v1_coupons_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.coupons.get_v1_coupons_by_id

- **Route**: `GET /v1/coupons/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_coupons_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `expand` — query `expand[]` · `include` — query `include[]`
- **Returns (parsed)**: `Coupon`
- **Returns (raw)**: `ApiResult[Coupon, GetV1CouponsByIdErrorBody]`
- **Error**: `GetV1CouponsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `Coupon` | `affiliaterail_com/models/coupon.py` |
| `GetV1CouponsByIdErrorBody` | `affiliaterail_com/errors/get_v1_coupons_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.coupons.post_v1_coupons

- **Route**: `POST /v1/coupons`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_coupons(body: CouponCreate | CouponCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Coupon`
- **Returns (raw)**: `ApiResult[Coupon, PostV1CouponsErrorBody]`
- **Error**: `PostV1CouponsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CouponCreate` | `affiliaterail_com/models/coupon_create.py` |
| `CouponCreateDict` | `affiliaterail_com/models/coupon_create.py` |
| `Coupon` | `affiliaterail_com/models/coupon.py` |
| `PostV1CouponsErrorBody` | `affiliaterail_com/errors/post_v1_coupons_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.coupons.post_v1_coupons_by_id

- **Route**: `POST /v1/coupons/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_coupons_by_id(id_: str, body: CouponUpdate | CouponUpdateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Coupon`
- **Returns (raw)**: `ApiResult[Coupon, PostV1CouponsByIdErrorBody]`
- **Error**: `PostV1CouponsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CouponUpdate` | `affiliaterail_com/models/coupon_update.py` |
| `CouponUpdateDict` | `affiliaterail_com/models/coupon_update.py` |
| `Coupon` | `affiliaterail_com/models/coupon.py` |
| `PostV1CouponsByIdErrorBody` | `affiliaterail_com/errors/post_v1_coupons_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

