<!-- Generated file — do not edit; regenerated with the SDK. -->

# RecruitAffiliatesWebhooks — operations

Accessor: `client.recruit_affiliates_webhooks` · Source: `affiliaterail_com/apis/recruit_affiliates_webhooks.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.recruit_affiliates_webhooks.delete_v1_finder_webhook_endpoints_by_id

- **Route**: `DELETE /v1/finder/webhook_endpoints/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def delete_v1_finder_webhook_endpoints_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `FinderWebhookDeleted`
- **Returns (raw)**: `ApiResult[FinderWebhookDeleted, DeleteV1FinderWebhookEndpointsByIdErrorBody]`
- **Error**: `DeleteV1FinderWebhookEndpointsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderWebhookDeleted` | `affiliaterail_com/models/finder_webhook_deleted.py` |
| `DeleteV1FinderWebhookEndpointsByIdErrorBody` | `affiliaterail_com/errors/delete_v1_finder_webhook_endpoints_by_id_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_webhooks.get_v1_finder_webhook_endpoints

- **Route**: `GET /v1/finder/webhook_endpoints`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_webhook_endpoints(*, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `cursor` — query
- **Returns (parsed)**: `FinderWebhookEndpointPage`
- **Returns (raw)**: `ApiResult[FinderWebhookEndpointPage, GetV1FinderWebhookEndpointsErrorBody]`
- **Error**: `GetV1FinderWebhookEndpointsErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderWebhookEndpointPage` | `affiliaterail_com/models/finder_webhook_endpoint_page.py` |
| `GetV1FinderWebhookEndpointsErrorBody` | `affiliaterail_com/errors/get_v1_finder_webhook_endpoints_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_webhooks.get_v1_finder_webhook_endpoints_by_id

- **Route**: `GET /v1/finder/webhook_endpoints/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_webhook_endpoints_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `FinderWebhookEndpoint`
- **Returns (raw)**: `ApiResult[FinderWebhookEndpoint, GetV1FinderWebhookEndpointsByIdErrorBody]`
- **Error**: `GetV1FinderWebhookEndpointsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderWebhookEndpoint` | `affiliaterail_com/models/finder_webhook_endpoint.py` |
| `GetV1FinderWebhookEndpointsByIdErrorBody` | `affiliaterail_com/errors/get_v1_finder_webhook_endpoints_by_id_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_webhooks.get_v1_finder_webhook_endpoints_by_id_deliveries

