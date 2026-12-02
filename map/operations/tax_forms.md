<!-- Generated file — do not edit; regenerated with the SDK. -->

# TaxForms — operations

Accessor: `client.tax_forms` · Source: `affiliaterail_com/apis/tax_forms.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tax_forms.get_v1_tax_form_statuses

- **Route**: `GET /v1/tax_form_statuses`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_tax_form_statuses(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, partner_id: str | None = None, status: StatusAffiliaterailComTaxFormsApiOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `program_id`
- **Params**: `program_id` — query · `limit` — query · `starting_after` — query · `ending_before` — query · `expand` — query `expand[]` · `include` — query `include[]` · `partner_id` — query · `status` — query
- **Returns (parsed)**: `TaxFormStatusList`
- **Returns (raw)**: `ApiResult[TaxFormStatusList, GetV1TaxFormStatusesErrorBody]`
- **Error**: `GetV1TaxFormStatusesErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `StatusAffiliaterailComTaxFormsApiOrStr` | `affiliaterail_com/models/enums/status_affiliaterail_com_tax_forms_api.py` |
| `TaxFormStatusList` | `affiliaterail_com/models/tax_form_status_list.py` |
| `GetV1TaxFormStatusesErrorBody` | `affiliaterail_com/errors/get_v1_tax_form_statuses_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.tax_forms.get_v1_tax_form_statuses_by_id

- **Route**: `GET /v1/tax_form_statuses/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_tax_form_statuses_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `expand` — query `expand[]` · `include` — query `include[]`
- **Returns (parsed)**: `TaxFormStatus`
- **Returns (raw)**: `ApiResult[TaxFormStatus, GetV1TaxFormStatusesByIdErrorBody]`
- **Error**: `GetV1TaxFormStatusesByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `TaxFormStatus` | `affiliaterail_com/models/tax_form_status.py` |
| `GetV1TaxFormStatusesByIdErrorBody` | `affiliaterail_com/errors/get_v1_tax_form_statuses_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

