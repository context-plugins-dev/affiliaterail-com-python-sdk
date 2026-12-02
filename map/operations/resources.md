<!-- Generated file — do not edit; regenerated with the SDK. -->

# Resources — operations

Accessor: `client.resources` · Source: `affiliaterail_com/apis/resources.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.resources.delete_v1_resources_by_id

- **Route**: `DELETE /v1/resources/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def delete_v1_resources_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Deleted`
- **Returns (raw)**: `ApiResult[Deleted, DeleteV1ResourcesByIdErrorBody]`
- **Error**: `DeleteV1ResourcesByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Deleted` | `affiliaterail_com/models/deleted.py` |
| `DeleteV1ResourcesByIdErrorBody` | `affiliaterail_com/errors/delete_v1_resources_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.resources.get_v1_resources

- **Route**: `GET /v1/resources`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_resources(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `program_id`
- **Params**: `program_id` — query · `limit` — query · `starting_after` — query · `ending_before` — query · `expand` — query `expand[]` · `include` — query `include[]`
- **Returns (parsed)**: `ResourceList`
- **Returns (raw)**: `ApiResult[ResourceList, GetV1ResourcesErrorBody]`
- **Error**: `GetV1ResourcesErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `ResourceList` | `affiliaterail_com/models/resource_list.py` |
| `GetV1ResourcesErrorBody` | `affiliaterail_com/errors/get_v1_resources_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.resources.get_v1_resources_by_id

- **Route**: `GET /v1/resources/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_resources_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Resource`
- **Returns (raw)**: `ApiResult[Resource, GetV1ResourcesByIdErrorBody]`
- **Error**: `GetV1ResourcesByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Resource` | `affiliaterail_com/models/resource.py` |
| `GetV1ResourcesByIdErrorBody` | `affiliaterail_com/errors/get_v1_resources_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.resources.post_v1_resources

- **Route**: `POST /v1/resources`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_resources(body: ResourceCreate | ResourceCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Resource`
- **Returns (raw)**: `ApiResult[Resource, PostV1ResourcesErrorBody]`
- **Error**: `PostV1ResourcesErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceCreate` | `affiliaterail_com/models/resource_create.py` |
| `ResourceCreateDict` | `affiliaterail_com/models/resource_create.py` |
| `Resource` | `affiliaterail_com/models/resource.py` |
| `PostV1ResourcesErrorBody` | `affiliaterail_com/errors/post_v1_resources_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.resources.post_v1_resources_by_id

- **Route**: `POST /v1/resources/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_resources_by_id(id_: str, body: ResourceUpdate | ResourceUpdateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Resource`
- **Returns (raw)**: `ApiResult[Resource, PostV1ResourcesByIdErrorBody]`
- **Error**: `PostV1ResourcesByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceUpdate` | `affiliaterail_com/models/resource_update.py` |
| `ResourceUpdateDict` | `affiliaterail_com/models/resource_update.py` |
| `Resource` | `affiliaterail_com/models/resource.py` |
| `PostV1ResourcesByIdErrorBody` | `affiliaterail_com/errors/post_v1_resources_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

