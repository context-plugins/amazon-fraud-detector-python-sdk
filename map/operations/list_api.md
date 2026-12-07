<!-- Generated file — do not edit; regenerated with the SDK. -->

# ListApi — operations

Accessor: `client.list_api` · Source: `amazon_fraud_detector/apis/list_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.list_api.create_list

- **Route**: `POST /#CreateList`
- **Auth**: `sigv4`
- **Signature**: `def create_list(x_amz_target: XAmzTargetAmazonFraudDetectorListApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateListErrorBody]`
- **Error**: `CreateListErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonFraudDetectorListApiOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_list_api.py` |
| `CreateListErrorBody` | `amazon_fraud_detector/errors/create_list_error.py` |

### client.list_api.delete_list

- **Route**: `POST /#DeleteList`
- **Auth**: `sigv4`
- **Signature**: `def delete_list(x_amz_target: XAmzTargetDeleteListOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteListErrorBody]`
- **Error**: `DeleteListErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteListOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_delete_list.py` |
| `DeleteListErrorBody` | `amazon_fraud_detector/errors/delete_list_error.py` |

### client.list_api.update_list

- **Route**: `POST /#UpdateList`
- **Auth**: `sigv4`
- **Signature**: `def update_list(x_amz_target: XAmzTargetUpdateListOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateListErrorBody]`
- **Error**: `UpdateListErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateListOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_update_list.py` |
| `UpdateListErrorBody` | `amazon_fraud_detector/errors/update_list_error.py` |

