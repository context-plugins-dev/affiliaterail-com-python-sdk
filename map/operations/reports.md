<!-- Generated file — do not edit; regenerated with the SDK. -->

# Reports — operations

Accessor: `client.reports` · Source: `affiliaterail_com/apis/reports.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.reports.get_v1_reports

- **Route**: `GET /v1/reports`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_reports(program_id: str, *, dimension: DimensionOrStr | None = Dimension.PARTNER, from_: str | None = None, to: str | None = None, partner_id: str | None = None, group_id: str | None = None, tag_id: str | None = None, granularity: GranularityOrStr | None = Granularity.MONTH, compare: CompareOrStr | None = Compare.PREVIOUS_PERIOD, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `program_id`
- **Params**: `program_id` — query · `dimension` — query · `from_` — query `from` · `to` — query · `partner_id` — query · `group_id` — query · `tag_id` — query · `granularity` — query · `compare` — query
- **Returns (parsed)**: `Report`
- **Returns (raw)**: `ApiResult[Report, GetV1ReportsErrorBody]`
- **Error**: `GetV1ReportsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DimensionOrStr` | `affiliaterail_com/models/enums/dimension.py` |
| `GranularityOrStr` | `affiliaterail_com/models/enums/granularity.py` |
| `CompareOrStr` | `affiliaterail_com/models/enums/compare.py` |
| `Report` | `affiliaterail_com/models/report.py` |
| `GetV1ReportsErrorBody` | `affiliaterail_com/errors/get_v1_reports_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