- **Route**: `GET /v1/finder/webhook_endpoints/{id}/deliveries`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_finder_webhook_endpoints_by_id_deliveries(id_: str, *, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `limit` — query · `cursor` — query
- **Returns (parsed)**: `FinderWebhookDeliveryPage`
- **Returns (raw)**: `ApiResult[FinderWebhookDeliveryPage, GetV1FinderWebhookEndpointsByIdDeliveriesErrorBody]`
- **Error**: `GetV1FinderWebhookEndpointsByIdDeliveriesErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderWebhookDeliveryPage` | `affiliaterail_com/models/finder_webhook_delivery_page.py` |
| `GetV1FinderWebhookEndpointsByIdDeliveriesErrorBody` | `affiliaterail_com/errors/get_v1_finder_webhook_endpoints_by_id_deliveries_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_webhooks.post_v1_finder_webhook_deliveries_by_id_replay

- **Route**: `POST /v1/finder/webhook_deliveries/{id}/replay`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_webhook_deliveries_by_id_replay(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `FinderWebhookReplay`
- **Returns (raw)**: `ApiResult[FinderWebhookReplay, PostV1FinderWebhookDeliveriesByIdReplayErrorBody]`
- **Error**: `PostV1FinderWebhookDeliveriesByIdReplayErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderWebhookReplay` | `affiliaterail_com/models/finder_webhook_replay.py` |
| `PostV1FinderWebhookDeliveriesByIdReplayErrorBody` | `affiliaterail_com/errors/post_v1_finder_webhook_deliveries_by_id_replay_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_webhooks.post_v1_finder_webhook_endpoints

- **Route**: `POST /v1/finder/webhook_endpoints`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_webhook_endpoints(body: FinderWebhookEndpointCreate | FinderWebhookEndpointCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `FinderWebhookEndpointWithSecret`
- **Returns (raw)**: `ApiResult[FinderWebhookEndpointWithSecret, PostV1FinderWebhookEndpointsErrorBody]`
- **Error**: `PostV1FinderWebhookEndpointsErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderWebhookEndpointCreate` | `affiliaterail_com/models/finder_webhook_endpoint_create.py` |
| `FinderWebhookEndpointCreateDict` | `affiliaterail_com/models/finder_webhook_endpoint_create.py` |
| `FinderWebhookEndpointWithSecret` | `affiliaterail_com/models/finder_webhook_endpoint_with_secret.py` |
| `PostV1FinderWebhookEndpointsErrorBody` | `affiliaterail_com/errors/post_v1_finder_webhook_endpoints_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_webhooks.post_v1_finder_webhook_endpoints_by_id

- **Route**: `POST /v1/finder/webhook_endpoints/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_webhook_endpoints_by_id(id_: str, body: FinderWebhookEndpointUpdate | FinderWebhookEndpointUpdateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `FinderWebhookEndpoint`
- **Returns (raw)**: `ApiResult[FinderWebhookEndpoint, PostV1FinderWebhookEndpointsByIdErrorBody]`
- **Error**: `PostV1FinderWebhookEndpointsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderWebhookEndpointUpdate` | `affiliaterail_com/models/finder_webhook_endpoint_update.py` |
| `FinderWebhookEndpointUpdateDict` | `affiliaterail_com/models/finder_webhook_endpoint_update.py` |
| `FinderWebhookEndpoint` | `affiliaterail_com/models/finder_webhook_endpoint.py` |
| `PostV1FinderWebhookEndpointsByIdErrorBody` | `affiliaterail_com/errors/post_v1_finder_webhook_endpoints_by_id_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_webhooks.post_v1_finder_webhook_endpoints_by_id_rotate_secret

- **Route**: `POST /v1/finder/webhook_endpoints/{id}/rotate_secret`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_webhook_endpoints_by_id_rotate_secret(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `FinderWebhookEndpointWithSecret`
- **Returns (raw)**: `ApiResult[FinderWebhookEndpointWithSecret, PostV1FinderWebhookEndpointsByIdRotateSecretErrorBody]`
- **Error**: `PostV1FinderWebhookEndpointsByIdRotateSecretErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderWebhookEndpointWithSecret` | `affiliaterail_com/models/finder_webhook_endpoint_with_secret.py` |
| `PostV1FinderWebhookEndpointsByIdRotateSecretErrorBody` | `affiliaterail_com/errors/post_v1_finder_webhook_endpoints_by_id_rotate_secret_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

### client.recruit_affiliates_webhooks.post_v1_finder_webhook_endpoints_by_id_test

- **Route**: `POST /v1/finder/webhook_endpoints/{id}/test`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_finder_webhook_endpoints_by_id_test(id_: str, *, body: FinderWebhookTest | FinderWebhookTestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `FinderWebhookTestResult`
- **Returns (raw)**: `ApiResult[FinderWebhookTestResult, PostV1FinderWebhookEndpointsByIdTestErrorBody]`
- **Error**: `PostV1FinderWebhookEndpointsByIdTestErrorBody` — **Case A (typed)**
- **Error arms**: `FinderError` [400, 401, 402, 403, 404, 409, 422, 429, 501] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FinderWebhookTest` | `affiliaterail_com/models/finder_webhook_test.py` |
| `FinderWebhookTestDict` | `affiliaterail_com/models/finder_webhook_test.py` |
| `FinderWebhookTestResult` | `affiliaterail_com/models/finder_webhook_test_result.py` |
| `PostV1FinderWebhookEndpointsByIdTestErrorBody` | `affiliaterail_com/errors/post_v1_finder_webhook_endpoints_by_id_test_error.py` |
| `FinderError` | `affiliaterail_com/models/finder_error.py` |

