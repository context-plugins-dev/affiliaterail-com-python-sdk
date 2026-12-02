<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tags — operations

Accessor: `client.tags` · Source: `affiliaterail_com/apis/tags.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tags.delete_v1_tags_by_id

- **Route**: `DELETE /v1/tags/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def delete_v1_tags_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Deleted`
- **Returns (raw)**: `ApiResult[Deleted, DeleteV1TagsByIdErrorBody]`
- **Error**: `DeleteV1TagsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Deleted` | `affiliaterail_com/models/deleted.py` |
| `DeleteV1TagsByIdErrorBody` | `affiliaterail_com/errors/delete_v1_tags_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.tags.get_v1_tags

- **Route**: `GET /v1/tags`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_tags(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `program_id`
- **Params**: `program_id` — query · `limit` — query · `starting_after` — query · `ending_before` — query · `expand` — query `expand[]` · `include` — query `include[]`
- **Returns (parsed)**: `TagList`
- **Returns (raw)**: `ApiResult[TagList, GetV1TagsErrorBody]`
- **Error**: `GetV1TagsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `TagList` | `affiliaterail_com/models/tag_list.py` |
| `GetV1TagsErrorBody` | `affiliaterail_com/errors/get_v1_tags_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.tags.get_v1_tags_by_id

- **Route**: `GET /v1/tags/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_tags_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `TagModel`
- **Returns (raw)**: `ApiResult[TagModel, GetV1TagsByIdErrorBody]`
- **Error**: `GetV1TagsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagModel` | `affiliaterail_com/models/tag_model.py` |
| `GetV1TagsByIdErrorBody` | `affiliaterail_com/errors/get_v1_tags_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.tags.post_v1_tags

- **Route**: `POST /v1/tags`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_tags(body: TagCreate | TagCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `TagModel`
- **Returns (raw)**: `ApiResult[TagModel, PostV1TagsErrorBody]`
- **Error**: `PostV1TagsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagCreate` | `affiliaterail_com/models/tag_create.py` |
| `TagCreateDict` | `affiliaterail_com/models/tag_create.py` |
| `TagModel` | `affiliaterail_com/models/tag_model.py` |
| `PostV1TagsErrorBody` | `affiliaterail_com/errors/post_v1_tags_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.tags.post_v1_tags_by_id

- **Route**: `POST /v1/tags/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_tags_by_id(id_: str, body: TagUpdate | TagUpdateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `TagModel`
- **Returns (raw)**: `ApiResult[TagModel, PostV1TagsByIdErrorBody]`
- **Error**: `PostV1TagsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagUpdate` | `affiliaterail_com/models/tag_update.py` |
| `TagUpdateDict` | `affiliaterail_com/models/tag_update.py` |
| `TagModel` | `affiliaterail_com/models/tag_model.py` |
| `PostV1TagsByIdErrorBody` | `affiliaterail_com/errors/post_v1_tags_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

