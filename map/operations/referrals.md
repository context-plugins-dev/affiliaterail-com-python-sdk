<!-- Generated file — do not edit; regenerated with the SDK. -->

# Referrals — operations

Accessor: `client.referrals` · Source: `affiliaterail_com/apis/referrals.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.referrals.get_v1_referrals

- **Route**: `GET /v1/referrals`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_referrals(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, partner_id: str | None = None, status: StatusAffiliaterailComReferralsApiOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `program_id`
- **Params**: `program_id` — query · `limit` — query · `starting_after` — query · `ending_before` — query · `expand` — query `expand[]` · `include` — query `include[]` · `partner_id` — query · `status` — query
- **Returns (parsed)**: `ReferralList`
- **Returns (raw)**: `ApiResult[ReferralList, GetV1ReferralsErrorBody]`
- **Error**: `GetV1ReferralsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `StatusAffiliaterailComReferralsApiOrStr` | `affiliaterail_com/models/enums/status_affiliaterail_com_referrals_api.py` |
| `ReferralList` | `affiliaterail_com/models/referral_list.py` |
| `GetV1ReferralsErrorBody` | `affiliaterail_com/errors/get_v1_referrals_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.referrals.get_v1_referrals_by_id

- **Route**: `GET /v1/referrals/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_referrals_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `expand` — query `expand[]` · `include` — query `include[]`
- **Returns (parsed)**: `Referral`
- **Returns (raw)**: `ApiResult[Referral, GetV1ReferralsByIdErrorBody]`
- **Error**: `GetV1ReferralsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `Referral` | `affiliaterail_com/models/referral.py` |
| `GetV1ReferralsByIdErrorBody` | `affiliaterail_com/errors/get_v1_referrals_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

