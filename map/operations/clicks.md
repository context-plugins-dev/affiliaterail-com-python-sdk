<!-- Generated file — do not edit; regenerated with the SDK. -->

# Clicks — operations

Accessor: `client.clicks` · Source: `affiliaterail_com/apis/clicks.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.clicks.get_v1_clicks

- **Route**: `GET /v1/clicks`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_clicks(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, partner_id: str | None = None, link_id: str | None = None, referral_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `program_id`
- **Params**: `program_id` — query · `limit` — query · `starting_after` — query · `ending_before` — query · `expand` — query `expand[]` · `include` — query `include[]` · `partner_id` — query · `link_id` — query · `referral_id` — query
- **Returns (parsed)**: `ClickList`
- **Returns (raw)**: `ApiResult[ClickList, GetV1ClicksErrorBody]`
- **Error**: `GetV1ClicksErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `ClickList` | `affiliaterail_com/models/click_list.py` |
| `GetV1ClicksErrorBody` | `affiliaterail_com/errors/get_v1_clicks_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.clicks.get_v1_clicks_by_id

- **Route**: `GET /v1/clicks/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_clicks_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `expand` — query `expand[]` · `include` — query `include[]`
- **Returns (parsed)**: `Click`
- **Returns (raw)**: `ApiResult[Click, GetV1ClicksByIdErrorBody]`
- **Error**: `GetV1ClicksByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `Click` | `affiliaterail_com/models/click.py` |
| `GetV1ClicksByIdErrorBody` | `affiliaterail_com/errors/get_v1_clicks_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.clicks.post_v1_clicks

- **Route**: `POST /v1/clicks`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_clicks(body: ClickCreate | ClickCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Click`
- **Returns (raw)**: `ApiResult[Click, PostV1ClicksErrorBody]`
- **Error**: `PostV1ClicksErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ClickCreate` | `affiliaterail_com/models/click_create.py` |
| `ClickCreateDict` | `affiliaterail_com/models/click_create.py` |
| `Click` | `affiliaterail_com/models/click.py` |
| `PostV1ClicksErrorBody` | `affiliaterail_com/errors/post_v1_clicks_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

