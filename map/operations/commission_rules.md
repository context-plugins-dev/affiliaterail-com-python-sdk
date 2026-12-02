<!-- Generated file — do not edit; regenerated with the SDK. -->

# CommissionRules — operations

Accessor: `client.commission_rules` · Source: `affiliaterail_com/apis/commission_rules.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.commission_rules.delete_v1_rules_by_id

- **Route**: `DELETE /v1/rules/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def delete_v1_rules_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Deleted`
- **Returns (raw)**: `ApiResult[Deleted, DeleteV1RulesByIdErrorBody]`
- **Error**: `DeleteV1RulesByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Deleted` | `affiliaterail_com/models/deleted.py` |
| `DeleteV1RulesByIdErrorBody` | `affiliaterail_com/errors/delete_v1_rules_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.commission_rules.get_v1_rules

- **Route**: `GET /v1/rules`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_rules(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, status: StatusAffiliaterailComCommissionRulesApiOrStr | None = None, group_id: str | None = None, partner_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `program_id`
- **Params**: `program_id` — query · `limit` — query · `starting_after` — query · `ending_before` — query · `expand` — query `expand[]` · `include` — query `include[]` · `status` — query · `group_id` — query · `partner_id` — query
- **Returns (parsed)**: `RuleList`
- **Returns (raw)**: `ApiResult[RuleList, GetV1RulesErrorBody]`
- **Error**: `GetV1RulesErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `StatusAffiliaterailComCommissionRulesApiOrStr` | `affiliaterail_com/models/enums/status_affiliaterail_com_commission_rules_api.py` |
| `RuleList` | `affiliaterail_com/models/rule_list.py` |
| `GetV1RulesErrorBody` | `affiliaterail_com/errors/get_v1_rules_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.commission_rules.get_v1_rules_by_id

- **Route**: `GET /v1/rules/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_rules_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `expand` — query `expand[]` · `include` — query `include[]`
- **Returns (parsed)**: `Rule`
- **Returns (raw)**: `ApiResult[Rule, GetV1RulesByIdErrorBody]`
- **Error**: `GetV1RulesByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `Rule` | `affiliaterail_com/models/rule.py` |
| `GetV1RulesByIdErrorBody` | `affiliaterail_com/errors/get_v1_rules_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.commission_rules.get_v1_rules_by_id_revisions

- **Route**: `GET /v1/rules/{id}/revisions`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_rules_by_id_revisions(id_: str, *, limit: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `limit` — query
- **Returns (parsed)**: `RuleRevisionList`
- **Returns (raw)**: `ApiResult[RuleRevisionList, GetV1RulesByIdRevisionsErrorBody]`
- **Error**: `GetV1RulesByIdRevisionsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RuleRevisionList` | `affiliaterail_com/models/rule_revision_list.py` |
| `GetV1RulesByIdRevisionsErrorBody` | `affiliaterail_com/errors/get_v1_rules_by_id_revisions_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.commission_rules.post_v1_rules

- **Route**: `POST /v1/rules`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_rules(body: RuleCreate | RuleCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Rule`
- **Returns (raw)**: `ApiResult[Rule, PostV1RulesErrorBody]`
- **Error**: `PostV1RulesErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RuleCreate` | `affiliaterail_com/models/rule_create.py` |
| `RuleCreateDict` | `affiliaterail_com/models/rule_create.py` |
| `Rule` | `affiliaterail_com/models/rule.py` |
| `PostV1RulesErrorBody` | `affiliaterail_com/errors/post_v1_rules_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.commission_rules.post_v1_rules_by_id

- **Route**: `POST /v1/rules/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_rules_by_id(id_: str, body: RuleUpdate | RuleUpdateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Rule`
- **Returns (raw)**: `ApiResult[Rule, PostV1RulesByIdErrorBody]`
- **Error**: `PostV1RulesByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RuleUpdate` | `affiliaterail_com/models/rule_update.py` |
| `RuleUpdateDict` | `affiliaterail_com/models/rule_update.py` |
| `Rule` | `affiliaterail_com/models/rule.py` |
| `PostV1RulesByIdErrorBody` | `affiliaterail_com/errors/post_v1_rules_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

