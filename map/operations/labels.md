<!-- Generated file — do not edit; regenerated with the SDK. -->

# Labels — operations

Accessor: `client.labels` · Source: `amazon_fraud_detector/apis/labels.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.labels.delete_label

- **Route**: `POST /#DeleteLabel`
- **Auth**: `sigv4`
- **Signature**: `def delete_label(x_amz_target: XAmzTargetAmazonFraudDetectorLabelsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLabelErrorBody]`
- **Error**: `DeleteLabelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonFraudDetectorLabelsApiOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_labels_api.py` |
| `DeleteLabelErrorBody` | `amazon_fraud_detector/errors/delete_label_error.py` |

### client.labels.get_labels

- **Route**: `POST /#GetLabels`
- **Auth**: `sigv4`
- **Signature**: `def get_labels(x_amz_target: XAmzTargetGetLabelsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLabelsErrorBody]`
- **Error**: `GetLabelsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLabelsOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_get_labels.py` |
| `GetLabelsErrorBody` | `amazon_fraud_detector/errors/get_labels_error.py` |

### client.labels.put_label

- **Route**: `POST /#PutLabel`
- **Auth**: `sigv4`
- **Signature**: `def put_label(x_amz_target: XAmzTargetPutLabelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutLabelErrorBody]`
- **Error**: `PutLabelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutLabelOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_put_label.py` |
| `PutLabelErrorBody` | `amazon_fraud_detector/errors/put_label_error.py` |

