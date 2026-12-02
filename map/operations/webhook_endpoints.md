<!-- Generated file — do not edit; regenerated with the SDK. -->

# WebhookEndpoints — operations

Accessor: `client.webhook_endpoints` · Source: `affiliaterail_com/apis/webhook_endpoints.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.webhook_endpoints.delete_v1_webhook_endpoints_by_id

- **Route**: `DELETE /v1/webhook_endpoints/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def delete_v1_webhook_endpoints_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Deleted`
- **Returns (raw)**: `ApiResult[Deleted, DeleteV1WebhookEndpointsByIdErrorBody]`
- **Error**: `DeleteV1WebhookEndpointsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Deleted` | `affiliaterail_com/models/deleted.py` |
| `DeleteV1WebhookEndpointsByIdErrorBody` | `affiliaterail_com/errors/delete_v1_webhook_endpoints_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.webhook_endpoints.get_v1_webhook_endpoints

- **Route**: `GET /v1/webhook_endpoints`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_webhook_endpoints(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `program_id`
- **Params**: `program_id` — query · `limit` — query · `starting_after` — query · `ending_before` — query · `expand` — query `expand[]` · `include` — query `include[]`
- **Returns (parsed)**: `WebhookEndpointList`
- **Returns (raw)**: `ApiResult[WebhookEndpointList, GetV1WebhookEndpointsErrorBody]`
- **Error**: `GetV1WebhookEndpointsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand` | `affiliaterail_com/models/unions/expand.py` |
| `ExpandDict` | `affiliaterail_com/models/unions/expand.py` |
| `Include` | `affiliaterail_com/models/unions/include.py` |
| `IncludeDict` | `affiliaterail_com/models/unions/include.py` |
| `WebhookEndpointList` | `affiliaterail_com/models/webhook_endpoint_list.py` |
| `GetV1WebhookEndpointsErrorBody` | `affiliaterail_com/errors/get_v1_webhook_endpoints_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.webhook_endpoints.get_v1_webhook_endpoints_by_id

- **Route**: `GET /v1/webhook_endpoints/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_webhook_endpoints_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `WebhookEndpoint`
- **Returns (raw)**: `ApiResult[WebhookEndpoint, GetV1WebhookEndpointsByIdErrorBody]`
- **Error**: `GetV1WebhookEndpointsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WebhookEndpoint` | `affiliaterail_com/models/webhook_endpoint.py` |
| `GetV1WebhookEndpointsByIdErrorBody` | `affiliaterail_com/errors/get_v1_webhook_endpoints_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.webhook_endpoints.get_v1_webhook_endpoints_by_id_deliveries

- **Route**: `GET /v1/webhook_endpoints/{id}/deliveries`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_webhook_endpoints_by_id_deliveries(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `V1WebhookEndpointsDeliveriesResponse`
- **Returns (raw)**: `ApiResult[V1WebhookEndpointsDeliveriesResponse, GetV1WebhookEndpointsByIdDeliveriesErrorBody]`
- **Error**: `GetV1WebhookEndpointsByIdDeliveriesErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1WebhookEndpointsDeliveriesResponse` | `affiliaterail_com/models/v1_webhook_endpoints_deliveries_response.py` |
| `GetV1WebhookEndpointsByIdDeliveriesErrorBody` | `affiliaterail_com/errors/get_v1_webhook_endpoints_by_id_deliveries_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.webhook_endpoints.get_v1_webhook_events

- **Route**: `GET /v1/webhook_events`
- **Auth**: `bearer_auth`
- **Signature**: `def get_v1_webhook_events(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `V1WebhookEventsResponse`
- **Returns (raw)**: `ApiResult[V1WebhookEventsResponse, GetV1WebhookEventsErrorBody]`
- **Error**: `GetV1WebhookEventsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1WebhookEventsResponse` | `affiliaterail_com/models/v1_webhook_events_response.py` |
| `GetV1WebhookEventsErrorBody` | `affiliaterail_com/errors/get_v1_webhook_events_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.webhook_endpoints.post_v1_webhook_deliveries_by_id_replay

- **Route**: `POST /v1/webhook_deliveries/{id}/replay`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_webhook_deliveries_by_id_replay(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `V1WebhookDeliveriesReplayResponse`
- **Returns (raw)**: `ApiResult[V1WebhookDeliveriesReplayResponse, PostV1WebhookDeliveriesByIdReplayErrorBody]`
- **Error**: `PostV1WebhookDeliveriesByIdReplayErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1WebhookDeliveriesReplayResponse` | `affiliaterail_com/models/v1_webhook_deliveries_replay_response.py` |
| `PostV1WebhookDeliveriesByIdReplayErrorBody` | `affiliaterail_com/errors/post_v1_webhook_deliveries_by_id_replay_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.webhook_endpoints.post_v1_webhook_endpoints

- **Route**: `POST /v1/webhook_endpoints`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_webhook_endpoints(body: WebhookEndpointCreate | WebhookEndpointCreateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `WebhookEndpoint`
- **Returns (raw)**: `ApiResult[WebhookEndpoint, PostV1WebhookEndpointsErrorBody]`
- **Error**: `PostV1WebhookEndpointsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WebhookEndpointCreate` | `affiliaterail_com/models/webhook_endpoint_create.py` |
| `WebhookEndpointCreateDict` | `affiliaterail_com/models/webhook_endpoint_create.py` |
| `WebhookEndpoint` | `affiliaterail_com/models/webhook_endpoint.py` |
| `PostV1WebhookEndpointsErrorBody` | `affiliaterail_com/errors/post_v1_webhook_endpoints_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.webhook_endpoints.post_v1_webhook_endpoints_by_id

- **Route**: `POST /v1/webhook_endpoints/{id}`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_webhook_endpoints_by_id(id_: str, body: WebhookEndpointUpdate | WebhookEndpointUpdateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `WebhookEndpoint`
- **Returns (raw)**: `ApiResult[WebhookEndpoint, PostV1WebhookEndpointsByIdErrorBody]`
- **Error**: `PostV1WebhookEndpointsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WebhookEndpointUpdate` | `affiliaterail_com/models/webhook_endpoint_update.py` |
| `WebhookEndpointUpdateDict` | `affiliaterail_com/models/webhook_endpoint_update.py` |
| `WebhookEndpoint` | `affiliaterail_com/models/webhook_endpoint.py` |
| `PostV1WebhookEndpointsByIdErrorBody` | `affiliaterail_com/errors/post_v1_webhook_endpoints_by_id_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.webhook_endpoints.post_v1_webhook_endpoints_by_id_ping

- **Route**: `POST /v1/webhook_endpoints/{id}/ping`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_webhook_endpoints_by_id_ping(id_: str, *, body: V1WebhookEndpointsPingRequest | V1WebhookEndpointsPingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `V1WebhookEndpointsPingResponse`
- **Returns (raw)**: `ApiResult[V1WebhookEndpointsPingResponse, PostV1WebhookEndpointsByIdPingErrorBody]`
- **Error**: `PostV1WebhookEndpointsByIdPingErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1WebhookEndpointsPingRequest` | `affiliaterail_com/models/v1_webhook_endpoints_ping_request.py` |
| `V1WebhookEndpointsPingRequestDict` | `affiliaterail_com/models/v1_webhook_endpoints_ping_request.py` |
| `V1WebhookEndpointsPingResponse` | `affiliaterail_com/models/v1_webhook_endpoints_ping_response.py` |
| `PostV1WebhookEndpointsByIdPingErrorBody` | `affiliaterail_com/errors/post_v1_webhook_endpoints_by_id_ping_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

### client.webhook_endpoints.post_v1_webhook_endpoints_by_id_rotate_secret

- **Route**: `POST /v1/webhook_endpoints/{id}/rotate_secret`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_webhook_endpoints_by_id_rotate_secret(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `WebhookEndpoint`
- **Returns (raw)**: `ApiResult[WebhookEndpoint, PostV1WebhookEndpointsByIdRotateSecretErrorBody]`
- **Error**: `PostV1WebhookEndpointsByIdRotateSecretErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WebhookEndpoint` | `affiliaterail_com/models/webhook_endpoint.py` |
| `PostV1WebhookEndpointsByIdRotateSecretErrorBody` | `affiliaterail_com/errors/post_v1_webhook_endpoints_by_id_rotate_secret_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

