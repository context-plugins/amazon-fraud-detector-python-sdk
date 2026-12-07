<!-- Generated file — do not edit; regenerated with the SDK. -->

# EventTypes — operations

Accessor: `client.event_types` · Source: `amazon_fraud_detector/apis/event_types.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.event_types.delete_event_type

- **Route**: `POST /#DeleteEventType`
- **Auth**: `sigv4`
- **Signature**: `def delete_event_type(x_amz_target: XAmzTargetAmazonFraudDetectorEventTypesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteEventTypeErrorBody]`
- **Error**: `DeleteEventTypeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonFraudDetectorEventTypesApiOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_event_types_api.py` |
| `DeleteEventTypeErrorBody` | `amazon_fraud_detector/errors/delete_event_type_error.py` |

### client.event_types.get_event_types

- **Route**: `POST /#GetEventTypes`
- **Auth**: `sigv4`
- **Signature**: `def get_event_types(x_amz_target: XAmzTargetGetEventTypesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetEventTypesErrorBody]`
- **Error**: `GetEventTypesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetEventTypesOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_get_event_types.py` |
| `GetEventTypesErrorBody` | `amazon_fraud_detector/errors/get_event_types_error.py` |

### client.event_types.put_event_type

- **Route**: `POST /#PutEventType`
- **Auth**: `sigv4`
- **Signature**: `def put_event_type(x_amz_target: XAmzTargetPutEventTypeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutEventTypeErrorBody]`
- **Error**: `PutEventTypeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutEventTypeOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_put_event_type.py` |
| `PutEventTypeErrorBody` | `amazon_fraud_detector/errors/put_event_type_error.py` |

