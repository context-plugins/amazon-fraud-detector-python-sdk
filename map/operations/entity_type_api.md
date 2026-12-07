<!-- Generated file — do not edit; regenerated with the SDK. -->

# EntityTypeApi — operations

Accessor: `client.entity_type_api` · Source: `amazon_fraud_detector/apis/entity_type_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.entity_type_api.delete_entity_type

- **Route**: `POST /#DeleteEntityType`
- **Auth**: `sigv4`
- **Signature**: `def delete_entity_type(x_amz_target: XAmzTargetAmazonFraudDetectorEntityTypeApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteEntityTypeErrorBody]`
- **Error**: `DeleteEntityTypeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonFraudDetectorEntityTypeApiOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_entity_type_api.py` |
| `DeleteEntityTypeErrorBody` | `amazon_fraud_detector/errors/delete_entity_type_error.py` |

### client.entity_type_api.get_entity_types

- **Route**: `POST /#GetEntityTypes`
- **Auth**: `sigv4`
- **Signature**: `def get_entity_types(x_amz_target: XAmzTargetGetEntityTypesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetEntityTypesErrorBody]`
- **Error**: `GetEntityTypesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetEntityTypesOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_get_entity_types.py` |
| `GetEntityTypesErrorBody` | `amazon_fraud_detector/errors/get_entity_types_error.py` |

### client.entity_type_api.put_entity_type

- **Route**: `POST /#PutEntityType`
- **Auth**: `sigv4`
- **Signature**: `def put_entity_type(x_amz_target: XAmzTargetPutEntityTypeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutEntityTypeErrorBody]`
- **Error**: `PutEntityTypeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutEntityTypeOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_put_entity_type.py` |
| `PutEntityTypeErrorBody` | `amazon_fraud_detector/errors/put_entity_type_error.py` |

