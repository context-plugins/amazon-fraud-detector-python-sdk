<!-- Generated file — do not edit; regenerated with the SDK. -->

# ModelsApi — operations

Accessor: `client.models_api` · Source: `amazon_fraud_detector/apis/models_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.models_api.create_model

- **Route**: `POST /#CreateModel`
- **Auth**: `sigv4`
- **Signature**: `def create_model(x_amz_target: XAmzTargetAmazonFraudDetectorModelsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateModelErrorBody]`
- **Error**: `CreateModelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonFraudDetectorModelsApiOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_models_api.py` |
| `CreateModelErrorBody` | `amazon_fraud_detector/errors/create_model_error.py` |

### client.models_api.delete_model

- **Route**: `POST /#DeleteModel`
- **Auth**: `sigv4`
- **Signature**: `def delete_model(x_amz_target: XAmzTargetDeleteModelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteModelErrorBody]`
- **Error**: `DeleteModelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteModelOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_delete_model.py` |
| `DeleteModelErrorBody` | `amazon_fraud_detector/errors/delete_model_error.py` |

### client.models_api.get_models

- **Route**: `POST /#GetModels`
- **Auth**: `sigv4`
- **Signature**: `def get_models(x_amz_target: XAmzTargetGetModelsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetModelsErrorBody]`
- **Error**: `GetModelsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetModelsOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_get_models.py` |
| `GetModelsErrorBody` | `amazon_fraud_detector/errors/get_models_error.py` |

### client.models_api.update_model

- **Route**: `POST /#UpdateModel`
- **Auth**: `sigv4`
- **Signature**: `def update_model(x_amz_target: XAmzTargetUpdateModelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateModelErrorBody]`
- **Error**: `UpdateModelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateModelOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_update_model.py` |
| `UpdateModelErrorBody` | `amazon_fraud_detector/errors/update_model_error.py` |

