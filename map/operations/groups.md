<!-- Generated file — do not edit; regenerated with the SDK. -->

# Groups — operations

Accessor: `client.groups` · Source: `affiliaterail_com/apis/groups.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.groups.delete_v1_groups_by_id

- **Route**: `DELETE /v1/groups/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def delete_v1_groups_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Deleted`
- **Returns (raw)**: `ApiResult[Deleted, DeleteV1GroupsByIdErrorBody]`
- **Error**: `DeleteV1GroupsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Deleted` | `affiliaterail_com/models/deleted.py` |
| `DeleteV1GroupsByIdErrorBody` | `affiliaterail_com/errors/delete_v1_groups_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.groups.get_v1_groups

- **Route**: `GET /v1/groups`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_groups(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `program_id`
- **Params**: `program_id` — query · `limit` — query · `starting_after` — query · `ending_before` — query · `expand` — query `expand[]` · `include` — query `include[]`
- **Returns (parsed)**: `GroupList`
- **Returns (raw)**: `ApiResult[GroupList, GetV1GroupsErrorBody]`
- **Error**: `GetV1GroupsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `GroupList` | `affiliaterail_com/models/group_list.py` |
| `GetV1GroupsErrorBody` | `affiliaterail_com/errors/get_v1_groups_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.groups.get_v1_groups_by_id

- **Route**: `GET /v1/groups/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_groups_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `expand` — query `expand[]` · `include` — query `include[]`
- **Returns (parsed)**: `Group`
- **Returns (raw)**: `ApiResult[Group, GetV1GroupsByIdErrorBody]`
- **Error**: `GetV1GroupsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `Group` | `affiliaterail_com/models/group.py` |
| `GetV1GroupsByIdErrorBody` | `affiliaterail_com/errors/get_v1_groups_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.groups.post_v1_groups

- **Route**: `POST /v1/groups`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_groups(body: GroupCreate | GroupCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Group`
- **Returns (raw)**: `ApiResult[Group, PostV1GroupsErrorBody]`
- **Error**: `PostV1GroupsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupCreate` | `affiliaterail_com/models/group_create.py` |
| `GroupCreateDict` | `affiliaterail_com/models/group_create.py` |
| `Group` | `affiliaterail_com/models/group.py` |
| `PostV1GroupsErrorBody` | `affiliaterail_com/errors/post_v1_groups_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.groups.post_v1_groups_by_id

- **Route**: `POST /v1/groups/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_groups_by_id(id_: str, body: GroupUpdate | GroupUpdateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Group`
- **Returns (raw)**: `ApiResult[Group, PostV1GroupsByIdErrorBody]`
- **Error**: `PostV1GroupsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupUpdate` | `affiliaterail_com/models/group_update.py` |
| `GroupUpdateDict` | `affiliaterail_com/models/group_update.py` |
| `Group` | `affiliaterail_com/models/group.py` |
| `PostV1GroupsByIdErrorBody` | `affiliaterail_com/errors/post_v1_groups_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

