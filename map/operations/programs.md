<!-- Generated file — do not edit; regenerated with the SDK. -->

# Programs — operations

Accessor: `client.programs` · Source: `affiliaterail_com/apis/programs.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.programs.get_v1_programs

- **Route**: `GET /v1/programs`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_programs(*, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `starting_after` — query · `ending_before` — query · `include` — query `include[]`
- **Returns (parsed)**: `ProgramList`
- **Returns (raw)**: `ApiResult[ProgramList, GetV1ProgramsErrorBody]`
- **Error**: `GetV1ProgramsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `ProgramList` | `affiliaterail_com/models/program_list.py` |
| `GetV1ProgramsErrorBody` | `affiliaterail_com/errors/get_v1_programs_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.programs.get_v1_programs_by_id

- **Route**: `GET /v1/programs/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_programs_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: IncludeGetV1ProgramsById | IncludeGetV1ProgramsByIdDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `expand` — query `expand[]` · `include` — query `include[]`
- **Returns (parsed)**: `Program`
- **Returns (raw)**: `ApiResult[Program, GetV1ProgramsByIdErrorBody]`
- **Error**: `GetV1ProgramsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `IncludeGetV1ProgramsById` | `affiliaterail_com/models/unions/include_get_v1_programs_by_id.py` |
| `IncludeGetV1ProgramsByIdDict` | `affiliaterail_com/models/unions/include_get_v1_programs_by_id.py` |
| `Program` | `affiliaterail_com/models/program.py` |
| `GetV1ProgramsByIdErrorBody` | `affiliaterail_com/errors/get_v1_programs_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.programs.post_v1_programs_by_id

- **Route**: `POST /v1/programs/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_programs_by_id(id_: str, body: ProgramUpdate | ProgramUpdateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Program`
- **Returns (raw)**: `ApiResult[Program, PostV1ProgramsByIdErrorBody]`
- **Error**: `PostV1ProgramsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProgramUpdate` | `affiliaterail_com/models/program_update.py` |
| `ProgramUpdateDict` | `affiliaterail_com/models/program_update.py` |
| `Program` | `affiliaterail_com/models/program.py` |
| `PostV1ProgramsByIdErrorBody` | `affiliaterail_com/errors/post_v1_programs_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

