<!-- Generated file — do not edit; regenerated with the SDK. -->

# EventApi — operations

Accessor: `client.event_api` · Source: `amazon_fraud_detector/apis/event_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.event_api.delete_event

- **Route**: `POST /#DeleteEvent`
- **Auth**: `sigv4`
- **Signature**: `def delete_event(x_amz_target: XAmzTargetAmazonFraudDetectorEventApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteEventErrorBody]`
- **Error**: `DeleteEventErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonFraudDetectorEventApiOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_event_api.py` |
| `DeleteEventErrorBody` | `amazon_fraud_detector/errors/delete_event_error.py` |

### client.event_api.delete_events_by_event_type

- **Route**: `POST /#DeleteEventsByEventType`
- **Auth**: `sigv4`
- **Signature**: `def delete_events_by_event_type(x_amz_target: XAmzTargetDeleteEventsByEventTypeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteEventsByEventTypeErrorBody]`
- **Error**: `DeleteEventsByEventTypeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteEventsByEventTypeOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_delete_events_by_event_type.py` |
| `DeleteEventsByEventTypeErrorBody` | `amazon_fraud_detector/errors/delete_events_by_event_type_error.py` |

### client.event_api.get_event

- **Route**: `POST /#GetEvent`
- **Auth**: `sigv4`
- **Signature**: `def get_event(x_amz_target: XAmzTargetGetEventOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetEventErrorBody]`
- **Error**: `GetEventErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetEventOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_get_event.py` |
| `GetEventErrorBody` | `amazon_fraud_detector/errors/get_event_error.py` |

### client.event_api.send_event

- **Route**: `POST /#SendEvent`
- **Auth**: `sigv4`
- **Signature**: `def send_event(x_amz_target: XAmzTargetSendEventOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SendEventErrorBody]`
- **Error**: `SendEventErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSendEventOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_send_event.py` |
| `SendEventErrorBody` | `amazon_fraud_detector/errors/send_event_error.py` |

