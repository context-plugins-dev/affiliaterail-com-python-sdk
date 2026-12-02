<!-- Generated file — do not edit; regenerated with the SDK. -->

# Partners — operations

Accessor: `client.partners` · Source: `affiliaterail_com/apis/partners.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.partners.delete_v1_partners_by_id

- **Route**: `DELETE /v1/partners/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def delete_v1_partners_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Deleted`
- **Returns (raw)**: `ApiResult[Deleted, DeleteV1PartnersByIdErrorBody]`
- **Error**: `DeleteV1PartnersByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Deleted` | `affiliaterail_com/models/deleted.py` |
| `DeleteV1PartnersByIdErrorBody` | `affiliaterail_com/errors/delete_v1_partners_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.partners.get_v1_partners

- **Route**: `GET /v1/partners`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_partners(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, status: Status1AffiliaterailComPartnersApiOrStr | None = None, group_id: str | None = None, email: str | None = None, handle: str | None = None, search: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `program_id`
- **Params**: `program_id` — query · `limit` — query · `starting_after` — query · `ending_before` — query · `expand` — query `expand[]` · `include` — query `include[]` · `status` — query · `group_id` — query · `email` — query · `handle` — query · `search` — query
- **Returns (parsed)**: `PartnerList`
- **Returns (raw)**: `ApiResult[PartnerList, GetV1PartnersErrorBody]`
- **Error**: `GetV1PartnersErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `Status1AffiliaterailComPartnersApiOrStr` | `affiliaterail_com/models/enums/status1_affiliaterail_com_partners_api.py` |
| `PartnerList` | `affiliaterail_com/models/partner_list.py` |
| `GetV1PartnersErrorBody` | `affiliaterail_com/errors/get_v1_partners_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.partners.get_v1_partners_by_id

- **Route**: `GET /v1/partners/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_partners_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `expand` — query `expand[]` · `include` — query `include[]`
- **Returns (parsed)**: `Partner`
- **Returns (raw)**: `ApiResult[Partner, GetV1PartnersByIdErrorBody]`
- **Error**: `GetV1PartnersByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `Partner` | `affiliaterail_com/models/partner.py` |
| `GetV1PartnersByIdErrorBody` | `affiliaterail_com/errors/get_v1_partners_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.partners.post_v1_partners

- **Route**: `POST /v1/partners`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_partners(body: PartnerCreate | PartnerCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Partner`
- **Returns (raw)**: `ApiResult[Partner, PostV1PartnersErrorBody]`
- **Error**: `PostV1PartnersErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `V1Partners409Error1` [409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PartnerCreate` | `affiliaterail_com/models/partner_create.py` |
| `PartnerCreateDict` | `affiliaterail_com/models/partner_create.py` |
| `Partner` | `affiliaterail_com/models/partner.py` |
| `PostV1PartnersErrorBody` | `affiliaterail_com/errors/post_v1_partners_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |
| `V1Partners409Error1` | `affiliaterail_com/models/v1_partners409_error1.py` |

### client.partners.post_v1_partners_by_id

- **Route**: `POST /v1/partners/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_partners_by_id(id_: str, body: PartnerUpdate | PartnerUpdateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Partner`
- **Returns (raw)**: `ApiResult[Partner, PostV1PartnersByIdErrorBody]`
- **Error**: `PostV1PartnersByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PartnerUpdate` | `affiliaterail_com/models/partner_update.py` |
| `PartnerUpdateDict` | `affiliaterail_com/models/partner_update.py` |
| `Partner` | `affiliaterail_com/models/partner.py` |
| `PostV1PartnersByIdErrorBody` | `affiliaterail_com/errors/post_v1_partners_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.partners.post_v1_partners_by_id_sso

- **Route**: `POST /v1/partners/{id}/sso`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_partners_by_id_sso(id_: str, *, body: V1PartnersSsoRequest | V1PartnersSsoRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `MagicLink`
- **Returns (raw)**: `ApiResult[MagicLink, PostV1PartnersByIdSsoErrorBody]`
- **Error**: `PostV1PartnersByIdSsoErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `Any` [501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1PartnersSsoRequest` | `affiliaterail_com/models/v1_partners_sso_request.py` |
| `V1PartnersSsoRequestDict` | `affiliaterail_com/models/v1_partners_sso_request.py` |
| `MagicLink` | `affiliaterail_com/models/magic_link.py` |
| `PostV1PartnersByIdSsoErrorBody` | `affiliaterail_com/errors/post_v1_partners_by_id_sso_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

