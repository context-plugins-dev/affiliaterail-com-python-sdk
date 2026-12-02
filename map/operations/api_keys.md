<!-- Generated file — do not edit; regenerated with the SDK. -->

# ApiKeys — operations

Accessor: `client.api_keys` · Source: `affiliaterail_com/apis/api_keys.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.api_keys.post_v1_inbound_signing

- **Route**: `POST /v1/inbound_signing`
- **Auth**: `bearer_auth`
- **Signature**: `def post_v1_inbound_signing(body: InboundSigningUpdate | InboundSigningUpdateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `InboundSigning`
- **Returns (raw)**: `ApiResult[InboundSigning, PostV1InboundSigningErrorBody]`
- **Error**: `PostV1InboundSigningErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 403, 404, 422, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InboundSigningUpdate` | `affiliaterail_com/models/inbound_signing_update.py` |
| `InboundSigningUpdateDict` | `affiliaterail_com/models/inbound_signing_update.py` |
| `InboundSigning` | `affiliaterail_com/models/inbound_signing.py` |
| `PostV1InboundSigningErrorBody` | `affiliaterail_com/errors/post_v1_inbound_signing_error.py` |
| `Error` | `affiliaterail_com/models/error.py` |

