<!-- Generated file — do not edit; regenerated with the SDK. -->

# Detectors — operations

Accessor: `client.detectors` · Source: `amazon_fraud_detector/apis/detectors.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.detectors.delete_detector

- **Route**: `POST /#DeleteDetector`
- **Auth**: `sigv4`
- **Signature**: `def delete_detector(x_amz_target: XAmzTargetAmazonFraudDetectorDetectorsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDetectorErrorBody]`
- **Error**: `DeleteDetectorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonFraudDetectorDetectorsApiOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_detectors_api.py` |
| `DeleteDetectorErrorBody` | `amazon_fraud_detector/errors/delete_detector_error.py` |

### client.detectors.describe_detector

- **Route**: `POST /#DescribeDetector`
- **Auth**: `sigv4`
- **Signature**: `def describe_detector(x_amz_target: XAmzTargetDescribeDetectorOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDetectorErrorBody]`
- **Error**: `DescribeDetectorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDetectorOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_describe_detector.py` |
| `DescribeDetectorErrorBody` | `amazon_fraud_detector/errors/describe_detector_error.py` |

### client.detectors.get_detectors

- **Route**: `POST /#GetDetectors`
- **Auth**: `sigv4`
- **Signature**: `def get_detectors(x_amz_target: XAmzTargetGetDetectorsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDetectorsErrorBody]`
- **Error**: `GetDetectorsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDetectorsOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_get_detectors.py` |
| `GetDetectorsErrorBody` | `amazon_fraud_detector/errors/get_detectors_error.py` |

### client.detectors.put_detector

- **Route**: `POST /#PutDetector`
- **Auth**: `sigv4`
- **Signature**: `def put_detector(x_amz_target: XAmzTargetPutDetectorOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutDetectorErrorBody]`
- **Error**: `PutDetectorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutDetectorOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_put_detector.py` |
| `PutDetectorErrorBody` | `amazon_fraud_detector/errors/put_detector_error.py` |

