<!-- Generated file — do not edit; regenerated with the SDK. -->

# VariableApi — operations

Accessor: `client.variable_api` · Source: `amazon_fraud_detector/apis/variable_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.variable_api.batch_create_variable

- **Route**: `POST /#BatchCreateVariable`
- **Auth**: `sigv4`
- **Signature**: `def batch_create_variable(x_amz_target: XAmzTargetAmazonFraudDetectorVariableApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchCreateVariableErrorBody]`
- **Error**: `BatchCreateVariableErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonFraudDetectorVariableApiOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_variable_api.py` |
| `BatchCreateVariableErrorBody` | `amazon_fraud_detector/errors/batch_create_variable_error.py` |

### client.variable_api.batch_get_variable

- **Route**: `POST /#BatchGetVariable`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_variable(x_amz_target: XAmzTargetBatchGetVariableOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetVariableErrorBody]`
- **Error**: `BatchGetVariableErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchGetVariableOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_batch_get_variable.py` |
| `BatchGetVariableErrorBody` | `amazon_fraud_detector/errors/batch_get_variable_error.py` |

### client.variable_api.create_variable

- **Route**: `POST /#CreateVariable`
- **Auth**: `sigv4`
- **Signature**: `def create_variable(x_amz_target: XAmzTargetCreateVariableOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateVariableErrorBody]`
- **Error**: `CreateVariableErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateVariableOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_create_variable.py` |
| `CreateVariableErrorBody` | `amazon_fraud_detector/errors/create_variable_error.py` |

### client.variable_api.delete_variable

- **Route**: `POST /#DeleteVariable`
- **Auth**: `sigv4`
- **Signature**: `def delete_variable(x_amz_target: XAmzTargetDeleteVariableOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteVariableErrorBody]`
- **Error**: `DeleteVariableErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteVariableOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_delete_variable.py` |
| `DeleteVariableErrorBody` | `amazon_fraud_detector/errors/delete_variable_error.py` |

### client.variable_api.get_variables

- **Route**: `POST /#GetVariables`
- **Auth**: `sigv4`
- **Signature**: `def get_variables(x_amz_target: XAmzTargetGetVariablesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetVariablesErrorBody]`
- **Error**: `GetVariablesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetVariablesOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_get_variables.py` |
| `GetVariablesErrorBody` | `amazon_fraud_detector/errors/get_variables_error.py` |

### client.variable_api.update_variable

- **Route**: `POST /#UpdateVariable`
- **Auth**: `sigv4`
- **Signature**: `def update_variable(x_amz_target: XAmzTargetUpdateVariableOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateVariableErrorBody]`
- **Error**: `UpdateVariableErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateVariableOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_update_variable.py` |
| `UpdateVariableErrorBody` | `amazon_fraud_detector/errors/update_variable_error.py` |

