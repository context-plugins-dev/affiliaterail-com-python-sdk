# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AffiliaterailComClient](affiliaterail_com/client.py)

## ApiKeys

> Source: [ApiKeys](affiliaterail_com/apis/api_keys.py)

<details>
<summary><code>def post_v1_inbound_signing(body: InboundSigningUpdate | InboundSigningUpdateDict, *, request_options: RequestOptionsOrDict | None = None) -> InboundSigning</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Applies to the key making the call. With `required: true`, every later request with this key must carry a valid `Rail-Signature` header: `t=,v1=` where the secret is the full API key string. Five-minute tolerance. `required: false` turns the requirement off; a signature sent voluntarily is always verified either way.

**Scope:** `write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.api_keys.post_v1_inbound_signing(InboundSigningUpdate(required=True))
    # TODO: Handle 'response' of type InboundSigning
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1InboundSigningErrorBody
```

**Async**

```python
try:
    response = await async_client.api_keys.post_v1_inbound_signing(InboundSigningUpdate(required=True))
    # TODO: Handle 'response' of type InboundSigning
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1InboundSigningErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[InboundSigningUpdate](affiliaterail_com/models/inbound_signing_update.py) \| [InboundSigningUpdateDict](affiliaterail_com/models/inbound_signing_update.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[InboundSigning](affiliaterail_com/models/inbound_signing.py)</code> -- The setting as stored

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1InboundSigningErrorBody](affiliaterail_com/errors/post_v1_inbound_signing_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Applications

> Source: [Applications](affiliaterail_com/apis/applications.py)

<details>
<summary><code>def get_v1_applications(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, status: StatusOrStr | None = None, partner_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApplicationList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A real object with history: who applied, when, what they answered, who decided and why.

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.applications.get_v1_applications("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type ApplicationList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1ApplicationsErrorBody
```

**Async**

