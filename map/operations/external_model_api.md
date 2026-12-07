<!-- Generated file — do not edit; regenerated with the SDK. -->

# ExternalModelApi — operations

Accessor: `client.external_model_api` · Source: `amazon_fraud_detector/apis/external_model_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.external_model_api.delete_external_model

- **Route**: `POST /#DeleteExternalModel`
- **Auth**: `sigv4`
- **Signature**: `def delete_external_model(x_amz_target: XAmzTargetAmazonFraudDetectorExternalModelApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteExternalModelErrorBody]`
- **Error**: `DeleteExternalModelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonFraudDetectorExternalModelApiOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_external_model_api.py` |
| `DeleteExternalModelErrorBody` | `amazon_fraud_detector/errors/delete_external_model_error.py` |

### client.external_model_api.get_external_models

- **Route**: `POST /#GetExternalModels`
- **Auth**: `sigv4`
- **Signature**: `def get_external_models(x_amz_target: XAmzTargetGetExternalModelsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetExternalModelsErrorBody]`
- **Error**: `GetExternalModelsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetExternalModelsOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_get_external_models.py` |
| `GetExternalModelsErrorBody` | `amazon_fraud_detector/errors/get_external_models_error.py` |

### client.external_model_api.put_external_model

- **Route**: `POST /#PutExternalModel`
- **Auth**: `sigv4`
- **Signature**: `def put_external_model(x_amz_target: XAmzTargetPutExternalModelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutExternalModelErrorBody]`
- **Error**: `PutExternalModelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutExternalModelOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_put_external_model.py` |
| `PutExternalModelErrorBody` | `amazon_fraud_detector/errors/put_external_model_error.py` |

