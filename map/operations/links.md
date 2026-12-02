<!-- Generated file — do not edit; regenerated with the SDK. -->

# Links — operations

Accessor: `client.links` · Source: `affiliaterail_com/apis/links.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.links.delete_v1_links_by_id

- **Route**: `DELETE /v1/links/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def delete_v1_links_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Deleted`
- **Returns (raw)**: `ApiResult[Deleted, DeleteV1LinksByIdErrorBody]`
- **Error**: `DeleteV1LinksByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Deleted` | `affiliaterail_com/models/deleted.py` |
| `DeleteV1LinksByIdErrorBody` | `affiliaterail_com/errors/delete_v1_links_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.links.get_v1_links

- **Route**: `GET /v1/links`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_links(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, partner_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `program_id`
- **Params**: `program_id` — query · `limit` — query · `starting_after` — query · `ending_before` — query · `expand` — query `expand[]` · `include` — query `include[]` · `partner_id` — query
- **Returns (parsed)**: `LinkList`
- **Returns (raw)**: `ApiResult[LinkList, GetV1LinksErrorBody]`
- **Error**: `GetV1LinksErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `LinkList` | `affiliaterail_com/models/link_list.py` |
| `GetV1LinksErrorBody` | `affiliaterail_com/errors/get_v1_links_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.links.get_v1_links_by_id

- **Route**: `GET /v1/links/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_links_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `expand` — query `expand[]` · `include` — query `include[]`
- **Returns (parsed)**: `Link`
- **Returns (raw)**: `ApiResult[Link, GetV1LinksByIdErrorBody]`
- **Error**: `GetV1LinksByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `Link` | `affiliaterail_com/models/link.py` |
| `GetV1LinksByIdErrorBody` | `affiliaterail_com/errors/get_v1_links_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.links.post_v1_links

- **Route**: `POST /v1/links`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_links(body: LinkCreate | LinkCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Link`
- **Returns (raw)**: `ApiResult[Link, PostV1LinksErrorBody]`
- **Error**: `PostV1LinksErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LinkCreate` | `affiliaterail_com/models/link_create.py` |
| `LinkCreateDict` | `affiliaterail_com/models/link_create.py` |
| `Link` | `affiliaterail_com/models/link.py` |
| `PostV1LinksErrorBody` | `affiliaterail_com/errors/post_v1_links_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.links.post_v1_links_by_id

- **Route**: `POST /v1/links/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_links_by_id(id_: str, body: LinkUpdate | LinkUpdateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Link`
- **Returns (raw)**: `ApiResult[Link, PostV1LinksByIdErrorBody]`
- **Error**: `PostV1LinksByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LinkUpdate` | `affiliaterail_com/models/link_update.py` |
| `LinkUpdateDict` | `affiliaterail_com/models/link_update.py` |
| `Link` | `affiliaterail_com/models/link.py` |
| `PostV1LinksByIdErrorBody` | `affiliaterail_com/errors/post_v1_links_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