```python
try:
    response = await async_client.applications.get_v1_applications("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type ApplicationList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1ApplicationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>program_id</code> | <code>str</code> | Required on every list |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>starting_after</code> | <code>str \| None</code> | Object id; returns the page after it (older)<br>**Default**: <code>None</code> |
| <code>ending_before</code> | <code>str \| None</code> | Object id; returns the page before it (newer)<br>**Default**: <code>None</code> |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: partner, group<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusOrStr](affiliaterail_com/models/enums/status.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>partner_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApplicationList](affiliaterail_com/models/application_list.py)</code> -- Applications

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1ApplicationsErrorBody](affiliaterail_com/errors/get_v1_applications_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_applications_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Application</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.applications.get_v1_applications_by_id("app_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Application
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1ApplicationsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.applications.get_v1_applications_by_id("app_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Application
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1ApplicationsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`app_…`) |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: partner, group<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Application](affiliaterail_com/models/application.py)</code> -- The application

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1ApplicationsByIdErrorBody](affiliaterail_com/errors/get_v1_applications_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_applications_by_id_approve(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Application</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The partner becomes active, the reviewer and time are recorded, `application.approved` and `affiliate.confirmed` fire, and the applicant gets the approval email with your overrides and sending domain. Refused when the application was already decided, or when your plan's revenue meter blocks new approvals.

**Scope:** `partners:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.applications.post_v1_applications_by_id_approve("app_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Application
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1ApplicationsByIdApproveErrorBody
```

**Async**

```python
try:
    response = await async_client.applications.post_v1_applications_by_id_approve("app_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Application
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1ApplicationsByIdApproveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`app_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Application](affiliaterail_com/models/application.py)</code> -- The approved application

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1ApplicationsByIdApproveErrorBody](affiliaterail_com/errors/post_v1_applications_by_id_approve_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_applications_by_id_reject(id_: str, *, body: ApplicationReject | ApplicationRejectDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Application</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The partner is declined and told why: your `reason` reaches them word for word, and a blank one falls back to the program's default sentence. `application.rejected` fires.

**Scope:** `partners:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.applications.post_v1_applications_by_id_reject("app_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Application
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1ApplicationsByIdRejectErrorBody
```

**Async**

```python
try:
    response = await async_client.applications.post_v1_applications_by_id_reject("app_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Application
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1ApplicationsByIdRejectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`app_…`) |
| <code>body</code> | <code>[ApplicationReject](affiliaterail_com/models/application_reject.py) \| [ApplicationRejectDict](affiliaterail_com/models/application_reject.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Application](affiliaterail_com/models/application.py)</code> -- The rejected application

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1ApplicationsByIdRejectErrorBody](affiliaterail_com/errors/post_v1_applications_by_id_reject_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Balances

> Source: [Balances](affiliaterail_com/apis/balances.py)

<details>
<summary><code>def get_v1_balances(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, partner_id: str | None = None, currency: str | None = None, request_options: RequestOptionsOrDict | None = None) -> BalanceList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

One row per partner per currency: `pending_minor` (earned, inside the hold), `due_minor` (payable now), `paid_minor` (sent). Ordered by partner then currency; the cursor is a balance id.

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.balances.get_v1_balances("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type BalanceList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1BalancesErrorBody
```

**Async**

```python
try:
    response = await async_client.balances.get_v1_balances("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type BalanceList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1BalancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>program_id</code> | <code>str</code> | Required on every list |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>starting_after</code> | <code>str \| None</code> | Object id; returns the page after it (older)<br>**Default**: <code>None</code> |
| <code>ending_before</code> | <code>str \| None</code> | Object id; returns the page before it (newer)<br>**Default**: <code>None</code> |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: partner<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>partner_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>currency</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BalanceList](affiliaterail_com/models/balance_list.py)</code> -- Balances

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1BalancesErrorBody](affiliaterail_com/errors/get_v1_balances_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_balances_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Balance</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.balances.get_v1_balances_by_id("bal_part_7uSyy9FqVLCFWrdPeZaK_USD")
    # TODO: Handle 'response' of type Balance
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1BalancesByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.balances.get_v1_balances_by_id("bal_part_7uSyy9FqVLCFWrdPeZaK_USD")
    # TODO: Handle 'response' of type Balance
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1BalancesByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Value sent with the request. |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: partner<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Balance](affiliaterail_com/models/balance.py)</code> -- The balance

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1BalancesByIdErrorBody](affiliaterail_com/errors/get_v1_balances_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Clicks

> Source: [Clicks](affiliaterail_com/apis/clicks.py)

<details>
<summary><code>def get_v1_clicks(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, partner_id: str | None = None, link_id: str | None = None, referral_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ClickList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.clicks.get_v1_clicks("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type ClickList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1ClicksErrorBody
```

**Async**

```python
try:
    response = await async_client.clicks.get_v1_clicks("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type ClickList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1ClicksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>program_id</code> | <code>str</code> | Required on every list |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>starting_after</code> | <code>str \| None</code> | Object id; returns the page after it (older)<br>**Default**: <code>None</code> |
| <code>ending_before</code> | <code>str \| None</code> | Object id; returns the page before it (newer)<br>**Default**: <code>None</code> |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: partner, link, referral<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>partner_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>link_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>referral_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ClickList](affiliaterail_com/models/click_list.py)</code> -- Clicks

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1ClicksErrorBody](affiliaterail_com/errors/get_v1_clicks_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_clicks_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Click</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.clicks.get_v1_clicks_by_id("clk_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Click
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1ClicksByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.clicks.get_v1_clicks_by_id("clk_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Click
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1ClicksByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`clk_…`) |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: partner, link, referral<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Click](affiliaterail_com/models/click.py)</code> -- The click

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1ClicksByIdErrorBody](affiliaterail_com/errors/get_v1_clicks_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_clicks(body: ClickCreate | ClickCreateDict, *, request_options: RequestOptionsOrDict | None = None) -> Click</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Server-side tracking: the same resolution `rail.js` uses (handle first, then custom link values). An unknown value is a 404, not a silent drop. The same `visitor_token` across clicks joins one referral.

**Scope:** `commissions:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.clicks.post_v1_clicks(
        ClickCreate(
            program_id="some example string",
            value="some example string",
            landing_url="https://example.com",
            visitor_token="some example string",
        ),
    )
    # TODO: Handle 'response' of type Click
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1ClicksErrorBody
```

**Async**

```python
try:
    response = await async_client.clicks.post_v1_clicks(
        ClickCreate(
            program_id="some example string",
            value="some example string",
            landing_url="https://example.com",
            visitor_token="some example string",
        ),
    )
    # TODO: Handle 'response' of type Click
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1ClicksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ClickCreate](affiliaterail_com/models/click_create.py) \| [ClickCreateDict](affiliaterail_com/models/click_create.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Click](affiliaterail_com/models/click.py)</code> -- The click, attached to its referral

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1ClicksErrorBody](affiliaterail_com/errors/post_v1_clicks_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CommissionRules

> Source: [CommissionRules](affiliaterail_com/apis/commission_rules.py)

<details>
<summary><code>def delete_v1_rules_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Deleted</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Commissions it produced keep their `rule_id` for the audit trail.

**Scope:** `commissions:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.commission_rules.delete_v1_rules_by_id("flw_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Deleted
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteV1RulesByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.commission_rules.delete_v1_rules_by_id("flw_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Deleted
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteV1RulesByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`flw_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Deleted](affiliaterail_com/models/deleted.py)</code> -- Deleted

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[DeleteV1RulesByIdErrorBody](affiliaterail_com/errors/delete_v1_rules_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_rules(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, status: StatusAffiliaterailComCommissionRulesApiOrStr | None = None, group_id: str | None = None, partner_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> RuleList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Ordered by `priority` then specificity (partner beats group beats program-wide). Each rule carries its ordered `branches`; the first matching branch wins, falling back to the rule's own rate.

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.commission_rules.get_v1_rules("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type RuleList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1RulesErrorBody
```

**Async**

```python
try:
    response = await async_client.commission_rules.get_v1_rules("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type RuleList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1RulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>program_id</code> | <code>str</code> | Required on every list |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>starting_after</code> | <code>str \| None</code> | Object id; returns the page after it (older)<br>**Default**: <code>None</code> |
| <code>ending_before</code> | <code>str \| None</code> | Object id; returns the page before it (newer)<br>**Default**: <code>None</code> |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: group, partner<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusAffiliaterailComCommissionRulesApiOrStr](affiliaterail_com/models/enums/status_affiliaterail_com_commission_rules_api.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>group_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>partner_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RuleList](affiliaterail_com/models/rule_list.py)</code> -- Commission rules

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1RulesErrorBody](affiliaterail_com/errors/get_v1_rules_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_rules_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Rule</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.commission_rules.get_v1_rules_by_id("flw_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Rule
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1RulesByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.commission_rules.get_v1_rules_by_id("flw_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Rule
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1RulesByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`flw_…`) |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: group, partner<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Rule](affiliaterail_com/models/rule.py)</code> -- The rule

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1RulesByIdErrorBody](affiliaterail_com/errors/get_v1_rules_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_rules_by_id_revisions(id_: str, *, limit: str | None = None, request_options: RequestOptionsOrDict | None = None) -> RuleRevisionList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Every version this rule has been in, newest first. A revision holds the rule as it stood BEFORE one edit, so the revisions plus the live rule are its whole history: `created_at` is the moment that version stopped being true, and the version before it ran until then. A rule nobody has edited has no revisions. Rate changes here are forward-only and are never grandfathered, so this is a record and not an undo.

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.commission_rules.get_v1_rules_by_id_revisions("flw_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type RuleRevisionList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1RulesByIdRevisionsErrorBody
```

**Async**

```python
try:
    response = await async_client.commission_rules.get_v1_rules_by_id_revisions("flw_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type RuleRevisionList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1RulesByIdRevisionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`flw_…`) |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RuleRevisionList](affiliaterail_com/models/rule_revision_list.py)</code> -- Revisions, newest first

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1RulesByIdRevisionsErrorBody](affiliaterail_com/errors/get_v1_rules_by_id_revisions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_rules(body: RuleCreate | RuleCreateDict, *, request_options: RequestOptionsOrDict | None = None) -> Rule</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Counts against the plan's commission-rule quota. Scope to a group or a partner, not both.

**Scope:** `commissions:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.commission_rules.post_v1_rules(
        RuleCreate(program_id="some example string", name="some example string")
    )
    # TODO: Handle 'response' of type Rule
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1RulesErrorBody
```

**Async**

```python
try:
    response = await async_client.commission_rules.post_v1_rules(
        RuleCreate(program_id="some example string", name="some example string")
    )
    # TODO: Handle 'response' of type Rule
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1RulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RuleCreate](affiliaterail_com/models/rule_create.py) \| [RuleCreateDict](affiliaterail_com/models/rule_create.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Rule](affiliaterail_com/models/rule.py)</code> -- The new rule

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1RulesErrorBody](affiliaterail_com/errors/post_v1_rules_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_rules_by_id(id_: str, body: RuleUpdate | RuleUpdateDict, *, request_options: RequestOptionsOrDict | None = None) -> Rule</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send the whole rule. `branches` replaces the list: branches with an `id` are kept (and the commissions citing them keep pointing at them), the rest are created, omitted ones are deleted.

**Scope:** `commissions:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.commission_rules.post_v1_rules_by_id("flw_7uSyy9FqVLCFWrdPeZaK", RuleUpdate())
    # TODO: Handle 'response' of type Rule
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1RulesByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.commission_rules.post_v1_rules_by_id("flw_7uSyy9FqVLCFWrdPeZaK", RuleUpdate())
    # TODO: Handle 'response' of type Rule
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1RulesByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`flw_…`) |
| <code>body</code> | <code>[RuleUpdate](affiliaterail_com/models/rule_update.py) \| [RuleUpdateDict](affiliaterail_com/models/rule_update.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Rule](affiliaterail_com/models/rule.py)</code> -- The updated rule

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1RulesByIdErrorBody](affiliaterail_com/errors/post_v1_rules_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Commissions

> Source: [Commissions](affiliaterail_com/apis/commissions.py)

<details>
<summary><code>def get_v1_commissions(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, partner_id: str | None = None, status: StatusAffiliaterailComCommissionsApiOrStr | None = None, sale_id: str | None = None, payout_id: str | None = None, kind: KindOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> CommissionList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Every commission says which rule and which branch produced it.

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.commissions.get_v1_commissions("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type CommissionList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1CommissionsErrorBody
```

**Async**

```python
try:
    response = await async_client.commissions.get_v1_commissions("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type CommissionList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1CommissionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>program_id</code> | <code>str</code> | Required on every list |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>starting_after</code> | <code>str \| None</code> | Object id; returns the page after it (older)<br>**Default**: <code>None</code> |
| <code>ending_before</code> | <code>str \| None</code> | Object id; returns the page before it (newer)<br>**Default**: <code>None</code> |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: partner, customer, sale, payout, rule<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>partner_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusAffiliaterailComCommissionsApiOrStr](affiliaterail_com/models/enums/status_affiliaterail_com_commissions_api.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>sale_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>payout_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>kind</code> | <code>[KindOrStr](affiliaterail_com/models/enums/kind.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CommissionList](affiliaterail_com/models/commission_list.py)</code> -- Commissions

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1CommissionsErrorBody](affiliaterail_com/errors/get_v1_commissions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_commissions_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Commission</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.commissions.get_v1_commissions_by_id("com_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Commission
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1CommissionsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.commissions.get_v1_commissions_by_id("com_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Commission
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1CommissionsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`com_…`) |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: partner, customer, sale, payout, rule<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Commission](affiliaterail_com/models/commission.py)</code> -- The commission

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1CommissionsByIdErrorBody](affiliaterail_com/errors/get_v1_commissions_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_commissions_maturing(program_id: str, from_: str, to: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, partner_id: str | None = None, status: StatusGetV1CommissionsMaturingOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> MaturingCommissionList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Commissions whose `mature_at` falls inside the inclusive range, oldest first, straight off the maturity index. This answers the most common partner question, when am I paid: `approved` commissions become payable at `mature_at`; `pending` ones still need approval first, so filter by `status` when you only want the certain money. Amounts are integer minor units with their currency, as everywhere.

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.commissions.get_v1_commissions_maturing(
        "prg_7uSyy9FqVLCFWrdPeZaK", "some example string", "some example string", limit="25"
    )
    # TODO: Handle 'response' of type MaturingCommissionList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1CommissionsMaturingErrorBody
```

**Async**

```python
try:
    response = await async_client.commissions.get_v1_commissions_maturing(
        "prg_7uSyy9FqVLCFWrdPeZaK", "some example string", "some example string", limit="25"
    )
    # TODO: Handle 'response' of type MaturingCommissionList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1CommissionsMaturingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>program_id</code> | <code>str</code> | Required on every list |
| <code>from_</code> | <code>str</code> | ISO-8601, inclusive. Required. |
| <code>to</code> | <code>str</code> | ISO-8601, inclusive. Required. |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>starting_after</code> | <code>str \| None</code> | Object id; returns the page after it (older)<br>**Default**: <code>None</code> |
| <code>ending_before</code> | <code>str \| None</code> | Object id; returns the page before it (newer)<br>**Default**: <code>None</code> |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: partner, customer, sale, payout, rule<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>partner_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusGetV1CommissionsMaturingOrStr](affiliaterail_com/models/enums/status_get_v1_commissions_maturing.py) \| None</code> | Default: both<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[MaturingCommissionList](affiliaterail_com/models/maturing_commission_list.py)</code> -- Commissions in maturity order

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1CommissionsMaturingErrorBody](affiliaterail_com/errors/get_v1_commissions_maturing_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_commissions(body: CommissionCreate | CommissionCreateDict, *, request_options: RequestOptionsOrDict | None = None) -> Commission</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A commission the engine did not produce: a bonus, or a missed referral attached to a sale. Approved on creation, held for the program's holding period, audited with your reason.

**Scope:** `commissions:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.commissions.post_v1_commissions(
        CommissionCreate(
            program_id="some example string",
            partner_id="some example string",
            amount_minor=1,
            reason="some example string",
        ),
    )
    # TODO: Handle 'response' of type Commission
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1CommissionsErrorBody
```

**Async**

```python
try:
    response = await async_client.commissions.post_v1_commissions(
        CommissionCreate(
            program_id="some example string",
            partner_id="some example string",
            amount_minor=1,
            reason="some example string",
        ),
    )
    # TODO: Handle 'response' of type Commission
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1CommissionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CommissionCreate](affiliaterail_com/models/commission_create.py) \| [CommissionCreateDict](affiliaterail_com/models/commission_create.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Commission](affiliaterail_com/models/commission.py)</code> -- The new commission

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1CommissionsErrorBody](affiliaterail_com/errors/post_v1_commissions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_commissions_by_id_approve(id_: str, *, body: CommissionDecision | CommissionDecisionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Commission</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

`pending` -> `approved`, or straight to `due` when the holding period has already run. Anything else is refused with the reason.

**Scope:** `commissions:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.commissions.post_v1_commissions_by_id_approve("com_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Commission
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1CommissionsByIdApproveErrorBody
```

**Async**

```python
try:
    response = await async_client.commissions.post_v1_commissions_by_id_approve("com_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Commission
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1CommissionsByIdApproveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`com_…`) |
| <code>body</code> | <code>[CommissionDecision](affiliaterail_com/models/commission_decision.py) \| [CommissionDecisionDict](affiliaterail_com/models/commission_decision.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Commission](affiliaterail_com/models/commission.py)</code> -- The commission

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1CommissionsByIdApproveErrorBody](affiliaterail_com/errors/post_v1_commissions_by_id_approve_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_commissions_by_id_reject(id_: str, body: CommissionReject | CommissionRejectDict, *, request_options: RequestOptionsOrDict | None = None) -> Commission</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Unpaid only. The reason is required and lands in the audit log and the partner's view.

**Scope:** `commissions:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.commissions.post_v1_commissions_by_id_reject(
        "com_7uSyy9FqVLCFWrdPeZaK", CommissionReject(reason="some example string")
    )
    # TODO: Handle 'response' of type Commission
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1CommissionsByIdRejectErrorBody
```

**Async**

```python
try:
    response = await async_client.commissions.post_v1_commissions_by_id_reject(
        "com_7uSyy9FqVLCFWrdPeZaK", CommissionReject(reason="some example string")
    )
    # TODO: Handle 'response' of type Commission
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1CommissionsByIdRejectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`com_…`) |
| <code>body</code> | <code>[CommissionReject](affiliaterail_com/models/commission_reject.py) \| [CommissionRejectDict](affiliaterail_com/models/commission_reject.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Commission](affiliaterail_com/models/commission.py)</code> -- The commission

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1CommissionsByIdRejectErrorBody](affiliaterail_com/errors/post_v1_commissions_by_id_reject_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Coupons

> Source: [Coupons](affiliaterail_com/apis/coupons.py)

<details>
<summary><code>def delete_v1_coupons_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Deleted</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `partners:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.coupons.delete_v1_coupons_by_id("cpn_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Deleted
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteV1CouponsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.coupons.delete_v1_coupons_by_id("cpn_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Deleted
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteV1CouponsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`cpn_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Deleted](affiliaterail_com/models/deleted.py)</code> -- Deleted

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[DeleteV1CouponsByIdErrorBody](affiliaterail_com/errors/delete_v1_coupons_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_coupons(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, partner_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> CouponList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Coupon codes are created by you in your payment processor and registered here so a checkout that used one is attributed to the partner.

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.coupons.get_v1_coupons("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type CouponList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1CouponsErrorBody
```

**Async**

```python
try:
    response = await async_client.coupons.get_v1_coupons("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type CouponList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1CouponsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>program_id</code> | <code>str</code> | Required on every list |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>starting_after</code> | <code>str \| None</code> | Object id; returns the page after it (older)<br>**Default**: <code>None</code> |
| <code>ending_before</code> | <code>str \| None</code> | Object id; returns the page before it (newer)<br>**Default**: <code>None</code> |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: partner, group<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Extras to include: stats<br>**Default**: <code>None</code> |
| <code>partner_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CouponList](affiliaterail_com/models/coupon_list.py)</code> -- Coupons

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1CouponsErrorBody](affiliaterail_com/errors/get_v1_coupons_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_coupons_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Coupon</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.coupons.get_v1_coupons_by_id("cpn_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Coupon
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1CouponsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.coupons.get_v1_coupons_by_id("cpn_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Coupon
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1CouponsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`cpn_…`) |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: partner, group<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Extras to include: stats<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Coupon](affiliaterail_com/models/coupon.py)</code> -- The coupon

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1CouponsByIdErrorBody](affiliaterail_com/errors/get_v1_coupons_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_coupons(body: CouponCreate | CouponCreateDict, *, request_options: RequestOptionsOrDict | None = None) -> Coupon</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `partners:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.coupons.post_v1_coupons(
        CouponCreate(program_id="some example string", code="some example string")
    )
    # TODO: Handle 'response' of type Coupon
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1CouponsErrorBody
```

**Async**

```python
try:
    response = await async_client.coupons.post_v1_coupons(
        CouponCreate(program_id="some example string", code="some example string")
    )
    # TODO: Handle 'response' of type Coupon
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1CouponsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CouponCreate](affiliaterail_com/models/coupon_create.py) \| [CouponCreateDict](affiliaterail_com/models/coupon_create.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Coupon](affiliaterail_com/models/coupon.py)</code> -- The new coupon

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1CouponsErrorBody](affiliaterail_com/errors/post_v1_coupons_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_coupons_by_id(id_: str, body: CouponUpdate | CouponUpdateDict, *, request_options: RequestOptionsOrDict | None = None) -> Coupon</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `partners:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.coupons.post_v1_coupons_by_id("cpn_7uSyy9FqVLCFWrdPeZaK", CouponUpdate())
    # TODO: Handle 'response' of type Coupon
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1CouponsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.coupons.post_v1_coupons_by_id("cpn_7uSyy9FqVLCFWrdPeZaK", CouponUpdate())
    # TODO: Handle 'response' of type Coupon
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1CouponsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`cpn_…`) |
| <code>body</code> | <code>[CouponUpdate](affiliaterail_com/models/coupon_update.py) \| [CouponUpdateDict](affiliaterail_com/models/coupon_update.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Coupon](affiliaterail_com/models/coupon.py)</code> -- The updated coupon

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1CouponsByIdErrorBody](affiliaterail_com/errors/post_v1_coupons_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Customers

> Source: [Customers](affiliaterail_com/apis/customers.py)

<details>
<summary><code>def delete_v1_customers_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Deleted</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Refused once the customer has sales: money that moved stays on the ledger.

**Scope:** `commissions:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.customers.delete_v1_customers_by_id("cus_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Deleted
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteV1CustomersByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.customers.delete_v1_customers_by_id("cus_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Deleted
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteV1CustomersByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`cus_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Deleted](affiliaterail_com/models/deleted.py)</code> -- Deleted

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[DeleteV1CustomersByIdErrorBody](affiliaterail_com/errors/delete_v1_customers_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_customers(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, partner_id: str | None = None, status: StatusRefundedOrStr | None = None, email: str | None = None, external_customer_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> CustomerList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Six explicit statuses, `refunded` included. The envelope is the same flat `{ data, has_more, total_count }` as every other list.

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.customers.get_v1_customers("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type CustomerList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1CustomersErrorBody
```

**Async**

```python
try:
    response = await async_client.customers.get_v1_customers("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type CustomerList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1CustomersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>program_id</code> | <code>str</code> | Required on every list |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>starting_after</code> | <code>str \| None</code> | Object id; returns the page after it (older)<br>**Default**: <code>None</code> |
| <code>ending_before</code> | <code>str \| None</code> | Object id; returns the page before it (newer)<br>**Default**: <code>None</code> |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: partner, referral, link<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>partner_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusRefundedOrStr](affiliaterail_com/models/enums/status_refunded.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>email</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>external_customer_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CustomerList](affiliaterail_com/models/customer_list.py)</code> -- Customers

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1CustomersErrorBody](affiliaterail_com/errors/get_v1_customers_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_customers_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Customer</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.customers.get_v1_customers_by_id("cus_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Customer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1CustomersByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.customers.get_v1_customers_by_id("cus_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Customer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1CustomersByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`cus_…`) |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: partner, referral, link<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Customer](affiliaterail_com/models/customer.py)</code> -- The customer

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1CustomersByIdErrorBody](affiliaterail_com/errors/get_v1_customers_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_customers(body: CustomerCreate | CustomerCreateDict, *, request_options: RequestOptionsOrDict | None = None) -> Customer</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Through a click (`click_id`, the referral's identity carries over and the partner is whoever owns it) or directly to a partner (`partner_id`, recorded as `tracked_by: api`). Set `external_customer_id` so charges you send later match.

**Scope:** `commissions:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.customers.post_v1_customers(CustomerCreate(program_id="some example string"))
    # TODO: Handle 'response' of type Customer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1CustomersErrorBody
```

**Async**

```python
try:
    response = await async_client.customers.post_v1_customers(CustomerCreate(program_id="some example string"))
    # TODO: Handle 'response' of type Customer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1CustomersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CustomerCreate](affiliaterail_com/models/customer_create.py) \| [CustomerCreateDict](affiliaterail_com/models/customer_create.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Customer](affiliaterail_com/models/customer.py)</code> -- The new customer

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1CustomersErrorBody](affiliaterail_com/errors/post_v1_customers_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_customers_by_id(id_: str, body: CustomerUpdate | CustomerUpdateDict, *, request_options: RequestOptionsOrDict | None = None) -> Customer</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

`partner_id` reassigns the customer; the change is recorded as manual attribution and shown to both partners.

**Scope:** `commissions:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.customers.post_v1_customers_by_id("cus_7uSyy9FqVLCFWrdPeZaK", CustomerUpdate())
    # TODO: Handle 'response' of type Customer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1CustomersByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.customers.post_v1_customers_by_id("cus_7uSyy9FqVLCFWrdPeZaK", CustomerUpdate())
    # TODO: Handle 'response' of type Customer
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1CustomersByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`cus_…`) |
| <code>body</code> | <code>[CustomerUpdate](affiliaterail_com/models/customer_update.py) \| [CustomerUpdateDict](affiliaterail_com/models/customer_update.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Customer](affiliaterail_com/models/customer.py)</code> -- The updated customer

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1CustomersByIdErrorBody](affiliaterail_com/errors/post_v1_customers_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Groups

> Source: [Groups](affiliaterail_com/apis/groups.py)

<details>
<summary><code>def delete_v1_groups_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Deleted</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Partners in it are left without a group; commission rules scoped to it are deleted with it. The default group cannot be deleted.

**Scope:** `partners:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.groups.delete_v1_groups_by_id("grp_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Deleted
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteV1GroupsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.groups.delete_v1_groups_by_id("grp_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Deleted
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteV1GroupsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`grp_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Deleted](affiliaterail_com/models/deleted.py)</code> -- Deleted

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[DeleteV1GroupsByIdErrorBody](affiliaterail_com/errors/delete_v1_groups_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_groups(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GroupList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A group is the commission and approval axis: commission rules scope to it. Presentation and tags are separate, so one group never has to carry seven concerns.

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.groups.get_v1_groups("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type GroupList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1GroupsErrorBody
```

**Async**

```python
try:
    response = await async_client.groups.get_v1_groups("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type GroupList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1GroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>program_id</code> | <code>str</code> | Required on every list |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>starting_after</code> | <code>str \| None</code> | Object id; returns the page after it (older)<br>**Default**: <code>None</code> |
| <code>ending_before</code> | <code>str \| None</code> | Object id; returns the page before it (newer)<br>**Default**: <code>None</code> |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | No relations on this resource<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Extras to include: stats<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GroupList](affiliaterail_com/models/group_list.py)</code> -- Groups

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1GroupsErrorBody](affiliaterail_com/errors/get_v1_groups_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_groups_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Group</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.groups.get_v1_groups_by_id("grp_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Group
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1GroupsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.groups.get_v1_groups_by_id("grp_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Group
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1GroupsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`grp_…`) |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | No relations on this resource<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Extras to include: stats<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Group](affiliaterail_com/models/group.py)</code> -- The group

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1GroupsByIdErrorBody](affiliaterail_com/errors/get_v1_groups_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_groups(body: GroupCreate | GroupCreateDict, *, request_options: RequestOptionsOrDict | None = None) -> Group</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `partners:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.groups.post_v1_groups(GroupCreate(program_id="some example string", name="some example string"))
    # TODO: Handle 'response' of type Group
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1GroupsErrorBody
```

**Async**

```python
try:
    response = await async_client.groups.post_v1_groups(
        GroupCreate(program_id="some example string", name="some example string")
    )
    # TODO: Handle 'response' of type Group
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1GroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GroupCreate](affiliaterail_com/models/group_create.py) \| [GroupCreateDict](affiliaterail_com/models/group_create.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Group](affiliaterail_com/models/group.py)</code> -- The new group

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1GroupsErrorBody](affiliaterail_com/errors/post_v1_groups_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_groups_by_id(id_: str, body: GroupUpdate | GroupUpdateDict, *, request_options: RequestOptionsOrDict | None = None) -> Group</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

`is_default: true` makes this the group new partners land in and clears the flag on the previous default.

**Scope:** `partners:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.groups.post_v1_groups_by_id("grp_7uSyy9FqVLCFWrdPeZaK", GroupUpdate())
    # TODO: Handle 'response' of type Group
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1GroupsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.groups.post_v1_groups_by_id("grp_7uSyy9FqVLCFWrdPeZaK", GroupUpdate())
    # TODO: Handle 'response' of type Group
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1GroupsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`grp_…`) |
| <code>body</code> | <code>[GroupUpdate](affiliaterail_com/models/group_update.py) \| [GroupUpdateDict](affiliaterail_com/models/group_update.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Group](affiliaterail_com/models/group.py)</code> -- The updated group

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1GroupsByIdErrorBody](affiliaterail_com/errors/post_v1_groups_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Links

> Source: [Links](affiliaterail_com/apis/links.py)

<details>
<summary><code>def delete_v1_links_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Deleted</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The link stops being listed and cannot be retrieved again. The URL itself keeps redirecting for anyone still holding it, and its click history stays grouped under it, because deleting a link a partner has already published would break a promise they made to their own audience.

**Scope:** `partners:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.links.delete_v1_links_by_id("lnk_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Deleted
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteV1LinksByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.links.delete_v1_links_by_id("lnk_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Deleted
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteV1LinksByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`lnk_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Deleted](affiliaterail_com/models/deleted.py)</code> -- Deleted

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[DeleteV1LinksByIdErrorBody](affiliaterail_com/errors/delete_v1_links_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_links(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, partner_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> LinkList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.links.get_v1_links("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type LinkList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1LinksErrorBody
```

**Async**

```python
try:
    response = await async_client.links.get_v1_links("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type LinkList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1LinksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>program_id</code> | <code>str</code> | Required on every list |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>starting_after</code> | <code>str \| None</code> | Object id; returns the page after it (older)<br>**Default**: <code>None</code> |
| <code>ending_before</code> | <code>str \| None</code> | Object id; returns the page before it (newer)<br>**Default**: <code>None</code> |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: partner<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Extras to include: stats<br>**Default**: <code>None</code> |
| <code>partner_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[LinkList](affiliaterail_com/models/link_list.py)</code> -- Links

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1LinksErrorBody](affiliaterail_com/errors/get_v1_links_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_links_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Link</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.links.get_v1_links_by_id("lnk_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Link
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1LinksByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.links.get_v1_links_by_id("lnk_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Link
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1LinksByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`lnk_…`) |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: partner<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Extras to include: stats<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Link](affiliaterail_com/models/link.py)</code> -- The link

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1LinksByIdErrorBody](affiliaterail_com/errors/get_v1_links_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_links(body: LinkCreate | LinkCreateDict, *, request_options: RequestOptionsOrDict | None = None) -> Link</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A destination plus a tracking value. The value defaults to the partner's handle; a custom value must be unique in the program.

**Scope:** `partners:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.links.post_v1_links(
        LinkCreate(
            program_id="some example string", partner_id="some example string", destination_url="https://example.com"
        ),
    )
    # TODO: Handle 'response' of type Link
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1LinksErrorBody
```

**Async**

```python
try:
    response = await async_client.links.post_v1_links(
        LinkCreate(
            program_id="some example string", partner_id="some example string", destination_url="https://example.com"
        ),
    )
    # TODO: Handle 'response' of type Link
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1LinksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[LinkCreate](affiliaterail_com/models/link_create.py) \| [LinkCreateDict](affiliaterail_com/models/link_create.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Link](affiliaterail_com/models/link.py)</code> -- The new link

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1LinksErrorBody](affiliaterail_com/errors/post_v1_links_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_links_by_id(id_: str, body: LinkUpdate | LinkUpdateDict, *, request_options: RequestOptionsOrDict | None = None) -> Link</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changing the destination never rewrites the tracking value: published links keep working.

**Scope:** `partners:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.links.post_v1_links_by_id("lnk_7uSyy9FqVLCFWrdPeZaK", LinkUpdate())
    # TODO: Handle 'response' of type Link
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1LinksByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.links.post_v1_links_by_id("lnk_7uSyy9FqVLCFWrdPeZaK", LinkUpdate())
    # TODO: Handle 'response' of type Link
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1LinksByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`lnk_…`) |
| <code>body</code> | <code>[LinkUpdate](affiliaterail_com/models/link_update.py) \| [LinkUpdateDict](affiliaterail_com/models/link_update.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Link](affiliaterail_com/models/link.py)</code> -- The updated link

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1LinksByIdErrorBody](affiliaterail_com/errors/post_v1_links_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Messaging

> Source: [Messaging](affiliaterail_com/apis/messaging.py)

<details>
<summary><code>def get_v1_campaigns(program_id: str, *, request_options: RequestOptionsOrDict | None = None) -> CampaignList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Newest first, with delivery stats. Drafts are composed in the dashboard.

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.messaging.get_v1_campaigns("some example string")
    # TODO: Handle 'response' of type CampaignList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1CampaignsErrorBody
```

**Async**

```python
try:
    response = await async_client.messaging.get_v1_campaigns("some example string")
    # TODO: Handle 'response' of type CampaignList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1CampaignsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>program_id</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CampaignList](affiliaterail_com/models/campaign_list.py)</code> -- Campaigns

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1CampaignsErrorBody](affiliaterail_com/errors/get_v1_campaigns_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_campaigns_by_id(id_: str, program_id: str, *, request_options: RequestOptionsOrDict | None = None) -> Campaign</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.messaging.get_v1_campaigns_by_id("some example string", "some example string")
    # TODO: Handle 'response' of type Campaign
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1CampaignsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.messaging.get_v1_campaigns_by_id("some example string", "some example string")
    # TODO: Handle 'response' of type Campaign
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1CampaignsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Value sent with the request. |
| <code>program_id</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Campaign](affiliaterail_com/models/campaign.py)</code> -- The campaign

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1CampaignsByIdErrorBody](affiliaterail_com/errors/get_v1_campaigns_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_sequences(program_id: str, *, request_options: RequestOptionsOrDict | None = None) -> SequenceList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Every sequence with its trigger, step count and enrolment counts.

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.messaging.get_v1_sequences("some example string")
    # TODO: Handle 'response' of type SequenceList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1SequencesErrorBody
```

**Async**

```python
try:
    response = await async_client.messaging.get_v1_sequences("some example string")
    # TODO: Handle 'response' of type SequenceList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1SequencesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>program_id</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SequenceList](affiliaterail_com/models/sequence_list.py)</code> -- Sequences

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1SequencesErrorBody](affiliaterail_com/errors/get_v1_sequences_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_campaigns_by_id_send(id_: str, body: CampaignSend | CampaignSendDict, *, request_options: RequestOptionsOrDict | None = None) -> Campaign</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends a draft or paused campaign now, to the audience saved on it: the audience is queued atomically and the sender runs exactly as the dashboard's Send button. Refused when nobody matches the audience or the campaign is not sendable from its current state.

**Scope:** `write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.messaging.post_v1_campaigns_by_id_send(
        "some example string", CampaignSend(program_id="some example string")
    )
    # TODO: Handle 'response' of type Campaign
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1CampaignsByIdSendErrorBody
```

**Async**

```python
try:
    response = await async_client.messaging.post_v1_campaigns_by_id_send(
        "some example string", CampaignSend(program_id="some example string")
    )
    # TODO: Handle 'response' of type Campaign
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1CampaignsByIdSendErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Value sent with the request. |
| <code>body</code> | <code>[CampaignSend](affiliaterail_com/models/campaign_send.py) \| [CampaignSendDict](affiliaterail_com/models/campaign_send.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Campaign](affiliaterail_com/models/campaign.py)</code> -- The campaign, now sending

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1CampaignsByIdSendErrorBody](affiliaterail_com/errors/post_v1_campaigns_by_id_send_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_sequences_by_id_pause(id_: str, body: SequenceAction | SequenceActionDict, *, request_options: RequestOptionsOrDict | None = None) -> SequenceModel</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Nobody is dropped: a paused sequence advances nobody, and resuming carries each partner on from the step they were on.

**Scope:** `write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.messaging.post_v1_sequences_by_id_pause(
        "some example string", SequenceAction(program_id="some example string")
    )
    # TODO: Handle 'response' of type SequenceModel
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1SequencesByIdPauseErrorBody
```

**Async**

```python
try:
    response = await async_client.messaging.post_v1_sequences_by_id_pause(
        "some example string", SequenceAction(program_id="some example string")
    )
    # TODO: Handle 'response' of type SequenceModel
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1SequencesByIdPauseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Value sent with the request. |
| <code>body</code> | <code>[SequenceAction](affiliaterail_com/models/sequence_action.py) \| [SequenceActionDict](affiliaterail_com/models/sequence_action.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SequenceModel](affiliaterail_com/models/sequence_model.py)</code> -- The paused sequence

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1SequencesByIdPauseErrorBody](affiliaterail_com/errors/post_v1_sequences_by_id_pause_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_sequences_by_id_resume(id_: str, body: SequenceResume | SequenceResumeDict, *, request_options: RequestOptionsOrDict | None = None) -> SequenceModel</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Turns a paused sequence back on. Each enrolled partner carries on from the step they were on.

**Scope:** `write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.messaging.post_v1_sequences_by_id_resume(
        "some example string", SequenceResume(program_id="some example string")
    )
    # TODO: Handle 'response' of type SequenceModel
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1SequencesByIdResumeErrorBody
```

**Async**

```python
try:
    response = await async_client.messaging.post_v1_sequences_by_id_resume(
        "some example string", SequenceResume(program_id="some example string")
    )
    # TODO: Handle 'response' of type SequenceModel
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1SequencesByIdResumeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Value sent with the request. |
| <code>body</code> | <code>[SequenceResume](affiliaterail_com/models/sequence_resume.py) \| [SequenceResumeDict](affiliaterail_com/models/sequence_resume.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SequenceModel](affiliaterail_com/models/sequence_model.py)</code> -- The active sequence

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1SequencesByIdResumeErrorBody](affiliaterail_com/errors/post_v1_sequences_by_id_resume_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Partners

> Source: [Partners](affiliaterail_com/apis/partners.py)

<details>
<summary><code>def delete_v1_partners_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Deleted</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the partner and everything attributed to them: links, referrals, customers, commissions, payouts. Not reversible.

**Scope:** `partners:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.partners.delete_v1_partners_by_id("part_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Deleted
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteV1PartnersByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.partners.delete_v1_partners_by_id("part_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Deleted
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteV1PartnersByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`part_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Deleted](affiliaterail_com/models/deleted.py)</code> -- Deleted

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[DeleteV1PartnersByIdErrorBody](affiliaterail_com/errors/delete_v1_partners_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_partners(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, status: StatusPendingOrStr | None = None, group_id: str | None = None, email: str | None = None, handle: str | None = None, search: str | None = None, request_options: RequestOptionsOrDict | None = None) -> PartnerList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.partners.get_v1_partners("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type PartnerList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1PartnersErrorBody
```

**Async**

```python
try:
    response = await async_client.partners.get_v1_partners("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type PartnerList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1PartnersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>program_id</code> | <code>str</code> | Required on every list |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>starting_after</code> | <code>str \| None</code> | Object id; returns the page after it (older)<br>**Default**: <code>None</code> |
| <code>ending_before</code> | <code>str \| None</code> | Object id; returns the page before it (newer)<br>**Default**: <code>None</code> |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: group<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Extras to include: stats, tags<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusPendingOrStr](affiliaterail_com/models/enums/status_pending.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>group_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>email</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>handle</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>search</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PartnerList](affiliaterail_com/models/partner_list.py)</code> -- Partners

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1PartnersErrorBody](affiliaterail_com/errors/get_v1_partners_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_partners_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Partner</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.partners.get_v1_partners_by_id("part_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Partner
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1PartnersByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.partners.get_v1_partners_by_id("part_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Partner
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1PartnersByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`part_…`) |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: group<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Extras to include: stats, tags<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Partner](affiliaterail_com/models/partner.py)</code> -- The partner

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1PartnersByIdErrorBody](affiliaterail_com/errors/get_v1_partners_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_partners(body: PartnerCreate | PartnerCreateDict, *, request_options: RequestOptionsOrDict | None = None) -> Partner</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a partner directly (`status: active`) or into the review queue (`status: pending`). The handle is derived from the email when omitted. A duplicate answers 409 WITH the existing partner under `existing`, so you can connect it to your system without a second lookup.

**Scope:** `partners:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.partners.post_v1_partners(
        PartnerCreate(program_id="some example string", email="user@example.com")
    )
    # TODO: Handle 'response' of type Partner
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1PartnersErrorBody
```

**Async**

```python
try:
    response = await async_client.partners.post_v1_partners(
        PartnerCreate(program_id="some example string", email="user@example.com")
    )
    # TODO: Handle 'response' of type Partner
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1PartnersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PartnerCreate](affiliaterail_com/models/partner_create.py) \| [PartnerCreateDict](affiliaterail_com/models/partner_create.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Partner](affiliaterail_com/models/partner.py)</code> -- The new partner

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1PartnersErrorBody](affiliaterail_com/errors/post_v1_partners_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| 409 | <code>[V1Partners409ErrorPostV1Partners](affiliaterail_com/models/v1_partners409_error_post_v1_partners.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_partners_by_id(id_: str, body: PartnerUpdate | PartnerUpdateDict, *, request_options: RequestOptionsOrDict | None = None) -> Partner</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `partners:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.partners.post_v1_partners_by_id("part_7uSyy9FqVLCFWrdPeZaK", PartnerUpdate())
    # TODO: Handle 'response' of type Partner
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1PartnersByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.partners.post_v1_partners_by_id("part_7uSyy9FqVLCFWrdPeZaK", PartnerUpdate())
    # TODO: Handle 'response' of type Partner
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1PartnersByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`part_…`) |
| <code>body</code> | <code>[PartnerUpdate](affiliaterail_com/models/partner_update.py) \| [PartnerUpdateDict](affiliaterail_com/models/partner_update.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Partner](affiliaterail_com/models/partner.py)</code> -- The updated partner

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1PartnersByIdErrorBody](affiliaterail_com/errors/post_v1_partners_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_partners_by_id_sso(id_: str, *, body: V1PartnersSsoRequest | V1PartnersSsoRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> MagicLink</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A single-use magic link that signs the partner straight into their portal. Fifteen-minute life. Drop it into your own emails or app. Needs the umbrella `write` scope: a sign-in link is a session on the partner's portal, not a partner record, so no narrower scope hands one out.

**Scope:** `write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.partners.post_v1_partners_by_id_sso("part_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type MagicLink
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1PartnersByIdSsoErrorBody
```

**Async**

```python
try:
    response = await async_client.partners.post_v1_partners_by_id_sso("part_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type MagicLink
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1PartnersByIdSsoErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`part_…`) |
| <code>body</code> | <code>[V1PartnersSsoRequest](affiliaterail_com/models/v1_partners_sso_request.py) \| [V1PartnersSsoRequestDict](affiliaterail_com/models/v1_partners_sso_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[MagicLink](affiliaterail_com/models/magic_link.py)</code> -- The link

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1PartnersByIdSsoErrorBody](affiliaterail_com/errors/post_v1_partners_by_id_sso_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| 501 | <code>Any</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## PayoutBatches

> Source: [PayoutBatches](affiliaterail_com/apis/payout_batches.py)

<details>
<summary><code>def get_v1_payout_batches(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PayoutBatchList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.payout_batches.get_v1_payout_batches("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type PayoutBatchList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1PayoutBatchesErrorBody
```

**Async**

```python
try:
    response = await async_client.payout_batches.get_v1_payout_batches("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type PayoutBatchList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1PayoutBatchesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>program_id</code> | <code>str</code> | Required on every list |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>starting_after</code> | <code>str \| None</code> | Object id; returns the page after it (older)<br>**Default**: <code>None</code> |
| <code>ending_before</code> | <code>str \| None</code> | Object id; returns the page before it (newer)<br>**Default**: <code>None</code> |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | No relations on this resource<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PayoutBatchList](affiliaterail_com/models/payout_batch_list.py)</code> -- Batches

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1PayoutBatchesErrorBody](affiliaterail_com/errors/get_v1_payout_batches_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_payout_batches_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> PayoutBatch</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The payouts inside it are `GET /v1/payouts?batch_id=…`.

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.payout_batches.get_v1_payout_batches_by_id("batch_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type PayoutBatch
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1PayoutBatchesByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.payout_batches.get_v1_payout_batches_by_id("batch_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type PayoutBatch
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1PayoutBatchesByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`batch_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PayoutBatch](affiliaterail_com/models/payout_batch.py)</code> -- The batch

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1PayoutBatchesByIdErrorBody](affiliaterail_com/errors/get_v1_payout_batches_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_payout_batches(body: PayoutBatchCreate | PayoutBatchCreateDict, *, request_options: RequestOptionsOrDict | None = None) -> PayoutBatchRun</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Turns every `due` commission up to `period_end` into payouts, one per partner per currency, netting clawbacks and applying the threshold, payout-method and tax-form checks. Idempotent per partner per month: a second run for the same month skips partners already paid and re-evaluates the not-eligible ones. Money does not move; this creates the payable set.

**Scope:** `payouts:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.payout_batches.post_v1_payout_batches(
        PayoutBatchCreate(
            program_id="some example string", period_end=datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc)
        ),
    )
    # TODO: Handle 'response' of type PayoutBatchRun
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1PayoutBatchesErrorBody
```

**Async**

```python
try:
    response = await async_client.payout_batches.post_v1_payout_batches(
        PayoutBatchCreate(
            program_id="some example string", period_end=datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc)
        ),
    )
    # TODO: Handle 'response' of type PayoutBatchRun
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1PayoutBatchesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PayoutBatchCreate](affiliaterail_com/models/payout_batch_create.py) \| [PayoutBatchCreateDict](affiliaterail_com/models/payout_batch_create.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PayoutBatchRun](affiliaterail_com/models/payout_batch_run.py)</code> -- What the run produced

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1PayoutBatchesErrorBody](affiliaterail_com/errors/post_v1_payout_batches_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Payouts

> Source: [Payouts](affiliaterail_com/apis/payouts.py)

<details>
<summary><code>def get_v1_payouts(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, partner_id: str | None = None, batch_id: str | None = None, status: StatusAffiliaterailComPayoutsApiOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> PayoutList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

`not_eligible` payouts carry the reason in words. Nothing is dropped silently.

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.payouts.get_v1_payouts("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type PayoutList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1PayoutsErrorBody
```

**Async**

```python
try:
    response = await async_client.payouts.get_v1_payouts("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type PayoutList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1PayoutsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>program_id</code> | <code>str</code> | Required on every list |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>starting_after</code> | <code>str \| None</code> | Object id; returns the page after it (older)<br>**Default**: <code>None</code> |
| <code>ending_before</code> | <code>str \| None</code> | Object id; returns the page before it (newer)<br>**Default**: <code>None</code> |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: partner, batch<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>partner_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>batch_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusAffiliaterailComPayoutsApiOrStr](affiliaterail_com/models/enums/status_affiliaterail_com_payouts_api.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PayoutList](affiliaterail_com/models/payout_list.py)</code> -- Payouts

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1PayoutsErrorBody](affiliaterail_com/errors/get_v1_payouts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_payouts_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Payout</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.payouts.get_v1_payouts_by_id("pyt_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Payout
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1PayoutsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.payouts.get_v1_payouts_by_id("pyt_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Payout
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1PayoutsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`pyt_…`) |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: partner, batch<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Payout](affiliaterail_com/models/payout.py)</code> -- The payout

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1PayoutsByIdErrorBody](affiliaterail_com/errors/get_v1_payouts_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_payouts_by_id_mark_paid(id_: str, *, body: PayoutMarkPaid | PayoutMarkPaidDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Payout</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

You paid it yourself, outside PayPal or Wise. Moves the commissions to `paid` and the money from due to paid. Allowed from `pending` and `failed`; never while a rail has it in flight, never twice.

**Scope:** `payouts:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.payouts.post_v1_payouts_by_id_mark_paid("pyt_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Payout
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1PayoutsByIdMarkPaidErrorBody
```

**Async**

```python
try:
    response = await async_client.payouts.post_v1_payouts_by_id_mark_paid("pyt_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Payout
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1PayoutsByIdMarkPaidErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`pyt_…`) |
| <code>body</code> | <code>[PayoutMarkPaid](affiliaterail_com/models/payout_mark_paid.py) \| [PayoutMarkPaidDict](affiliaterail_com/models/payout_mark_paid.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Payout](affiliaterail_com/models/payout.py)</code> -- The payout

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1PayoutsByIdMarkPaidErrorBody](affiliaterail_com/errors/post_v1_payouts_by_id_mark_paid_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Programs

> Source: [Programs](affiliaterail_com/apis/programs.py)

<details>
<summary><code>def get_v1_programs(*, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ProgramList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Every program in your organization. The one list that does not take `program_id`.

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.programs.get_v1_programs()
    # TODO: Handle 'response' of type ProgramList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1ProgramsErrorBody
```

**Async**

```python
try:
    response = await async_client.programs.get_v1_programs()
    # TODO: Handle 'response' of type ProgramList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1ProgramsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>starting_after</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>ending_before</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ProgramList](affiliaterail_com/models/program_list.py)</code> -- Programs

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1ProgramsErrorBody](affiliaterail_com/errors/get_v1_programs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_programs_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: IncludeGetV1ProgramsById | IncludeGetV1ProgramsByIdDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Program</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.programs.get_v1_programs_by_id("prg_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Program
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1ProgramsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.programs.get_v1_programs_by_id("prg_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Program
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1ProgramsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`prg_…`) |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | No relations on this resource<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[IncludeGetV1ProgramsById](affiliaterail_com/models/unions/include_get_v1_programs_by_id.py) \| [IncludeGetV1ProgramsByIdDict](affiliaterail_com/models/unions/include_get_v1_programs_by_id.py) \| None</code> | Extras to include: stats<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Program](affiliaterail_com/models/program.py)</code> -- The program

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1ProgramsByIdErrorBody](affiliaterail_com/errors/get_v1_programs_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_programs_by_id(id_: str, body: ProgramUpdate | ProgramUpdateDict, *, request_options: RequestOptionsOrDict | None = None) -> Program</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Settings a merchant can change from the API. Portal branding and processor connections stay in the app.

**Scope:** `write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.programs.post_v1_programs_by_id("prg_7uSyy9FqVLCFWrdPeZaK", ProgramUpdate())
    # TODO: Handle 'response' of type Program
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1ProgramsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.programs.post_v1_programs_by_id("prg_7uSyy9FqVLCFWrdPeZaK", ProgramUpdate())
    # TODO: Handle 'response' of type Program
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1ProgramsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`prg_…`) |
| <code>body</code> | <code>[ProgramUpdate](affiliaterail_com/models/program_update.py) \| [ProgramUpdateDict](affiliaterail_com/models/program_update.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Program](affiliaterail_com/models/program.py)</code> -- The updated program

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1ProgramsByIdErrorBody](affiliaterail_com/errors/post_v1_programs_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RecruitAffiliatesWebhooks

> Source: [RecruitAffiliatesWebhooks](affiliaterail_com/apis/recruit_affiliates_webhooks.py)

<details>
<summary><code>def delete_v1_finder_webhook_endpoints_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> FinderWebhookDeleted</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the endpoint and its delivery log. You can't undo it.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_webhooks.delete_v1_finder_webhook_endpoints_by_id("fwe_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type FinderWebhookDeleted
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteV1FinderWebhookEndpointsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_webhooks.delete_v1_finder_webhook_endpoints_by_id(
        "fwe_7uSyy9FqVLCFWrdPeZaK"
    )
    # TODO: Handle 'response' of type FinderWebhookDeleted
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteV1FinderWebhookEndpointsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fwe_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderWebhookDeleted](affiliaterail_com/models/finder_webhook_deleted.py)</code> -- Deleted

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[DeleteV1FinderWebhookEndpointsByIdErrorBody](affiliaterail_com/errors/delete_v1_finder_webhook_endpoints_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_webhook_endpoints(*, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FinderWebhookEndpointPage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Your endpoints, oldest first. Secrets are never listed. The events and their payloads are on the webhooks docs page.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_webhooks.get_v1_finder_webhook_endpoints(limit="25")
    # TODO: Handle 'response' of type FinderWebhookEndpointPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderWebhookEndpointsErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_webhooks.get_v1_finder_webhook_endpoints(limit="25")
    # TODO: Handle 'response' of type FinderWebhookEndpointPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderWebhookEndpointsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | `next_cursor` from the previous page, with the same filters<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderWebhookEndpointPage](affiliaterail_com/models/finder_webhook_endpoint_page.py)</code> -- Webhook endpoints

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderWebhookEndpointsErrorBody](affiliaterail_com/errors/get_v1_finder_webhook_endpoints_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_webhook_endpoints_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> FinderWebhookEndpoint</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_webhooks.get_v1_finder_webhook_endpoints_by_id("fwe_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type FinderWebhookEndpoint
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderWebhookEndpointsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_webhooks.get_v1_finder_webhook_endpoints_by_id(
        "fwe_7uSyy9FqVLCFWrdPeZaK"
    )
    # TODO: Handle 'response' of type FinderWebhookEndpoint
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderWebhookEndpointsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fwe_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderWebhookEndpoint](affiliaterail_com/models/finder_webhook_endpoint.py)</code> -- The endpoint

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderWebhookEndpointsByIdErrorBody](affiliaterail_com/errors/get_v1_finder_webhook_endpoints_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_webhook_endpoints_by_id_deliveries(id_: str, *, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FinderWebhookDeliveryPage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The endpoint's last 50 deliveries, newest first, with the full request and response.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_webhooks.get_v1_finder_webhook_endpoints_by_id_deliveries(
        "fwe_7uSyy9FqVLCFWrdPeZaK", limit="25"
    )
    # TODO: Handle 'response' of type FinderWebhookDeliveryPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderWebhookEndpointsByIdDeliveriesErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_webhooks.get_v1_finder_webhook_endpoints_by_id_deliveries(
        "fwe_7uSyy9FqVLCFWrdPeZaK", limit="25"
    )
    # TODO: Handle 'response' of type FinderWebhookDeliveryPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderWebhookEndpointsByIdDeliveriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fwe_…`) |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | `next_cursor` from the previous page, with the same filters<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderWebhookDeliveryPage](affiliaterail_com/models/finder_webhook_delivery_page.py)</code> -- Deliveries, newest first

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderWebhookEndpointsByIdDeliveriesErrorBody](affiliaterail_com/errors/get_v1_finder_webhook_endpoints_by_id_deliveries_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_webhook_deliveries_by_id_replay(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> FinderWebhookReplay</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends a past delivery again as a new one, with the same body and the same `webhook-id`, so a receiver that skips repeats stays safe. Deliveries from the last 30 days only.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_webhooks.post_v1_finder_webhook_deliveries_by_id_replay(
        "fwd_7uSyy9FqVLCFWrdPeZaK"
    )
    # TODO: Handle 'response' of type FinderWebhookReplay
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderWebhookDeliveriesByIdReplayErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_webhooks.post_v1_finder_webhook_deliveries_by_id_replay(
        "fwd_7uSyy9FqVLCFWrdPeZaK"
    )
    # TODO: Handle 'response' of type FinderWebhookReplay
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderWebhookDeliveriesByIdReplayErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fwd_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderWebhookReplay](affiliaterail_com/models/finder_webhook_replay.py)</code> -- The new delivery

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderWebhookDeliveriesByIdReplayErrorBody](affiliaterail_com/errors/post_v1_finder_webhook_deliveries_by_id_replay_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_webhook_endpoints(body: FinderWebhookEndpointCreate | FinderWebhookEndpointCreateDict, *, request_options: RequestOptionsOrDict | None = None) -> FinderWebhookEndpointWithSecret</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A public https:// address, or a Slack incoming webhook address with `kind: "slack"`. The answer carries `secret` this once. A test key always makes a test endpoint.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_webhooks.post_v1_finder_webhook_endpoints(
        FinderWebhookEndpointCreate(url="some example string")
    )
    # TODO: Handle 'response' of type FinderWebhookEndpointWithSecret
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderWebhookEndpointsErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_webhooks.post_v1_finder_webhook_endpoints(
        FinderWebhookEndpointCreate(url="some example string")
    )
    # TODO: Handle 'response' of type FinderWebhookEndpointWithSecret
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderWebhookEndpointsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FinderWebhookEndpointCreate](affiliaterail_com/models/finder_webhook_endpoint_create.py) \| [FinderWebhookEndpointCreateDict](affiliaterail_com/models/finder_webhook_endpoint_create.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderWebhookEndpointWithSecret](affiliaterail_com/models/finder_webhook_endpoint_with_secret.py)</code> -- The new endpoint, with its secret

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderWebhookEndpointsErrorBody](affiliaterail_com/errors/post_v1_finder_webhook_endpoints_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_webhook_endpoints_by_id(id_: str, body: FinderWebhookEndpointUpdate | FinderWebhookEndpointUpdateDict, *, request_options: RequestOptionsOrDict | None = None) -> FinderWebhookEndpoint</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

`enabled: false` stops deliveries. Turn it back on and it gets what happens next. Events from while it was off aren't sent.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_webhooks.post_v1_finder_webhook_endpoints_by_id(
        "fwe_7uSyy9FqVLCFWrdPeZaK", FinderWebhookEndpointUpdate(enabled=True)
    )
    # TODO: Handle 'response' of type FinderWebhookEndpoint
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderWebhookEndpointsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_webhooks.post_v1_finder_webhook_endpoints_by_id(
        "fwe_7uSyy9FqVLCFWrdPeZaK", FinderWebhookEndpointUpdate(enabled=True)
    )
    # TODO: Handle 'response' of type FinderWebhookEndpoint
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderWebhookEndpointsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fwe_…`) |
| <code>body</code> | <code>[FinderWebhookEndpointUpdate](affiliaterail_com/models/finder_webhook_endpoint_update.py) \| [FinderWebhookEndpointUpdateDict](affiliaterail_com/models/finder_webhook_endpoint_update.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderWebhookEndpoint](affiliaterail_com/models/finder_webhook_endpoint.py)</code> -- The endpoint

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderWebhookEndpointsByIdErrorBody](affiliaterail_com/errors/post_v1_finder_webhook_endpoints_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_webhook_endpoints_by_id_rotate_secret(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> FinderWebhookEndpointWithSecret</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A new secret now. For 24 hours we sign with both, so you can swap at your own pace. The answer carries the new `secret` this once.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_webhooks.post_v1_finder_webhook_endpoints_by_id_rotate_secret(
        "fwe_7uSyy9FqVLCFWrdPeZaK"
    )
    # TODO: Handle 'response' of type FinderWebhookEndpointWithSecret
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderWebhookEndpointsByIdRotateSecretErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_webhooks.post_v1_finder_webhook_endpoints_by_id_rotate_secret(
        "fwe_7uSyy9FqVLCFWrdPeZaK"
    )
    # TODO: Handle 'response' of type FinderWebhookEndpointWithSecret
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderWebhookEndpointsByIdRotateSecretErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fwe_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderWebhookEndpointWithSecret](affiliaterail_com/models/finder_webhook_endpoint_with_secret.py)</code> -- The endpoint, with its new secret

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderWebhookEndpointsByIdRotateSecretErrorBody](affiliaterail_com/errors/post_v1_finder_webhook_endpoints_by_id_rotate_secret_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_webhook_endpoints_by_id_test(id_: str, *, body: FinderWebhookTest | FinderWebhookTestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> FinderWebhookTestResult</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends one sample event to the endpoint now, once, and says what came back. It's marked `livemode: false` and isn't retried. It lands in the delivery log like any other.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_webhooks.post_v1_finder_webhook_endpoints_by_id_test(
        "fwe_7uSyy9FqVLCFWrdPeZaK"
    )
    # TODO: Handle 'response' of type FinderWebhookTestResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderWebhookEndpointsByIdTestErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_webhooks.post_v1_finder_webhook_endpoints_by_id_test(
        "fwe_7uSyy9FqVLCFWrdPeZaK"
    )
    # TODO: Handle 'response' of type FinderWebhookTestResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderWebhookEndpointsByIdTestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fwe_…`) |
| <code>body</code> | <code>[FinderWebhookTest](affiliaterail_com/models/finder_webhook_test.py) \| [FinderWebhookTestDict](affiliaterail_com/models/finder_webhook_test.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderWebhookTestResult](affiliaterail_com/models/finder_webhook_test_result.py)</code> -- What the one attempt did

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderWebhookEndpointsByIdTestErrorBody](affiliaterail_com/errors/post_v1_finder_webhook_endpoints_by_id_test_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RecruitAffiliatesAi

> Source: [RecruitAffiliatesAi](affiliaterail_com/apis/recruit_affiliates_ai.py)

<details>
<summary><code>def get_v1_finder_activity(*, brand_id: str | None = None, verb: str | None = None, actor: str | None = None, prospect_id: str | None = None, since: RFC3339DateTime | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FinderActivityPage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

What your team and the product did on a brand, newest first: stage moves, notes, owners, replies, invites and more. Filter by `verb`, `actor`, `prospect_id` and `since`. A test key sees only lines about sample prospects.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_activity(
        brand_id="fbr_7uSyy9FqVLCFWrdPeZaK", prospect_id="fdi_7uSyy9FqVLCFWrdPeZaK", limit="25"
    )
    # TODO: Handle 'response' of type FinderActivityPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderActivityErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_activity(
        brand_id="fbr_7uSyy9FqVLCFWrdPeZaK", prospect_id="fdi_7uSyy9FqVLCFWrdPeZaK", limit="25"
    )
    # TODO: Handle 'response' of type FinderActivityPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderActivityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>brand_id</code> | <code>str \| None</code> | Which brand. Defaults to the organization's oldest.<br>**Default**: <code>None</code> |
| <code>verb</code> | <code>str \| None</code> | Only this kind of line, like `note.added`. Send several separated by commas.<br>**Default**: <code>None</code> |
| <code>actor</code> | <code>str \| None</code> | One teammate's `id` from `GET /team`, or `system` for what the product did on its own<br>**Default**: <code>None</code> |
| <code>prospect_id</code> | <code>str \| None</code> | One prospect's lines<br>**Default**: <code>None</code> |
| <code>since</code> | <code>RFC3339DateTime \| None</code> | Only lines from this time on, ISO 8601<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | `next_cursor` from the previous page, with the same filters<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderActivityPage](affiliaterail_com/models/finder_activity_page.py)</code> -- Activity

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderActivityErrorBody](affiliaterail_com/errors/get_v1_finder_activity_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_brands(*, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FinderBrandPage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Every brand of the organization, oldest first. The oldest is the default wherever a `brand_id` is left out.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_brands(limit="25")
    # TODO: Handle 'response' of type FinderBrandPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderBrandsErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_brands(limit="25")
    # TODO: Handle 'response' of type FinderBrandPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderBrandsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | `next_cursor` from the previous page, with the same filters<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderBrandPage](affiliaterail_com/models/finder_brand_page.py)</code> -- Brands

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderBrandsErrorBody](affiliaterail_com/errors/get_v1_finder_brands_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_brands_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> FinderBrandDetail</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The brand's profile and its scans: the latest, the one running now if any, and when the next weekly scan is due.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_brands_by_id("fbr_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type FinderBrandDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderBrandsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_brands_by_id("fbr_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type FinderBrandDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderBrandsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fbr_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderBrandDetail](affiliaterail_com/models/finder_brand_detail.py)</code> -- The brand

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderBrandsByIdErrorBody](affiliaterail_com/errors/get_v1_finder_brands_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_campaigns(*, brand_id: str | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FinderCampaignPage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The brand's campaigns, newest first.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_campaigns(brand_id="fbr_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type FinderCampaignPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderCampaignsErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_campaigns(
        brand_id="fbr_7uSyy9FqVLCFWrdPeZaK", limit="25"
    )
    # TODO: Handle 'response' of type FinderCampaignPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderCampaignsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>brand_id</code> | <code>str \| None</code> | Which brand. Defaults to the organization's oldest.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | `next_cursor` from the previous page, with the same filters<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderCampaignPage](affiliaterail_com/models/finder_campaign_page.py)</code> -- Campaigns

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderCampaignsErrorBody](affiliaterail_com/errors/get_v1_finder_campaigns_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_campaigns_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> FinderCampaignDetail</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

One campaign with its numbers: members, enrolled, sent, replied, bounced and unsubscribed.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_campaigns_by_id("fca_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type FinderCampaignDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderCampaignsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_campaigns_by_id("fca_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type FinderCampaignDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderCampaignsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fca_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderCampaignDetail](affiliaterail_com/models/finder_campaign_detail.py)</code> -- The campaign

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderCampaignsByIdErrorBody](affiliaterail_com/errors/get_v1_finder_campaigns_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_credits(*, request_options: RequestOptionsOrDict | None = None) -> FinderCredits</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Email and search credits: this period's allowance, what's spent (net of refunds), what's left and when it resets.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_credits()
    # TODO: Handle 'response' of type FinderCredits
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderCreditsErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_credits()
    # TODO: Handle 'response' of type FinderCredits
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderCreditsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderCredits](affiliaterail_com/models/finder_credits.py)</code> -- Balances

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderCreditsErrorBody](affiliaterail_com/errors/get_v1_finder_credits_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_credits_ledger(*, kind: KindSearchOrStr | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FinderCreditEntryPage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Every credit spent, refunded or granted, newest first. A refund names the spend it gives back in `refund_of`.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_credits_ledger(limit="25")
    # TODO: Handle 'response' of type FinderCreditEntryPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderCreditsLedgerErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_credits_ledger(limit="25")
    # TODO: Handle 'response' of type FinderCreditEntryPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderCreditsLedgerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>kind</code> | <code>[KindSearchOrStr](affiliaterail_com/models/enums/kind_search.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | `next_cursor` from the previous page, with the same filters<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderCreditEntryPage](affiliaterail_com/models/finder_credit_entry_page.py)</code> -- Ledger entries

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderCreditsLedgerErrorBody](affiliaterail_com/errors/get_v1_finder_credits_ledger_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_deals(*, brand_id: str | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FinderDealPage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Saved prospects with a deal, best fit first: the Deals view.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_deals(brand_id="fbr_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type FinderDealPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderDealsErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_deals(
        brand_id="fbr_7uSyy9FqVLCFWrdPeZaK", limit="25"
    )
    # TODO: Handle 'response' of type FinderDealPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderDealsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>brand_id</code> | <code>str \| None</code> | Which brand. Defaults to the organization's oldest.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | `next_cursor` from the previous page, with the same filters<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderDealPage](affiliaterail_com/models/finder_deal_page.py)</code> -- Deals

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderDealsErrorBody](affiliaterail_com/errors/get_v1_finder_deals_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_deals_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> FinderDealDetail</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

One deal with every version of its terms, oldest first.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_deals_by_id("fdl_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type FinderDealDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderDealsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_deals_by_id("fdl_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type FinderDealDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderDealsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fdl_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderDealDetail](affiliaterail_com/models/finder_deal_detail.py)</code> -- The deal

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderDealsByIdErrorBody](affiliaterail_com/errors/get_v1_finder_deals_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_exclusions(*, brand_id: str | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FinderExclusionPage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Affiliates the brand already works with, so Discover never offers them. Email addresses marked do not contact are left out of this list.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_exclusions(brand_id="fbr_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type FinderExclusionPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderExclusionsErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_exclusions(
        brand_id="fbr_7uSyy9FqVLCFWrdPeZaK", limit="25"
    )
    # TODO: Handle 'response' of type FinderExclusionPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderExclusionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>brand_id</code> | <code>str \| None</code> | Which brand. Defaults to the organization's oldest.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | `next_cursor` from the previous page, with the same filters<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderExclusionPage](affiliaterail_com/models/finder_exclusion_page.py)</code> -- Exclusions

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderExclusionsErrorBody](affiliaterail_com/errors/get_v1_finder_exclusions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_lanes(*, brand_id: str | None = None, stage: StageGetV1FinderLanesOrStr | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FinderLanePage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The brand's lanes, by stage and then position. A **lane** is a column your team adds inside a stage, like "Sent the sample" inside Interested. A card's `stage` is always one of the nine stages, and `lane_id` says where it sits inside it.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_lanes(brand_id="fbr_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type FinderLanePage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderLanesErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_lanes(
        brand_id="fbr_7uSyy9FqVLCFWrdPeZaK", limit="25"
    )
    # TODO: Handle 'response' of type FinderLanePage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderLanesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>brand_id</code> | <code>str \| None</code> | Which brand. Defaults to the organization's oldest.<br>**Default**: <code>None</code> |
| <code>stage</code> | <code>[StageGetV1FinderLanesOrStr](affiliaterail_com/models/enums/stage_get_v1_finder_lanes.py) \| None</code> | Only this stage's lanes<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | `next_cursor` from the previous page, with the same filters<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderLanePage](affiliaterail_com/models/finder_lane_page.py)</code> -- Lanes

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderLanesErrorBody](affiliaterail_com/errors/get_v1_finder_lanes_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_lists(*, brand_id: str | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FinderListPage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The brand's lists, oldest first, each with how many saved prospects are on it.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_lists(brand_id="fbr_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type FinderListPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderListsErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_lists(
        brand_id="fbr_7uSyy9FqVLCFWrdPeZaK", limit="25"
    )
    # TODO: Handle 'response' of type FinderListPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderListsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>brand_id</code> | <code>str \| None</code> | Which brand. Defaults to the organization's oldest.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | `next_cursor` from the previous page, with the same filters<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderListPage](affiliaterail_com/models/finder_list_page.py)</code> -- Lists

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderListsErrorBody](affiliaterail_com/errors/get_v1_finder_lists_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_notifications(*, user_id: str | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FinderNotificationPage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A teammate's notification timeline, newest first, up to 100. A key belongs to the organization, not a person, so this reads the account owner's unless `user_id` names another teammate.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_notifications(limit="25")
    # TODO: Handle 'response' of type FinderNotificationPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderNotificationsErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_notifications(limit="25")
    # TODO: Handle 'response' of type FinderNotificationPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderNotificationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>user_id</code> | <code>str \| None</code> | Whose notifications. Defaults to the account owner.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | `next_cursor` from the previous page, with the same filters<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderNotificationPage](affiliaterail_com/models/finder_notification_page.py)</code> -- Notifications

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderNotificationsErrorBody](affiliaterail_com/errors/get_v1_finder_notifications_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_pipeline(*, brand_id: str | None = None, channel: ChannelOrStr | None = None, country: str | None = None, assignee: str | None = None, list_id: str | None = None, tag: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FinderPipeline</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The brand's saved prospects by stage, up to 100 cards a stage, with the board's five numbers.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_pipeline(
        brand_id="fbr_7uSyy9FqVLCFWrdPeZaK", list_id="fls_7uSyy9FqVLCFWrdPeZaK"
    )
    # TODO: Handle 'response' of type FinderPipeline
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderPipelineErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_pipeline(
        brand_id="fbr_7uSyy9FqVLCFWrdPeZaK", list_id="fls_7uSyy9FqVLCFWrdPeZaK"
    )
    # TODO: Handle 'response' of type FinderPipeline
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderPipelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>brand_id</code> | <code>str \| None</code> | Which brand. Defaults to the organization's oldest.<br>**Default**: <code>None</code> |
| <code>channel</code> | <code>[ChannelOrStr](affiliaterail_com/models/enums/channel.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>country</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>assignee</code> | <code>str \| None</code> | A user id, or `unassigned`<br>**Default**: <code>None</code> |
| <code>list_id</code> | <code>str \| None</code> | Prefixed id (`fls_…`)<br>**Default**: <code>None</code> |
| <code>tag</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderPipeline](affiliaterail_com/models/finder_pipeline.py)</code> -- The board

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderPipelineErrorBody](affiliaterail_com/errors/get_v1_finder_pipeline_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_prospects(*, brand_id: str | None = None, view: ViewOrStr | None = None, channel: ChannelOrStr | None = None, fit: FitOrStr | None = None, search: str | None = None, country: str | None = None, language: str | None = None, competitor: str | None = None, stage: StageOrStr | None = None, has_email: HasEmailOrStr | None = None, assignee: str | None = None, list_id: str | None = None, sort: SortOrStr | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FinderProspectPage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The brand's prospects in one view (`discover` by default), with the app's filters and sorts. `total_count` counts the rows matching the filters. With the one list on, `discover` holds every row the scans kept, best fit first, and `possible` is always empty.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_prospects(
        brand_id="fbr_7uSyy9FqVLCFWrdPeZaK", list_id="fls_7uSyy9FqVLCFWrdPeZaK", limit="25"
    )
    # TODO: Handle 'response' of type FinderProspectPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderProspectsErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_prospects(
        brand_id="fbr_7uSyy9FqVLCFWrdPeZaK", list_id="fls_7uSyy9FqVLCFWrdPeZaK", limit="25"
    )
    # TODO: Handle 'response' of type FinderProspectPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderProspectsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>brand_id</code> | <code>str \| None</code> | Which brand. Defaults to the organization's oldest.<br>**Default**: <code>None</code> |
| <code>view</code> | <code>[ViewOrStr](affiliaterail_com/models/enums/view.py) \| None</code> | Default `discover`: matches scoring 60 and over, not saved-away, not hidden<br>**Default**: <code>None</code> |
| <code>channel</code> | <code>[ChannelOrStr](affiliaterail_com/models/enums/channel.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>fit</code> | <code>[FitOrStr](affiliaterail_com/models/enums/fit.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>search</code> | <code>str \| None</code> | Matches a name, domain or handle<br>**Default**: <code>None</code> |
| <code>country</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>language</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>competitor</code> | <code>str \| None</code> | Only prospects whose content names this competitor<br>**Default**: <code>None</code> |
| <code>stage</code> | <code>[StageOrStr](affiliaterail_com/models/enums/stage.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>has_email</code> | <code>[HasEmailOrStr](affiliaterail_com/models/enums/has_email.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>assignee</code> | <code>str \| None</code> | A user id, or `unassigned`<br>**Default**: <code>None</code> |
| <code>list_id</code> | <code>str \| None</code> | Prefixed id (`fls_…`)<br>**Default**: <code>None</code> |
| <code>sort</code> | <code>[SortOrStr](affiliaterail_com/models/enums/sort.py) \| None</code> | Default `fit`: best score first<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | `next_cursor` from the previous page, with the same filters<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderProspectPage](affiliaterail_com/models/finder_prospect_page.py)</code> -- Prospects

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderProspectsErrorBody](affiliaterail_com/errors/get_v1_finder_prospects_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_prospects_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> FinderProspectDetail</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

One prospect with the lists it is on.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_prospects_by_id("fdi_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type FinderProspectDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderProspectsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_prospects_by_id("fdi_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type FinderProspectDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderProspectsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fdi_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderProspectDetail](affiliaterail_com/models/finder_prospect_detail.py)</code> -- The prospect

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderProspectsByIdErrorBody](affiliaterail_com/errors/get_v1_finder_prospects_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_prospects_by_id_activity(id_: str, *, verb: str | None = None, since: RFC3339DateTime | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FinderActivityPage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

One prospect's timeline, newest first. Filter by `verb` and `since`.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_prospects_by_id_activity(
        "fdi_7uSyy9FqVLCFWrdPeZaK", limit="25"
    )
    # TODO: Handle 'response' of type FinderActivityPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderProspectsByIdActivityErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_prospects_by_id_activity(
        "fdi_7uSyy9FqVLCFWrdPeZaK", limit="25"
    )
    # TODO: Handle 'response' of type FinderActivityPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderProspectsByIdActivityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fdi_…`) |
| <code>verb</code> | <code>str \| None</code> | Only this kind of line, like `note.added`. Send several separated by commas.<br>**Default**: <code>None</code> |
| <code>since</code> | <code>RFC3339DateTime \| None</code> | Only lines from this time on, ISO 8601<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | `next_cursor` from the previous page, with the same filters<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderActivityPage](affiliaterail_com/models/finder_activity_page.py)</code> -- Activity

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderProspectsByIdActivityErrorBody](affiliaterail_com/errors/get_v1_finder_prospects_by_id_activity_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_prospects_by_id_notes(id_: str, *, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FinderNotePage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The team's notes on one prospect, newest first. A mention of a teammate reads as @Name.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_prospects_by_id_notes("fdi_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type FinderNotePage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderProspectsByIdNotesErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_prospects_by_id_notes(
        "fdi_7uSyy9FqVLCFWrdPeZaK", limit="25"
    )
    # TODO: Handle 'response' of type FinderNotePage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderProspectsByIdNotesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fdi_…`) |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | `next_cursor` from the previous page, with the same filters<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderNotePage](affiliaterail_com/models/finder_note_page.py)</code> -- Notes

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderProspectsByIdNotesErrorBody](affiliaterail_com/errors/get_v1_finder_prospects_by_id_notes_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_requests(*, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FinderRequestPage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The last 100 requests this key made to the Recruit Affiliates API, newest first: request id, method, path, status, error code, duration and time. No bodies or query strings are kept.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_requests(limit="25")
    # TODO: Handle 'response' of type FinderRequestPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderRequestsErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_requests(limit="25")
    # TODO: Handle 'response' of type FinderRequestPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderRequestsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | `next_cursor` from the previous page, with the same filters<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderRequestPage](affiliaterail_com/models/finder_request_page.py)</code> -- Requests

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderRequestsErrorBody](affiliaterail_com/errors/get_v1_finder_requests_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_saved(*, brand_id: str | None = None, view: ViewGetV1FinderSavedOrStr | None = None, channel: ChannelOrStr | None = None, fit: FitOrStr | None = None, search: str | None = None, country: str | None = None, language: str | None = None, competitor: str | None = None, stage: StageOrStr | None = None, has_email: HasEmailOrStr | None = None, assignee: str | None = None, list_id: str | None = None, sort: SortOrStr | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FinderSavedProspectPage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Saved's three views: `saved` (default), `deals` (saved with a deal) and `hidden` (ruled out, restorable).

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_saved(
        brand_id="fbr_7uSyy9FqVLCFWrdPeZaK", list_id="fls_7uSyy9FqVLCFWrdPeZaK", limit="25"
    )
    # TODO: Handle 'response' of type FinderSavedProspectPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderSavedErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_saved(
        brand_id="fbr_7uSyy9FqVLCFWrdPeZaK", list_id="fls_7uSyy9FqVLCFWrdPeZaK", limit="25"
    )
    # TODO: Handle 'response' of type FinderSavedProspectPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderSavedErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>brand_id</code> | <code>str \| None</code> | Which brand. Defaults to the organization's oldest.<br>**Default**: <code>None</code> |
| <code>view</code> | <code>[ViewGetV1FinderSavedOrStr](affiliaterail_com/models/enums/view_get_v1_finder_saved.py) \| None</code> | Default `saved`<br>**Default**: <code>None</code> |
| <code>channel</code> | <code>[ChannelOrStr](affiliaterail_com/models/enums/channel.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>fit</code> | <code>[FitOrStr](affiliaterail_com/models/enums/fit.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>search</code> | <code>str \| None</code> | Matches a name, domain or handle<br>**Default**: <code>None</code> |
| <code>country</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>language</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>competitor</code> | <code>str \| None</code> | Only prospects whose content names this competitor<br>**Default**: <code>None</code> |
| <code>stage</code> | <code>[StageOrStr](affiliaterail_com/models/enums/stage.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>has_email</code> | <code>[HasEmailOrStr](affiliaterail_com/models/enums/has_email.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>assignee</code> | <code>str \| None</code> | A user id, or `unassigned`<br>**Default**: <code>None</code> |
| <code>list_id</code> | <code>str \| None</code> | Prefixed id (`fls_…`)<br>**Default**: <code>None</code> |
| <code>sort</code> | <code>[SortOrStr](affiliaterail_com/models/enums/sort.py) \| None</code> | Default `fit`: best score first<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | `next_cursor` from the previous page, with the same filters<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderSavedProspectPage](affiliaterail_com/models/finder_saved_prospect_page.py)</code> -- Saved prospects

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderSavedErrorBody](affiliaterail_com/errors/get_v1_finder_saved_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_searches(*, brand_id: str | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FinderSearchPage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The brand's searches, newest first, up to 100, with how far each has got.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_searches(brand_id="fbr_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type FinderSearchPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderSearchesErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_searches(
        brand_id="fbr_7uSyy9FqVLCFWrdPeZaK", limit="25"
    )
    # TODO: Handle 'response' of type FinderSearchPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderSearchesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>brand_id</code> | <code>str \| None</code> | Which brand. Defaults to the organization's oldest.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | `next_cursor` from the previous page, with the same filters<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderSearchPage](affiliaterail_com/models/finder_search_page.py)</code> -- Searches

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderSearchesErrorBody](affiliaterail_com/errors/get_v1_finder_searches_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_searches_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> FinderSearch</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

One search and its state: `queued`, `running`, `done`, `failed` (credit refunded) or `stopped_at_ceiling`.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_searches_by_id("fsc_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type FinderSearch
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderSearchesByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_searches_by_id("fsc_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type FinderSearch
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderSearchesByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fsc_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderSearch](affiliaterail_com/models/finder_search.py)</code> -- The search

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderSearchesByIdErrorBody](affiliaterail_com/errors/get_v1_finder_searches_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_segments(*, brand_id: str | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FinderSegmentPage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The brand's smart segments. A **segment** is a saved filter over your saved prospects, so who is in it changes as they do. `count` and `with_email` are worked out when you ask.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_segments(brand_id="fbr_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type FinderSegmentPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderSegmentsErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_segments(
        brand_id="fbr_7uSyy9FqVLCFWrdPeZaK", limit="25"
    )
    # TODO: Handle 'response' of type FinderSegmentPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderSegmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>brand_id</code> | <code>str \| None</code> | Which brand. Defaults to the organization's oldest.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | `next_cursor` from the previous page, with the same filters<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderSegmentPage](affiliaterail_com/models/finder_segment_page.py)</code> -- Segments

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderSegmentsErrorBody](affiliaterail_com/errors/get_v1_finder_segments_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_segments_by_id_members(id_: str, *, sort: SortOrStr | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FinderProspectPage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The saved prospects in a segment right now, in the same shape as `GET /prospects`. A segment that reads `owner: me` means whoever made the key.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_segments_by_id_members(
        "fseg_7uSyy9FqVLCFWrdPeZaK", limit="25"
    )
    # TODO: Handle 'response' of type FinderProspectPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderSegmentsByIdMembersErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_segments_by_id_members(
        "fseg_7uSyy9FqVLCFWrdPeZaK", limit="25"
    )
    # TODO: Handle 'response' of type FinderProspectPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderSegmentsByIdMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fseg_…`) |
| <code>sort</code> | <code>[SortOrStr](affiliaterail_com/models/enums/sort.py) \| None</code> | Default `fit`: best score first<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | `next_cursor` from the previous page, with the same filters<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderProspectPage](affiliaterail_com/models/finder_prospect_page.py)</code> -- Prospects

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderSegmentsByIdMembersErrorBody](affiliaterail_com/errors/get_v1_finder_segments_by_id_members_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_settings(*, request_options: RequestOptionsOrDict | None = None) -> FinderSettings</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The plan, the team's seats and the connected inboxes.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_settings()
    # TODO: Handle 'response' of type FinderSettings
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderSettingsErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_settings()
    # TODO: Handle 'response' of type FinderSettings
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderSettings](affiliaterail_com/models/finder_settings.py)</code> -- Settings

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderSettingsErrorBody](affiliaterail_com/errors/get_v1_finder_settings_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_team(*, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FinderTeamMemberPage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Everyone who has joined your team, owners first. Use `user_id` for a prospect's owner and a note's author; webhook events name people by `id`. Email addresses are shown only when an owner or an admin made the key.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_team(limit="25")
    # TODO: Handle 'response' of type FinderTeamMemberPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderTeamErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_team(limit="25")
    # TODO: Handle 'response' of type FinderTeamMemberPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderTeamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | `next_cursor` from the previous page, with the same filters<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderTeamMemberPage](affiliaterail_com/models/finder_team_member_page.py)</code> -- Team members

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderTeamErrorBody](affiliaterail_com/errors/get_v1_finder_team_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_threads(*, view: ViewGetV1FinderThreadsOrStr | None = None, filter_: FilterOrStr | None = None, inbox_id: str | None = None, owner_user_id: str | None = None, stage: StageOrStr | None = None, campaign_id: str | None = None, limit: str | None = None, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> FinderThreadPage</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Your Mailroom's threads: the ones that need a reply first, then newest first. A **thread** is one email conversation with one person. Message bodies never come back over the API. A test key gets an empty list.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_threads(
        inbox_id="fin_7uSyy9FqVLCFWrdPeZaK", campaign_id="fca_7uSyy9FqVLCFWrdPeZaK", limit="25"
    )
    # TODO: Handle 'response' of type FinderThreadPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderThreadsErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_threads(
        inbox_id="fin_7uSyy9FqVLCFWrdPeZaK", campaign_id="fca_7uSyy9FqVLCFWrdPeZaK", limit="25"
    )
    # TODO: Handle 'response' of type FinderThreadPage
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderThreadsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>view</code> | <code>[ViewGetV1FinderThreadsOrStr](affiliaterail_com/models/enums/view_get_v1_finder_threads.py) \| None</code> | `replies` (the default): every thread they've written on. `needs_reply`: their message is the latest and it's interested or a question. `snoozed`, or `all` for everything sent.<br>**Default**: <code>None</code> |
| <code>filter_</code> | <code>[FilterOrStr](affiliaterail_com/models/enums/filter.py) \| None</code> | One kind of reply<br>**Default**: <code>None</code> |
| <code>inbox_id</code> | <code>str \| None</code> | One mailbox, from `GET /settings`<br>**Default**: <code>None</code> |
| <code>owner_user_id</code> | <code>str \| None</code> | A teammate's `user_id` from `GET /team`, or `unassigned`<br>**Default**: <code>None</code> |
| <code>stage</code> | <code>[StageOrStr](affiliaterail_com/models/enums/stage.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>campaign_id</code> | <code>str \| None</code> | Prefixed id (`fca_…`)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | `next_cursor` from the previous page, with the same filters<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderThreadPage](affiliaterail_com/models/finder_thread_page.py)</code> -- Threads

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderThreadsErrorBody](affiliaterail_com/errors/get_v1_finder_threads_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_finder_threads_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> FinderThreadDetail</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

One thread and its messages, oldest first: who wrote, what kind of reply it was and when. No message bodies: read those in the Mailroom.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.get_v1_finder_threads_by_id("fth_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type FinderThreadDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderThreadsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.get_v1_finder_threads_by_id("fth_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type FinderThreadDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1FinderThreadsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fth_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderThreadDetail](affiliaterail_com/models/finder_thread_detail.py)</code> -- The thread

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1FinderThreadsByIdErrorBody](affiliaterail_com/errors/get_v1_finder_threads_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_ask(body: FinderAskCreate | FinderAskCreateDict, *, request_options: RequestOptionsOrDict | None = None) -> FinderAsk</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Turn a sentence such as "UK bloggers who write about baby sleep and already work with my rivals" into the filters Discover has, and read the first matches. One model call on the cheap writer model, then a read. Free: it spends no credit and starts no search. It is a POST because the question is a body, not because it changes anything, so a read key may call it.

`understood` is what the question set, and only that. `not_understood` is any part no filter can hold. `matched` counts every prospect that fits, `prospects` is the first `limit` of them, best fit first.

When under 10 match and the question had a topic, `search_for_the_gap` names it: pass it to `POST /searches` to look for more, which costs a search credit. Asking never does.

Answers 404 `feature_off` while ask isn't switched on for the deployment, and 501 `ask_unavailable` when this deployment has no model key. A test key reads the sample prospects only.

**Scope:** `finder:read` (or `finder:write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.post_v1_finder_ask(FinderAskCreate(question="some example string"))
    # TODO: Handle 'response' of type FinderAsk
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderAskErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.post_v1_finder_ask(
        FinderAskCreate(question="some example string")
    )
    # TODO: Handle 'response' of type FinderAsk
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderAskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FinderAskCreate](affiliaterail_com/models/finder_ask_create.py) \| [FinderAskCreateDict](affiliaterail_com/models/finder_ask_create.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderAsk](affiliaterail_com/models/finder_ask.py)</code> -- The filters the question set and the first matches

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderAskErrorBody](affiliaterail_com/errors/post_v1_finder_ask_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_brands_by_id(id_: str, body: FinderBrandUpdate | FinderBrandUpdateDict, *, request_options: RequestOptionsOrDict | None = None) -> FinderBrand</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Each field sent replaces what is there; fields left out are unchanged. Summary, competitors and keywords reach the next weekly scan. Targeting re-scores the brand's prospects before this answers.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.post_v1_finder_brands_by_id("fbr_7uSyy9FqVLCFWrdPeZaK", FinderBrandUpdate())
    # TODO: Handle 'response' of type FinderBrand
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderBrandsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.post_v1_finder_brands_by_id(
        "fbr_7uSyy9FqVLCFWrdPeZaK", FinderBrandUpdate()
    )
    # TODO: Handle 'response' of type FinderBrand
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderBrandsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fbr_…`) |
| <code>body</code> | <code>[FinderBrandUpdate](affiliaterail_com/models/finder_brand_update.py) \| [FinderBrandUpdateDict](affiliaterail_com/models/finder_brand_update.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderBrand](affiliaterail_com/models/finder_brand.py)</code> -- The updated brand

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderBrandsByIdErrorBody](affiliaterail_com/errors/post_v1_finder_brands_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_campaigns(body: FinderCampaignCreate | FinderCampaignCreateDict, *, request_options: RequestOptionsOrDict | None = None) -> FinderCampaignDetail</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A draft, with who's in checked straight away. Nothing sends: someone reviews and approves the emails, then starts it, in the app.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.post_v1_finder_campaigns(
        FinderCampaignCreate(name="some example string", inbox_id="some example string")
    )
    # TODO: Handle 'response' of type FinderCampaignDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderCampaignsErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.post_v1_finder_campaigns(
        FinderCampaignCreate(name="some example string", inbox_id="some example string")
    )
    # TODO: Handle 'response' of type FinderCampaignDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderCampaignsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FinderCampaignCreate](affiliaterail_com/models/finder_campaign_create.py) \| [FinderCampaignCreateDict](affiliaterail_com/models/finder_campaign_create.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderCampaignDetail](affiliaterail_com/models/finder_campaign_detail.py)</code> -- The draft

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderCampaignsErrorBody](affiliaterail_com/errors/post_v1_finder_campaigns_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_campaigns_by_id_pause(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> FinderCampaignDetail</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Only a running campaign pauses. Nothing more sends until it resumes; everything sent is kept. Pausing a paused campaign changes nothing.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.post_v1_finder_campaigns_by_id_pause("fca_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type FinderCampaignDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderCampaignsByIdPauseErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.post_v1_finder_campaigns_by_id_pause("fca_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type FinderCampaignDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderCampaignsByIdPauseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fca_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderCampaignDetail](affiliaterail_com/models/finder_campaign_detail.py)</code> -- The campaign

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderCampaignsByIdPauseErrorBody](affiliaterail_com/errors/post_v1_finder_campaigns_by_id_pause_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_campaigns_by_id_resume(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> FinderCampaignDetail</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Only a paused campaign resumes, and only when every check it passed at launch still passes (a 422 `preflight_failed` names the first that doesn't). The next emails go in the next sending window. Resuming a running campaign changes nothing.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.post_v1_finder_campaigns_by_id_resume("fca_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type FinderCampaignDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderCampaignsByIdResumeErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.post_v1_finder_campaigns_by_id_resume(
        "fca_7uSyy9FqVLCFWrdPeZaK"
    )
    # TODO: Handle 'response' of type FinderCampaignDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderCampaignsByIdResumeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fca_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderCampaignDetail](affiliaterail_com/models/finder_campaign_detail.py)</code> -- The campaign

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderCampaignsByIdResumeErrorBody](affiliaterail_com/errors/post_v1_finder_campaigns_by_id_resume_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_campaigns_by_id_stop(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> FinderCampaignDetail</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

For good: nothing else sends from it. People never reached are cancelled; everything sent is kept. Stopping a stopped campaign changes nothing.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.post_v1_finder_campaigns_by_id_stop("fca_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type FinderCampaignDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderCampaignsByIdStopErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.post_v1_finder_campaigns_by_id_stop("fca_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type FinderCampaignDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderCampaignsByIdStopErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fca_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderCampaignDetail](affiliaterail_com/models/finder_campaign_detail.py)</code> -- The campaign

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderCampaignsByIdStopErrorBody](affiliaterail_com/errors/post_v1_finder_campaigns_by_id_stop_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_deals(body: FinderDealCreate | FinderDealCreateDict, *, request_options: RequestOptionsOrDict | None = None) -> FinderDealDetail</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A deal for a saved prospect, from the brand's default offer. Send `terms` to offer different ones straight away, as the next version. A prospect that already has a deal gets that deal back, with 200 instead of 201.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.post_v1_finder_deals(FinderDealCreate(prospect_id="some example string"))
    # TODO: Handle 'response' of type FinderDealDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderDealsErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.post_v1_finder_deals(
        FinderDealCreate(prospect_id="some example string")
    )
    # TODO: Handle 'response' of type FinderDealDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderDealsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FinderDealCreate](affiliaterail_com/models/finder_deal_create.py) \| [FinderDealCreateDict](affiliaterail_com/models/finder_deal_create.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderDealDetail](affiliaterail_com/models/finder_deal_detail.py)</code> -- The deal the prospect already had

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderDealsErrorBody](affiliaterail_com/errors/post_v1_finder_deals_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_deals_by_id(id_: str, body: FinderDealUpdate | FinderDealUpdateDict, *, request_options: RequestOptionsOrDict | None = None) -> FinderDealDetail</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

New `terms` are written as the next version; once the terms are agreed they can't change (409 `deal_frozen`). The verdict, their ask and your notes can always change. Marking terms agreed is done in the app.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.post_v1_finder_deals_by_id("fdl_7uSyy9FqVLCFWrdPeZaK", FinderDealUpdate())
    # TODO: Handle 'response' of type FinderDealDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderDealsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.post_v1_finder_deals_by_id(
        "fdl_7uSyy9FqVLCFWrdPeZaK", FinderDealUpdate()
    )
    # TODO: Handle 'response' of type FinderDealDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderDealsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fdl_…`) |
| <code>body</code> | <code>[FinderDealUpdate](affiliaterail_com/models/finder_deal_update.py) \| [FinderDealUpdateDict](affiliaterail_com/models/finder_deal_update.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderDealDetail](affiliaterail_com/models/finder_deal_detail.py)</code> -- The updated deal

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderDealsByIdErrorBody](affiliaterail_com/errors/post_v1_finder_deals_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_exclusions(body: FinderExclusionCreate | FinderExclusionCreateDict, *, request_options: RequestOptionsOrDict | None = None) -> FinderExclusionResult</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds what is new; an entry already on the list is skipped, so sending the same file twice is safe.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.post_v1_finder_exclusions(
        FinderExclusionCreate(
            entries=[Entry(kind=KindAffiliaterailComRecruitAffiliatesAiApi.EMAIL, value="some example string")]
        ),
    )
    # TODO: Handle 'response' of type FinderExclusionResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderExclusionsErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.post_v1_finder_exclusions(
        FinderExclusionCreate(
            entries=[Entry(kind=KindAffiliaterailComRecruitAffiliatesAiApi.EMAIL, value="some example string")]
        ),
    )
    # TODO: Handle 'response' of type FinderExclusionResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderExclusionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FinderExclusionCreate](affiliaterail_com/models/finder_exclusion_create.py) \| [FinderExclusionCreateDict](affiliaterail_com/models/finder_exclusion_create.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderExclusionResult](affiliaterail_com/models/finder_exclusion_result.py)</code> -- How many were added

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderExclusionsErrorBody](affiliaterail_com/errors/post_v1_finder_exclusions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_lists(body: FinderListCreate | FinderListCreateDict, *, request_options: RequestOptionsOrDict | None = None) -> FinderList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A list with the same name (any case) already on the brand is returned as it is, with 200 instead of 201.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.post_v1_finder_lists(FinderListCreate(name="some example string"))
    # TODO: Handle 'response' of type FinderList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderListsErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.post_v1_finder_lists(
        FinderListCreate(name="some example string")
    )
    # TODO: Handle 'response' of type FinderList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderListsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FinderListCreate](affiliaterail_com/models/finder_list_create.py) \| [FinderListCreateDict](affiliaterail_com/models/finder_list_create.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderList](affiliaterail_com/models/finder_list.py)</code> -- The list that already had that name

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderListsErrorBody](affiliaterail_com/errors/post_v1_finder_lists_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_lists_by_id_members(id_: str, body: FinderListMembers | FinderListMembersDict, *, request_options: RequestOptionsOrDict | None = None) -> FinderListMembersResult</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Puts saved prospects on the list (`on: true`, the default) or takes them off. Prospects that aren't saved, or belong to another brand, are skipped and not counted in `changed`.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.post_v1_finder_lists_by_id_members(
        "fls_7uSyy9FqVLCFWrdPeZaK", FinderListMembers(ids=["some example string"])
    )
    # TODO: Handle 'response' of type FinderListMembersResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderListsByIdMembersErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.post_v1_finder_lists_by_id_members(
        "fls_7uSyy9FqVLCFWrdPeZaK", FinderListMembers(ids=["some example string"])
    )
    # TODO: Handle 'response' of type FinderListMembersResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderListsByIdMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fls_…`) |
| <code>body</code> | <code>[FinderListMembers](affiliaterail_com/models/finder_list_members.py) \| [FinderListMembersDict](affiliaterail_com/models/finder_list_members.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderListMembersResult](affiliaterail_com/models/finder_list_members_result.py)</code> -- How many changed

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderListsByIdMembersErrorBody](affiliaterail_com/errors/post_v1_finder_lists_by_id_members_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_pipeline_by_discovery_id_lane(discovery_id: str, body: FinderLanePlacement | FinderLanePlacementDict, *, request_options: RequestOptionsOrDict | None = None) -> FinderLaneResult</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Moves a saved prospect into a lane of the stage it's in, or back to the stage's main column with `lane_id: null`. To change stage too, send `lane_id` to the stage move instead.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.post_v1_finder_pipeline_by_discovery_id_lane(
        "fdi_7uSyy9FqVLCFWrdPeZaK", FinderLanePlacement(lane_id="some example string")
    )
    # TODO: Handle 'response' of type FinderLaneResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderPipelineByDiscoveryIdLaneErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.post_v1_finder_pipeline_by_discovery_id_lane(
        "fdi_7uSyy9FqVLCFWrdPeZaK", FinderLanePlacement(lane_id="some example string")
    )
    # TODO: Handle 'response' of type FinderLaneResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderPipelineByDiscoveryIdLaneErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>discovery_id</code> | <code>str</code> | Prefixed id (`fdi_…`) |
| <code>body</code> | <code>[FinderLanePlacement](affiliaterail_com/models/finder_lane_placement.py) \| [FinderLanePlacementDict](affiliaterail_com/models/finder_lane_placement.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderLaneResult](affiliaterail_com/models/finder_lane_result.py)</code> -- Where the card sits now

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderPipelineByDiscoveryIdLaneErrorBody](affiliaterail_com/errors/post_v1_finder_pipeline_by_discovery_id_lane_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_pipeline_by_discovery_id_stage(discovery_id: str, body: FinderStageChange | FinderStageChangeDict, *, request_options: RequestOptionsOrDict | None = None) -> FinderStageResult</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Moves a saved prospect to another stage, and into one of its lanes if you send `lane_id`. `declined` and `on_hold` need a `reason`. `activated` is never set by hand: agree the terms and add them to AffiliateRail in the app.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.post_v1_finder_pipeline_by_discovery_id_stage(
        "fdi_7uSyy9FqVLCFWrdPeZaK", FinderStageChange(stage=StageFinderStageChange.SAVED)
    )
    # TODO: Handle 'response' of type FinderStageResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderPipelineByDiscoveryIdStageErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.post_v1_finder_pipeline_by_discovery_id_stage(
        "fdi_7uSyy9FqVLCFWrdPeZaK", FinderStageChange(stage=StageFinderStageChange.SAVED)
    )
    # TODO: Handle 'response' of type FinderStageResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderPipelineByDiscoveryIdStageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>discovery_id</code> | <code>str</code> | Prefixed id (`fdi_…`) |
| <code>body</code> | <code>[FinderStageChange](affiliaterail_com/models/finder_stage_change.py) \| [FinderStageChangeDict](affiliaterail_com/models/finder_stage_change.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderStageResult](affiliaterail_com/models/finder_stage_result.py)</code> -- Where it moved from and to

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderPipelineByDiscoveryIdStageErrorBody](affiliaterail_com/errors/post_v1_finder_pipeline_by_discovery_id_stage_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_prospects_by_id(id_: str, body: FinderProspectUpdate | FinderProspectUpdateDict, *, request_options: RequestOptionsOrDict | None = None) -> FinderProspectDetail</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The notes a team keeps on a prospect: who owns it, its tags, a new note, a follow-up date and the do-not-contact mark. Each field sent is written; fields left out are unchanged. `note` adds a note to the thread rather than replacing one. Stage changes go through the pipeline.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.post_v1_finder_prospects_by_id(
        "fdi_7uSyy9FqVLCFWrdPeZaK", FinderProspectUpdate()
    )
    # TODO: Handle 'response' of type FinderProspectDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderProspectsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.post_v1_finder_prospects_by_id(
        "fdi_7uSyy9FqVLCFWrdPeZaK", FinderProspectUpdate()
    )
    # TODO: Handle 'response' of type FinderProspectDetail
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderProspectsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fdi_…`) |
| <code>body</code> | <code>[FinderProspectUpdate](affiliaterail_com/models/finder_prospect_update.py) \| [FinderProspectUpdateDict](affiliaterail_com/models/finder_prospect_update.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderProspectDetail](affiliaterail_com/models/finder_prospect_detail.py)</code> -- The updated prospect

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderProspectsByIdErrorBody](affiliaterail_com/errors/post_v1_finder_prospects_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_prospects_by_id_notes(id_: str, body: FinderNoteCreate | FinderNoteCreateDict, *, request_options: RequestOptionsOrDict | None = None) -> FinderNote</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a note to the prospect's thread. The author is `author_user_id` when you send one, otherwise whoever made the key, or the account owner if they've left. Mentions aren't sent from the API: an @Name stays as text.

Your team sees it in the app, and a `note.added` webhook goes out. With a test key, on a sample prospect, the note is written and the webhook goes to your test endpoints only.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.post_v1_finder_prospects_by_id_notes(
        "fdi_7uSyy9FqVLCFWrdPeZaK", FinderNoteCreate(body="some example string")
    )
    # TODO: Handle 'response' of type FinderNote
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderProspectsByIdNotesErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.post_v1_finder_prospects_by_id_notes(
        "fdi_7uSyy9FqVLCFWrdPeZaK", FinderNoteCreate(body="some example string")
    )
    # TODO: Handle 'response' of type FinderNote
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderProspectsByIdNotesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fdi_…`) |
| <code>body</code> | <code>[FinderNoteCreate](affiliaterail_com/models/finder_note_create.py) \| [FinderNoteCreateDict](affiliaterail_com/models/finder_note_create.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderNote](affiliaterail_com/models/finder_note.py)</code> -- The new note

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderProspectsByIdNotesErrorBody](affiliaterail_com/errors/post_v1_finder_prospects_by_id_notes_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_prospects_by_id_reveal_email(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> FinderRevealResult</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Looks up the email address of one saved prospect. Spends one email credit, only when a usable address comes back: if nothing is found the credit is refunded in the same call, and `refunded` says so. A prospect already revealed costs nothing.

Send an `Idempotency-Key`: a retry with the same key answers the first result and never spends twice.

A test key answers a sample address and spends nothing.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.post_v1_finder_prospects_by_id_reveal_email("fdi_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type FinderRevealResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderProspectsByIdRevealEmailErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.post_v1_finder_prospects_by_id_reveal_email(
        "fdi_7uSyy9FqVLCFWrdPeZaK"
    )
    # TODO: Handle 'response' of type FinderRevealResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderProspectsByIdRevealEmailErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`fdi_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderRevealResult](affiliaterail_com/models/finder_reveal_result.py)</code> -- What the look found

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderProspectsByIdRevealEmailErrorBody](affiliaterail_com/errors/post_v1_finder_prospects_by_id_reveal_email_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_prospects_hide(body: FinderProspectHide | FinderProspectHideDict, *, request_options: RequestOptionsOrDict | None = None) -> FinderHideResult</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Not a fit. Soft, never a delete: the rows move to the `hidden` view and `restore` brings them back.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.post_v1_finder_prospects_hide(
        FinderProspectHide(ids=["some example string"], reason=Reason.SELLS_OWN_PRODUCT)
    )
    # TODO: Handle 'response' of type FinderHideResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderProspectsHideErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.post_v1_finder_prospects_hide(
        FinderProspectHide(ids=["some example string"], reason=Reason.SELLS_OWN_PRODUCT)
    )
    # TODO: Handle 'response' of type FinderHideResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderProspectsHideErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FinderProspectHide](affiliaterail_com/models/finder_prospect_hide.py) \| [FinderProspectHideDict](affiliaterail_com/models/finder_prospect_hide.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderHideResult](affiliaterail_com/models/finder_hide_result.py)</code> -- What was hidden

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderProspectsHideErrorBody](affiliaterail_com/errors/post_v1_finder_prospects_hide_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_prospects_restore(body: FinderProspectRestore | FinderProspectRestoreDict, *, request_options: RequestOptionsOrDict | None = None) -> FinderRestoreResult</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.post_v1_finder_prospects_restore(
        FinderProspectRestore(ids=["some example string"])
    )
    # TODO: Handle 'response' of type FinderRestoreResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderProspectsRestoreErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.post_v1_finder_prospects_restore(
        FinderProspectRestore(ids=["some example string"])
    )
    # TODO: Handle 'response' of type FinderRestoreResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderProspectsRestoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FinderProspectRestore](affiliaterail_com/models/finder_prospect_restore.py) \| [FinderProspectRestoreDict](affiliaterail_com/models/finder_prospect_restore.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderRestoreResult](affiliaterail_com/models/finder_restore_result.py)</code> -- What was restored

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderProspectsRestoreErrorBody](affiliaterail_com/errors/post_v1_finder_prospects_restore_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_prospects_save(body: FinderProspectSave | FinderProspectSaveDict, *, request_options: RequestOptionsOrDict | None = None) -> FinderSaveResult</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Free: saving never spends a credit. Each newly saved prospect gets a deal from the brand's default offer; with no offer yet, `needs_offer` is true.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.post_v1_finder_prospects_save(
        FinderProspectSave(ids=["some example string"])
    )
    # TODO: Handle 'response' of type FinderSaveResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderProspectsSaveErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.post_v1_finder_prospects_save(
        FinderProspectSave(ids=["some example string"])
    )
    # TODO: Handle 'response' of type FinderSaveResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderProspectsSaveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FinderProspectSave](affiliaterail_com/models/finder_prospect_save.py) \| [FinderProspectSaveDict](affiliaterail_com/models/finder_prospect_save.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderSaveResult](affiliaterail_com/models/finder_save_result.py)</code> -- What was saved

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderProspectsSaveErrorBody](affiliaterail_com/errors/post_v1_finder_prospects_save_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_searches(body: FinderSearchCreate | FinderSearchCreateDict, *, request_options: RequestOptionsOrDict | None = None) -> FinderSearch</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Spends one search credit and starts the search in the background. Poll `GET /searches/{id}`, then read what it found with `GET /prospects`. If the search can't start, the credit comes back straight away and the search answers `failed` with `credit_refunded: true`.

Send an `Idempotency-Key`: a retry with the same key answers the first search and never spends twice.

A test key answers a `queued` search that is stored nowhere and never runs. It spends nothing.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.post_v1_finder_searches(
        FinderSearchCreate(type_=TypeFinderSearchCreate.TOPIC, seed="some example string")
    )
    # TODO: Handle 'response' of type FinderSearch
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderSearchesErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.post_v1_finder_searches(
        FinderSearchCreate(type_=TypeFinderSearchCreate.TOPIC, seed="some example string")
    )
    # TODO: Handle 'response' of type FinderSearch
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderSearchesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FinderSearchCreate](affiliaterail_com/models/finder_search_create.py) \| [FinderSearchCreateDict](affiliaterail_com/models/finder_search_create.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderSearch](affiliaterail_com/models/finder_search.py)</code> -- The search

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderSearchesErrorBody](affiliaterail_com/errors/post_v1_finder_searches_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_searches_clone(body: FinderCloneSearchCreate | FinderCloneSearchCreateDict, *, request_options: RequestOptionsOrDict | None = None) -> FinderSearch</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Clone your best affiliates, step two. Spends one search credit and looks for creators like the ones you send, on the profile you send. Leave `profile` out and the creators are read again first, free, as `POST /searches/clone-profile` would.

Poll `GET /searches/{id}` like any search. If it can't start, the credit comes back straight away and the search answers `failed` with `credit_refunded: true`. A profile with no topic, brand or hashtag is refused with `profile_empty` before anything is spent.

Send an `Idempotency-Key`: a retry with the same key answers the first search and never spends twice.

A test key answers a `queued` search that is stored nowhere and never runs. It spends nothing.

Answers 404 `feature_off` while clone search isn't switched on for the deployment.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.post_v1_finder_searches_clone(
        FinderCloneSearchCreate(country="some example string")
    )
    # TODO: Handle 'response' of type FinderSearch
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderSearchesCloneErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.post_v1_finder_searches_clone(
        FinderCloneSearchCreate(country="some example string")
    )
    # TODO: Handle 'response' of type FinderSearch
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderSearchesCloneErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FinderCloneSearchCreate](affiliaterail_com/models/finder_clone_search_create.py) \| [FinderCloneSearchCreateDict](affiliaterail_com/models/finder_clone_search_create.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderSearch](affiliaterail_com/models/finder_search.py)</code> -- The search

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderSearchesCloneErrorBody](affiliaterail_com/errors/post_v1_finder_searches_clone_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_finder_searches_clone_profile(body: FinderCloneProfileCreate | FinderCloneProfileCreateDict, *, request_options: RequestOptionsOrDict | None = None) -> FinderCloneProfile</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Clone your best affiliates, step one. Send one to ten creators you already rate, as links or as your own prospects, and get back what they have in common: topics, audience, formats, brands they promote, size and hashtags. Free: no credit is spent.

Check the profile, edit it if you like, and send it to `POST /searches/clone`. If `searchable` is false the profile has nothing to search on, so add a topic, a brand or a hashtag first.

A test key reads nobody. It parses the links like a live key and answers a profile with only the platforms filled in.

Answers 404 `feature_off` while clone search isn't switched on for the deployment.

**Scope:** `finder:write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.recruit_affiliates_ai.post_v1_finder_searches_clone_profile(FinderCloneProfileCreate())
    # TODO: Handle 'response' of type FinderCloneProfile
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderSearchesCloneProfileErrorBody
```

**Async**

```python
try:
    response = await async_client.recruit_affiliates_ai.post_v1_finder_searches_clone_profile(
        FinderCloneProfileCreate()
    )
    # TODO: Handle 'response' of type FinderCloneProfile
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1FinderSearchesCloneProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[FinderCloneProfileCreate](affiliaterail_com/models/finder_clone_profile_create.py) \| [FinderCloneProfileCreateDict](affiliaterail_com/models/finder_clone_profile_create.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[FinderCloneProfile](affiliaterail_com/models/finder_clone_profile.py)</code> -- The creators read and their profile

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1FinderSearchesCloneProfileErrorBody](affiliaterail_com/errors/post_v1_finder_searches_clone_profile_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 409, 422, 429, 501 | <code>[FinderError](affiliaterail_com/models/finder_error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Referrals

> Source: [Referrals](affiliaterail_com/apis/referrals.py)

<details>
<summary><code>def get_v1_referrals(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, partner_id: str | None = None, status: StatusAffiliaterailComReferralsApiOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ReferralList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A referral is a unique visit, not a person. It moves `visit` -> `lead` -> `converted` and expires at `expires_at`, written from the program's cookie window at creation.

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.referrals.get_v1_referrals("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type ReferralList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1ReferralsErrorBody
```

**Async**

```python
try:
    response = await async_client.referrals.get_v1_referrals("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type ReferralList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1ReferralsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>program_id</code> | <code>str</code> | Required on every list |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>starting_after</code> | <code>str \| None</code> | Object id; returns the page after it (older)<br>**Default**: <code>None</code> |
| <code>ending_before</code> | <code>str \| None</code> | Object id; returns the page before it (newer)<br>**Default**: <code>None</code> |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: partner, link<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>partner_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusAffiliaterailComReferralsApiOrStr](affiliaterail_com/models/enums/status_affiliaterail_com_referrals_api.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ReferralList](affiliaterail_com/models/referral_list.py)</code> -- Referrals

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1ReferralsErrorBody](affiliaterail_com/errors/get_v1_referrals_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_referrals_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Referral</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.referrals.get_v1_referrals_by_id("ref_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Referral
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1ReferralsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.referrals.get_v1_referrals_by_id("ref_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Referral
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1ReferralsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`ref_…`) |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: partner, link<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Referral](affiliaterail_com/models/referral.py)</code> -- The referral

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1ReferralsByIdErrorBody](affiliaterail_com/errors/get_v1_referrals_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Reports

> Source: [Reports](affiliaterail_com/apis/reports.py)

<details>
<summary><code>def get_v1_reports(program_id: str, *, dimension: DimensionOrStr | None = Dimension.PARTNER, from_: str | None = None, to: str | None = None, partner_id: str | None = None, group_id: str | None = None, tag_id: str | None = None, granularity: GranularityOrStr | None = Granularity.MONTH, compare: CompareOrStr | None = Compare.PREVIOUS_PERIOD, request_options: RequestOptionsOrDict | None = None) -> Report</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Clicks, leads, customers, sales, refunds, revenue and commissions, cut by `dimension` over an inclusive range. Rows keyed `direct` are money that arrived without a partner; filtering by partner, group or tag reports that slice of the partner programme and excludes direct money. The window of the same length immediately before `from` rides along as `previous_period` with a basis-point `delta`, so a chart never needs two round trips; pass `compare=none` to skip it. `drill_down_config` says how a row's key becomes a filter.

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.reports.get_v1_reports("prg_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Report
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1ReportsErrorBody
```

**Async**

```python
try:
    response = await async_client.reports.get_v1_reports("prg_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Report
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1ReportsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>program_id</code> | <code>str</code> | Value sent with the request. |
| <code>dimension</code> | <code>[DimensionOrStr](affiliaterail_com/models/enums/dimension.py) \| None</code> | Value sent with the request.<br>**Default**: <code>Dimension.PARTNER</code> |
| <code>from_</code> | <code>str \| None</code> | ISO date, inclusive. Defaults to twelve months back.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>str \| None</code> | ISO date, inclusive. Defaults to now.<br>**Default**: <code>None</code> |
| <code>partner_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>group_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>tag_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>granularity</code> | <code>[GranularityOrStr](affiliaterail_com/models/enums/granularity.py) \| None</code> | Bucket size for the period dimension<br>**Default**: <code>Granularity.MONTH</code> |
| <code>compare</code> | <code>[CompareOrStr](affiliaterail_com/models/enums/compare.py) \| None</code> | `previous_period` (the default) returns the preceding window and the delta in the same response<br>**Default**: <code>Compare.PREVIOUS_PERIOD</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Report](affiliaterail_com/models/report.py)</code> -- The report

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1ReportsErrorBody](affiliaterail_com/errors/get_v1_reports_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Resources

> Source: [Resources](affiliaterail_com/apis/resources.py)

<details>
<summary><code>def delete_v1_resources_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Deleted</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Files also lose their stored blob, best effort.

**Scope:** `write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.resources.delete_v1_resources_by_id("res_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Deleted
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteV1ResourcesByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.resources.delete_v1_resources_by_id("res_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Deleted
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteV1ResourcesByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`res_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Deleted](affiliaterail_com/models/deleted.py)</code> -- Deleted

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[DeleteV1ResourcesByIdErrorBody](affiliaterail_com/errors/delete_v1_resources_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_resources(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ResourceList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Everything on the shelf, folders flattened onto each row. Empty `group_ids` and `tag_ids` mean every partner sees it.

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.resources.get_v1_resources("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type ResourceList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1ResourcesErrorBody
```

**Async**

```python
try:
    response = await async_client.resources.get_v1_resources("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type ResourceList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1ResourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>program_id</code> | <code>str</code> | Required on every list |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>starting_after</code> | <code>str \| None</code> | Object id; returns the page after it (older)<br>**Default**: <code>None</code> |
| <code>ending_before</code> | <code>str \| None</code> | Object id; returns the page before it (newer)<br>**Default**: <code>None</code> |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | No relations on this resource<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ResourceList](affiliaterail_com/models/resource_list.py)</code> -- Resources

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1ResourcesErrorBody](affiliaterail_com/errors/get_v1_resources_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_resources_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Resource</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.resources.get_v1_resources_by_id("res_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Resource
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1ResourcesByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.resources.get_v1_resources_by_id("res_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Resource
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1ResourcesByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`res_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Resource](affiliaterail_com/models/resource.py)</code> -- The resource

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1ResourcesByIdErrorBody](affiliaterail_com/errors/get_v1_resources_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_resources(body: ResourceCreate | ResourceCreateDict, *, request_options: RequestOptionsOrDict | None = None) -> Resource</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A link on the shelf, published straight away unless you say otherwise. File uploads happen in the dashboard.

**Scope:** `write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.resources.post_v1_resources(
        ResourceCreate(program_id="some example string", title="some example string", url="https://example.com")
    )
    # TODO: Handle 'response' of type Resource
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1ResourcesErrorBody
```

**Async**

```python
try:
    response = await async_client.resources.post_v1_resources(
        ResourceCreate(program_id="some example string", title="some example string", url="https://example.com")
    )
    # TODO: Handle 'response' of type Resource
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1ResourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ResourceCreate](affiliaterail_com/models/resource_create.py) \| [ResourceCreateDict](affiliaterail_com/models/resource_create.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Resource](affiliaterail_com/models/resource.py)</code> -- The new resource

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1ResourcesErrorBody](affiliaterail_com/errors/post_v1_resources_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_resources_by_id(id_: str, body: ResourceUpdate | ResourceUpdateDict, *, request_options: RequestOptionsOrDict | None = None) -> Resource</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Title, folder, audience scoping and `published`; `url` on links only. Moving folders puts the resource at the end of the new one.

**Scope:** `write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.resources.post_v1_resources_by_id("res_7uSyy9FqVLCFWrdPeZaK", ResourceUpdate())
    # TODO: Handle 'response' of type Resource
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1ResourcesByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.resources.post_v1_resources_by_id("res_7uSyy9FqVLCFWrdPeZaK", ResourceUpdate())
    # TODO: Handle 'response' of type Resource
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1ResourcesByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`res_…`) |
| <code>body</code> | <code>[ResourceUpdate](affiliaterail_com/models/resource_update.py) \| [ResourceUpdateDict](affiliaterail_com/models/resource_update.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Resource](affiliaterail_com/models/resource.py)</code> -- The resource

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1ResourcesByIdErrorBody](affiliaterail_com/errors/post_v1_resources_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Risk

> Source: [Risk](affiliaterail_com/apis/risk.py)

<details>
<summary><code>def get_v1_risk_flags(program_id: str, *, status: StatusOpenOrStr | None = None, partner_id: str | None = None, limit: str | None = None, offset: str | None = None, request_options: RequestOptionsOrDict | None = None) -> RiskFlagList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Highest severity first, newest first within one. `evidence` carries what the check saw. New flags are created by the risk checks, which run on plans with fraud monitoring; history stays readable on every plan.

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.risk.get_v1_risk_flags("some example string")
    # TODO: Handle 'response' of type RiskFlagList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1RiskFlagsErrorBody
```

**Async**

```python
try:
    response = await async_client.risk.get_v1_risk_flags("some example string")
    # TODO: Handle 'response' of type RiskFlagList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1RiskFlagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>program_id</code> | <code>str</code> | Value sent with the request. |
| <code>status</code> | <code>[StatusOpenOrStr](affiliaterail_com/models/enums/status_open.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>partner_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 50<br>**Default**: <code>None</code> |
| <code>offset</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RiskFlagList](affiliaterail_com/models/risk_flag_list.py)</code> -- Risk flags

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1RiskFlagsErrorBody](affiliaterail_com/errors/get_v1_risk_flags_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_risk_flags_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> RiskFlag</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.risk.get_v1_risk_flags_by_id("some example string")
    # TODO: Handle 'response' of type RiskFlag
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1RiskFlagsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.risk.get_v1_risk_flags_by_id("some example string")
    # TODO: Handle 'response' of type RiskFlag
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1RiskFlagsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RiskFlag](affiliaterail_com/models/risk_flag.py)</code> -- The risk flag

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1RiskFlagsByIdErrorBody](affiliaterail_com/errors/get_v1_risk_flags_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_risk_flags_by_id_resolve(id_: str, body: RiskFlagResolve | RiskFlagResolveDict, *, request_options: RequestOptionsOrDict | None = None) -> RiskFlag</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Closes the flag as `resolved` (acted on) or `dismissed` (false alarm). The note is required: it is the audit trail for why a fraud signal was waved through or acted on, and the change lands in the audit log naming your API key.

**Scope:** `write`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.risk.post_v1_risk_flags_by_id_resolve(
        "some example string", RiskFlagResolve(note="some example string")
    )
    # TODO: Handle 'response' of type RiskFlag
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1RiskFlagsByIdResolveErrorBody
```

**Async**

```python
try:
    response = await async_client.risk.post_v1_risk_flags_by_id_resolve(
        "some example string", RiskFlagResolve(note="some example string")
    )
    # TODO: Handle 'response' of type RiskFlag
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1RiskFlagsByIdResolveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Value sent with the request. |
| <code>body</code> | <code>[RiskFlagResolve](affiliaterail_com/models/risk_flag_resolve.py) \| [RiskFlagResolveDict](affiliaterail_com/models/risk_flag_resolve.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RiskFlag](affiliaterail_com/models/risk_flag.py)</code> -- The closed flag

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1RiskFlagsByIdResolveErrorBody](affiliaterail_com/errors/post_v1_risk_flags_by_id_resolve_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Sales

> Source: [Sales](affiliaterail_com/apis/sales.py)

<details>
<summary><code>def get_v1_sales(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, partner_id: str | None = None, customer_id: str | None = None, occurred_after: str | None = None, occurred_before: str | None = None, refunded: RefundedOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> SaleList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.sales.get_v1_sales("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type SaleList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1SalesErrorBody
```

**Async**

```python
try:
    response = await async_client.sales.get_v1_sales("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type SaleList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1SalesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>program_id</code> | <code>str</code> | Required on every list |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>starting_after</code> | <code>str \| None</code> | Object id; returns the page after it (older)<br>**Default**: <code>None</code> |
| <code>ending_before</code> | <code>str \| None</code> | Object id; returns the page before it (newer)<br>**Default**: <code>None</code> |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: partner, customer<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>partner_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>customer_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>occurred_after</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>occurred_before</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>refunded</code> | <code>[RefundedOrStr](affiliaterail_com/models/enums/refunded.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SaleList](affiliaterail_com/models/sale_list.py)</code> -- Sales

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1SalesErrorBody](affiliaterail_com/errors/get_v1_sales_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_sales_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None) -> Sale</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.sales.get_v1_sales_by_id("sale_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Sale
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1SalesByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.sales.get_v1_sales_by_id("sale_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Sale
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1SalesByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`sale_…`) |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: partner, customer<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Sale](affiliaterail_com/models/sale.py)</code> -- The sale

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1SalesByIdErrorBody](affiliaterail_com/errors/get_v1_sales_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_sales(body: SaleCreate | SaleCreateDict, *, request_options: RequestOptionsOrDict | None = None) -> SaleWithOutcome</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Charge -> sale -> commission -> balance, atomically, through the same writer the processor webhooks use. Idempotent on `external_charge_id`: sending the same charge twice returns the same sale with a 200 instead of a 201. `amount_minor` is gross; tax is subtracted before the rate when the program commissions on net revenue. The response says explicitly whether money followed: `activity_outcome` is `commission_created` or `sale_recorded`, and a sale that paid nobody carries machine-readable `warnings` instead of failing the call. Customer auto-enrol runs on processor webhooks, not on this endpoint. Charge ids are unique per program, so another program using the same id never affects yours. A charge id already recorded in your program in the other mode (a test-mode id sent with a live key, or the reverse) answers 409 `external_charge_id_taken` with no sale fields.

**Scope:** `commissions:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.sales.post_v1_sales(
        SaleCreate(
            program_id="some example string",
            customer_id="some example string",
            external_charge_id="some example string",
            amount_minor=1,
            currency="some example string",
        ),
    )
    # TODO: Handle 'response' of type SaleWithOutcome
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1SalesErrorBody
```

**Async**

```python
try:
    response = await async_client.sales.post_v1_sales(
        SaleCreate(
            program_id="some example string",
            customer_id="some example string",
            external_charge_id="some example string",
            amount_minor=1,
            currency="some example string",
        ),
    )
    # TODO: Handle 'response' of type SaleWithOutcome
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1SalesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SaleCreate](affiliaterail_com/models/sale_create.py) \| [SaleCreateDict](affiliaterail_com/models/sale_create.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SaleWithOutcome](affiliaterail_com/models/sale_with_outcome.py)</code> -- Already recorded: the existing sale

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1SalesErrorBody](affiliaterail_com/errors/post_v1_sales_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_sales_by_id_refund(id_: str, *, body: V1SalesRefundRequest | V1SalesRefundRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> RefundResult</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Voids the sale's unpaid commissions; an already-paid commission becomes a clawback against the partner's next balance. Replay-safe: refunding twice is a no-op.

**Scope:** `commissions:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.sales.post_v1_sales_by_id_refund("sale_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type RefundResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1SalesByIdRefundErrorBody
```

**Async**

```python
try:
    response = await async_client.sales.post_v1_sales_by_id_refund("sale_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type RefundResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1SalesByIdRefundErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`sale_…`) |
| <code>body</code> | <code>[V1SalesRefundRequest](affiliaterail_com/models/v1_sales_refund_request.py) \| [V1SalesRefundRequestDict](affiliaterail_com/models/v1_sales_refund_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RefundResult](affiliaterail_com/models/refund_result.py)</code> -- What the refund did

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1SalesByIdRefundErrorBody](affiliaterail_com/errors/post_v1_sales_by_id_refund_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](affiliaterail_com/apis/tags.py)

<details>
<summary><code>def delete_v1_tags_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Deleted</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `partners:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.delete_v1_tags_by_id("tag_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Deleted
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteV1TagsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.delete_v1_tags_by_id("tag_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Deleted
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteV1TagsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`tag_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Deleted](affiliaterail_com/models/deleted.py)</code> -- Deleted

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[DeleteV1TagsByIdErrorBody](affiliaterail_com/errors/delete_v1_tags_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_tags(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None) -> TagList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Tags are the free second axis: commission rules, campaigns, notifications and resources can all target them.

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.get_v1_tags("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type TagList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1TagsErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.get_v1_tags("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type TagList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1TagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>program_id</code> | <code>str</code> | Required on every list |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>starting_after</code> | <code>str \| None</code> | Object id; returns the page after it (older)<br>**Default**: <code>None</code> |
| <code>ending_before</code> | <code>str \| None</code> | Object id; returns the page before it (newer)<br>**Default**: <code>None</code> |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | No relations on this resource<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TagList](affiliaterail_com/models/tag_list.py)</code> -- Tags

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1TagsErrorBody](affiliaterail_com/errors/get_v1_tags_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_tags_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> TagModel</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.get_v1_tags_by_id("tag_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type TagModel
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1TagsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.get_v1_tags_by_id("tag_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type TagModel
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1TagsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`tag_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TagModel](affiliaterail_com/models/tag_model.py)</code> -- The tag

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1TagsByIdErrorBody](affiliaterail_com/errors/get_v1_tags_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_tags(body: TagCreate | TagCreateDict, *, request_options: RequestOptionsOrDict | None = None) -> TagModel</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `partners:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.post_v1_tags(TagCreate(program_id="some example string", name="some example string"))
    # TODO: Handle 'response' of type TagModel
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1TagsErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.post_v1_tags(
        TagCreate(program_id="some example string", name="some example string")
    )
    # TODO: Handle 'response' of type TagModel
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1TagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TagCreate](affiliaterail_com/models/tag_create.py) \| [TagCreateDict](affiliaterail_com/models/tag_create.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TagModel](affiliaterail_com/models/tag_model.py)</code> -- The new tag

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1TagsErrorBody](affiliaterail_com/errors/post_v1_tags_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_tags_by_id(id_: str, body: TagUpdate | TagUpdateDict, *, request_options: RequestOptionsOrDict | None = None) -> TagModel</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `partners:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.post_v1_tags_by_id("tag_7uSyy9FqVLCFWrdPeZaK", TagUpdate())
    # TODO: Handle 'response' of type TagModel
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1TagsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.post_v1_tags_by_id("tag_7uSyy9FqVLCFWrdPeZaK", TagUpdate())
    # TODO: Handle 'response' of type TagModel
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1TagsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`tag_…`) |
| <code>body</code> | <code>[TagUpdate](affiliaterail_com/models/tag_update.py) \| [TagUpdateDict](affiliaterail_com/models/tag_update.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TagModel](affiliaterail_com/models/tag_model.py)</code> -- The updated tag

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1TagsByIdErrorBody](affiliaterail_com/errors/post_v1_tags_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TaxForms

> Source: [TaxForms](affiliaterail_com/apis/tax_forms.py)

<details>
<summary><code>def get_v1_tax_form_statuses(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, partner_id: str | None = None, status: StatusAffiliaterailComTaxFormsApiOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> TaxFormStatusList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tax_forms.get_v1_tax_form_statuses("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type TaxFormStatusList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1TaxFormStatusesErrorBody
```

**Async**

```python
try:
    response = await async_client.tax_forms.get_v1_tax_form_statuses("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type TaxFormStatusList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1TaxFormStatusesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>program_id</code> | <code>str</code> | Required on every list |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>starting_after</code> | <code>str \| None</code> | Object id; returns the page after it (older)<br>**Default**: <code>None</code> |
| <code>ending_before</code> | <code>str \| None</code> | Object id; returns the page before it (newer)<br>**Default**: <code>None</code> |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: partner<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>partner_id</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusAffiliaterailComTaxFormsApiOrStr](affiliaterail_com/models/enums/status_affiliaterail_com_tax_forms_api.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TaxFormStatusList](affiliaterail_com/models/tax_form_status_list.py)</code> -- Statuses

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1TaxFormStatusesErrorBody](affiliaterail_com/errors/get_v1_tax_form_statuses_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_tax_form_statuses_by_id(id_: str, *, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None) -> TaxFormStatus</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tax_forms.get_v1_tax_form_statuses_by_id("tax_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type TaxFormStatus
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1TaxFormStatusesByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.tax_forms.get_v1_tax_form_statuses_by_id("tax_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type TaxFormStatus
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1TaxFormStatusesByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`tax_…`) |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | Relations to embed: partner<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TaxFormStatus](affiliaterail_com/models/tax_form_status.py)</code> -- The status

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1TaxFormStatusesByIdErrorBody](affiliaterail_com/errors/get_v1_tax_form_statuses_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## WebhookEndpoints

> Source: [WebhookEndpoints](affiliaterail_com/apis/webhook_endpoints.py)

<details>
<summary><code>def delete_v1_webhook_endpoints_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Deleted</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `webhooks:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhook_endpoints.delete_v1_webhook_endpoints_by_id("whe_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Deleted
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteV1WebhookEndpointsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.webhook_endpoints.delete_v1_webhook_endpoints_by_id("whe_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type Deleted
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteV1WebhookEndpointsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`whe_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Deleted](affiliaterail_com/models/deleted.py)</code> -- Deleted

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[DeleteV1WebhookEndpointsByIdErrorBody](affiliaterail_com/errors/delete_v1_webhook_endpoints_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_webhook_endpoints(program_id: str, *, limit: str | None = None, starting_after: str | None = None, ending_before: str | None = None, expand: Expand | ExpandDict | None = None, include: Include | IncludeDict | None = None, request_options: RequestOptionsOrDict | None = None) -> WebhookEndpointList</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The event catalogue, payload examples and signature verification are published at https://app.affiliaterail.com/webhooks/llms.txt.

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhook_endpoints.get_v1_webhook_endpoints("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type WebhookEndpointList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1WebhookEndpointsErrorBody
```

**Async**

```python
try:
    response = await async_client.webhook_endpoints.get_v1_webhook_endpoints("prg_7uSyy9FqVLCFWrdPeZaK", limit="25")
    # TODO: Handle 'response' of type WebhookEndpointList
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1WebhookEndpointsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>program_id</code> | <code>str</code> | Required on every list |
| <code>limit</code> | <code>str \| None</code> | 1 to 100, default 25<br>**Default**: <code>None</code> |
| <code>starting_after</code> | <code>str \| None</code> | Object id; returns the page after it (older)<br>**Default**: <code>None</code> |
| <code>ending_before</code> | <code>str \| None</code> | Object id; returns the page before it (newer)<br>**Default**: <code>None</code> |
| <code>expand</code> | <code>[Expand](affiliaterail_com/models/unions/expand.py) \| [ExpandDict](affiliaterail_com/models/unions/expand.py) \| None</code> | No relations on this resource<br>**Default**: <code>None</code> |
| <code>include</code> | <code>[Include](affiliaterail_com/models/unions/include.py) \| [IncludeDict](affiliaterail_com/models/unions/include.py) \| None</code> | Nothing to include on this resource<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[WebhookEndpointList](affiliaterail_com/models/webhook_endpoint_list.py)</code> -- Endpoints

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1WebhookEndpointsErrorBody](affiliaterail_com/errors/get_v1_webhook_endpoints_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_webhook_endpoints_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> WebhookEndpoint</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhook_endpoints.get_v1_webhook_endpoints_by_id("whe_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type WebhookEndpoint
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1WebhookEndpointsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.webhook_endpoints.get_v1_webhook_endpoints_by_id("whe_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type WebhookEndpoint
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1WebhookEndpointsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`whe_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[WebhookEndpoint](affiliaterail_com/models/webhook_endpoint.py)</code> -- The endpoint

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1WebhookEndpointsByIdErrorBody](affiliaterail_com/errors/get_v1_webhook_endpoints_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_webhook_endpoints_by_id_deliveries(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> V1WebhookEndpointsDeliveriesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The last 50 attempts: status, attempt count, response code, and the exact body we sent.

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhook_endpoints.get_v1_webhook_endpoints_by_id_deliveries("whe_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type V1WebhookEndpointsDeliveriesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1WebhookEndpointsByIdDeliveriesErrorBody
```

**Async**

```python
try:
    response = await async_client.webhook_endpoints.get_v1_webhook_endpoints_by_id_deliveries(
        "whe_7uSyy9FqVLCFWrdPeZaK"
    )
    # TODO: Handle 'response' of type V1WebhookEndpointsDeliveriesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1WebhookEndpointsByIdDeliveriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`whe_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[V1WebhookEndpointsDeliveriesResponse](affiliaterail_com/models/v1_webhook_endpoints_deliveries_response.py)</code> -- Deliveries, newest first

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1WebhookEndpointsByIdDeliveriesErrorBody](affiliaterail_com/errors/get_v1_webhook_endpoints_by_id_deliveries_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v1_webhook_events(*, request_options: RequestOptionsOrDict | None = None) -> V1WebhookEventsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Every event type an endpoint can subscribe to, with a description and an example payload.

**Scope:** `read`

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhook_endpoints.get_v1_webhook_events()
    # TODO: Handle 'response' of type V1WebhookEventsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1WebhookEventsErrorBody
```

**Async**

```python
try:
    response = await async_client.webhook_endpoints.get_v1_webhook_events()
    # TODO: Handle 'response' of type V1WebhookEventsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetV1WebhookEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[V1WebhookEventsResponse](affiliaterail_com/models/v1_webhook_events_response.py)</code> -- Event types

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[GetV1WebhookEventsErrorBody](affiliaterail_com/errors/get_v1_webhook_events_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_webhook_deliveries_by_id_replay(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> V1WebhookDeliveriesReplayResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Queues a fresh delivery carrying the original payload and the original `webhook-id`, so a consumer that de-duplicates is unaffected. The original log row stays exactly as it was.

**Scope:** `webhooks:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhook_endpoints.post_v1_webhook_deliveries_by_id_replay("whd_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type V1WebhookDeliveriesReplayResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1WebhookDeliveriesByIdReplayErrorBody
```

**Async**

```python
try:
    response = await async_client.webhook_endpoints.post_v1_webhook_deliveries_by_id_replay("whd_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type V1WebhookDeliveriesReplayResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1WebhookDeliveriesByIdReplayErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`whd_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[V1WebhookDeliveriesReplayResponse](affiliaterail_com/models/v1_webhook_deliveries_replay_response.py)</code> -- The queued replay

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1WebhookDeliveriesByIdReplayErrorBody](affiliaterail_com/errors/post_v1_webhook_deliveries_by_id_replay_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_webhook_endpoints(body: WebhookEndpointCreate | WebhookEndpointCreateDict, *, request_options: RequestOptionsOrDict | None = None) -> WebhookEndpoint</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

HTTPS, public address only. The response carries `secret` exactly once.

**Scope:** `webhooks:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhook_endpoints.post_v1_webhook_endpoints(
        WebhookEndpointCreate(program_id="some example string", url="https://example.com")
    )
    # TODO: Handle 'response' of type WebhookEndpoint
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1WebhookEndpointsErrorBody
```

**Async**

```python
try:
    response = await async_client.webhook_endpoints.post_v1_webhook_endpoints(
        WebhookEndpointCreate(program_id="some example string", url="https://example.com")
    )
    # TODO: Handle 'response' of type WebhookEndpoint
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1WebhookEndpointsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[WebhookEndpointCreate](affiliaterail_com/models/webhook_endpoint_create.py) \| [WebhookEndpointCreateDict](affiliaterail_com/models/webhook_endpoint_create.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[WebhookEndpoint](affiliaterail_com/models/webhook_endpoint.py)</code> -- The new endpoint, with its secret

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1WebhookEndpointsErrorBody](affiliaterail_com/errors/post_v1_webhook_endpoints_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_webhook_endpoints_by_id(id_: str, body: WebhookEndpointUpdate | WebhookEndpointUpdateDict, *, request_options: RequestOptionsOrDict | None = None) -> WebhookEndpoint</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Scope:** `webhooks:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhook_endpoints.post_v1_webhook_endpoints_by_id(
        "whe_7uSyy9FqVLCFWrdPeZaK", WebhookEndpointUpdate()
    )
    # TODO: Handle 'response' of type WebhookEndpoint
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1WebhookEndpointsByIdErrorBody
```

**Async**

```python
try:
    response = await async_client.webhook_endpoints.post_v1_webhook_endpoints_by_id(
        "whe_7uSyy9FqVLCFWrdPeZaK", WebhookEndpointUpdate()
    )
    # TODO: Handle 'response' of type WebhookEndpoint
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1WebhookEndpointsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`whe_…`) |
| <code>body</code> | <code>[WebhookEndpointUpdate](affiliaterail_com/models/webhook_endpoint_update.py) \| [WebhookEndpointUpdateDict](affiliaterail_com/models/webhook_endpoint_update.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[WebhookEndpoint](affiliaterail_com/models/webhook_endpoint.py)</code> -- The updated endpoint

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1WebhookEndpointsByIdErrorBody](affiliaterail_com/errors/post_v1_webhook_endpoints_by_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_webhook_endpoints_by_id_ping(id_: str, *, body: V1WebhookEndpointsPingRequest | V1WebhookEndpointsPingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> V1WebhookEndpointsPingResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delivers a sample event to the endpoint right now, once, and reports what came back. If it can't be sent from here straight away, `outcome` is `pending` and `response_status` is null: the delivery is queued and goes out within five minutes, and its result appears in the delivery log. The delivery lands in the log like any other, so you can see exactly what was sent, and it carries both signature schemes.

**Scope:** `webhooks:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhook_endpoints.post_v1_webhook_endpoints_by_id_ping("whe_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type V1WebhookEndpointsPingResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1WebhookEndpointsByIdPingErrorBody
```

**Async**

```python
try:
    response = await async_client.webhook_endpoints.post_v1_webhook_endpoints_by_id_ping("whe_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type V1WebhookEndpointsPingResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1WebhookEndpointsByIdPingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`whe_…`) |
| <code>body</code> | <code>[V1WebhookEndpointsPingRequest](affiliaterail_com/models/v1_webhook_endpoints_ping_request.py) \| [V1WebhookEndpointsPingRequestDict](affiliaterail_com/models/v1_webhook_endpoints_ping_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[V1WebhookEndpointsPingResponse](affiliaterail_com/models/v1_webhook_endpoints_ping_response.py)</code> -- What the one attempt did

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1WebhookEndpointsByIdPingErrorBody](affiliaterail_com/errors/post_v1_webhook_endpoints_by_id_ping_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v1_webhook_endpoints_by_id_rotate_secret(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> WebhookEndpoint</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deliveries after this call are signed with the new secret, and with the old one as well for 24 hours (two `v1=` entries in `Rail-Signature`), so you can swap at your own pace.

**Scope:** `webhooks:write` (or `write`)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhook_endpoints.post_v1_webhook_endpoints_by_id_rotate_secret("whe_7uSyy9FqVLCFWrdPeZaK")
    # TODO: Handle 'response' of type WebhookEndpoint
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1WebhookEndpointsByIdRotateSecretErrorBody
```

**Async**

```python
try:
    response = await async_client.webhook_endpoints.post_v1_webhook_endpoints_by_id_rotate_secret(
        "whe_7uSyy9FqVLCFWrdPeZaK"
    )
    # TODO: Handle 'response' of type WebhookEndpoint
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostV1WebhookEndpointsByIdRotateSecretErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Prefixed id (`whe_…`) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](affiliaterail_com/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[WebhookEndpoint](affiliaterail_com/models/webhook_endpoint.py)</code> -- The endpoint, with its new secret

**OnError**: <code>[ApiError](affiliaterail_com/core/exceptions.py)&#91;[PostV1WebhookEndpointsByIdRotateSecretErrorBody](affiliaterail_com/errors/post_v1_webhook_endpoints_by_id_rotate_secret_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 429 | <code>[Error](affiliaterail_com/models/error.py)</code> |
| anything unmapped | <code>[RawError](affiliaterail_com/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

