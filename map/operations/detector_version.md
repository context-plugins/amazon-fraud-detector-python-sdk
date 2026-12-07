<!-- Generated file — do not edit; regenerated with the SDK. -->

# DetectorVersion — operations

Accessor: `client.detector_version` · Source: `amazon_fraud_detector/apis/detector_version.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.detector_version.create_detector_version

- **Route**: `POST /#CreateDetectorVersion`
- **Auth**: `sigv4`
- **Signature**: `def create_detector_version(x_amz_target: XAmzTargetAmazonFraudDetectorDetectorVersionApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDetectorVersionErrorBody]`
- **Error**: `CreateDetectorVersionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonFraudDetectorDetectorVersionApiOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_detector_version_api.py` |
| `CreateDetectorVersionErrorBody` | `amazon_fraud_detector/errors/create_detector_version_error.py` |

### client.detector_version.delete_detector_version

- **Route**: `POST /#DeleteDetectorVersion`
- **Auth**: `sigv4`
- **Signature**: `def delete_detector_version(x_amz_target: XAmzTargetDeleteDetectorVersionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDetectorVersionErrorBody]`
- **Error**: `DeleteDetectorVersionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDetectorVersionOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_delete_detector_version.py` |
| `DeleteDetectorVersionErrorBody` | `amazon_fraud_detector/errors/delete_detector_version_error.py` |

### client.detector_version.get_detector_version

- **Route**: `POST /#GetDetectorVersion`
- **Auth**: `sigv4`
- **Signature**: `def get_detector_version(x_amz_target: XAmzTargetGetDetectorVersionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDetectorVersionErrorBody]`
- **Error**: `GetDetectorVersionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDetectorVersionOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_get_detector_version.py` |
| `GetDetectorVersionErrorBody` | `amazon_fraud_detector/errors/get_detector_version_error.py` |

### client.detector_version.update_detector_version

- **Route**: `POST /#UpdateDetectorVersion`
- **Auth**: `sigv4`
- **Signature**: `def update_detector_version(x_amz_target: XAmzTargetUpdateDetectorVersionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDetectorVersionErrorBody]`
- **Error**: `UpdateDetectorVersionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateDetectorVersionOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_update_detector_version.py` |
| `UpdateDetectorVersionErrorBody` | `amazon_fraud_detector/errors/update_detector_version_error.py` |

