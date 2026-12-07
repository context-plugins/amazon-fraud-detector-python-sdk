<!-- Generated file — do not edit; regenerated with the SDK. -->

# ModelVersionApi — operations

Accessor: `client.model_version_api` · Source: `amazon_fraud_detector/apis/model_version_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.model_version_api.create_model_version

- **Route**: `POST /#CreateModelVersion`
- **Auth**: `sigv4`
- **Signature**: `def create_model_version(x_amz_target: XAmzTargetAmazonFraudDetectorModelVersionApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateModelVersionErrorBody]`
- **Error**: `CreateModelVersionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonFraudDetectorModelVersionApiOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_model_version_api.py` |
| `CreateModelVersionErrorBody` | `amazon_fraud_detector/errors/create_model_version_error.py` |

### client.model_version_api.delete_model_version

- **Route**: `POST /#DeleteModelVersion`
- **Auth**: `sigv4`
- **Signature**: `def delete_model_version(x_amz_target: XAmzTargetDeleteModelVersionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteModelVersionErrorBody]`
- **Error**: `DeleteModelVersionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteModelVersionOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_delete_model_version.py` |
| `DeleteModelVersionErrorBody` | `amazon_fraud_detector/errors/delete_model_version_error.py` |

### client.model_version_api.describe_model_versions

- **Route**: `POST /#DescribeModelVersions`
- **Auth**: `sigv4`
- **Signature**: `def describe_model_versions(x_amz_target: XAmzTargetDescribeModelVersionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeModelVersionsErrorBody]`
- **Error**: `DescribeModelVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeModelVersionsOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_describe_model_versions.py` |
| `DescribeModelVersionsErrorBody` | `amazon_fraud_detector/errors/describe_model_versions_error.py` |

### client.model_version_api.get_model_version

- **Route**: `POST /#GetModelVersion`
- **Auth**: `sigv4`
- **Signature**: `def get_model_version(x_amz_target: XAmzTargetGetModelVersionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetModelVersionErrorBody]`
- **Error**: `GetModelVersionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetModelVersionOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_get_model_version.py` |
| `GetModelVersionErrorBody` | `amazon_fraud_detector/errors/get_model_version_error.py` |

### client.model_version_api.update_model_version

- **Route**: `POST /#UpdateModelVersion`
- **Auth**: `sigv4`
- **Signature**: `def update_model_version(x_amz_target: XAmzTargetUpdateModelVersionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateModelVersionErrorBody]`
- **Error**: `UpdateModelVersionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateModelVersionOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_update_model_version.py` |
| `UpdateModelVersionErrorBody` | `amazon_fraud_detector/errors/update_model_version_error.py` |

