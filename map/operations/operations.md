<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_fraud_detector/apis/operations.py` · 15 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.get_delete_events_by_event_type_status

- **Route**: `POST /#GetDeleteEventsByEventTypeStatus`
- **Auth**: `sigv4`
- **Signature**: `def get_delete_events_by_event_type_status(x_amz_target: XAmzTargetAmazonFraudDetectorOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDeleteEventsByEventTypeStatusErrorBody]`
- **Error**: `GetDeleteEventsByEventTypeStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonFraudDetectorOperationsApiOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_operations_api.py` |
| `GetDeleteEventsByEventTypeStatusErrorBody` | `amazon_fraud_detector/errors/get_delete_events_by_event_type_status_error.py` |

### client.operations.get_event_prediction_metadata

- **Route**: `POST /#GetEventPredictionMetadata`
- **Auth**: `sigv4`
- **Signature**: `def get_event_prediction_metadata(x_amz_target: XAmzTargetGetEventPredictionMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetEventPredictionMetadataErrorBody]`
- **Error**: `GetEventPredictionMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetEventPredictionMetadataOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_get_event_prediction_metadata.py` |
| `GetEventPredictionMetadataErrorBody` | `amazon_fraud_detector/errors/get_event_prediction_metadata_error.py` |

### client.operations.get_kms_encryption_key

- **Route**: `POST /#GetKMSEncryptionKey`
- **Auth**: `sigv4`
- **Signature**: `def get_kms_encryption_key(x_amz_target: XAmzTargetGetKmsEncryptionKeyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetKmsEncryptionKeyErrorBody]`
- **Error**: `GetKmsEncryptionKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetKmsEncryptionKeyOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_get_kms_encryption_key.py` |
| `GetKmsEncryptionKeyErrorBody` | `amazon_fraud_detector/errors/get_kms_encryption_key_error.py` |

### client.operations.get_list_elements

- **Route**: `POST /#GetListElements`
- **Auth**: `sigv4`
- **Signature**: `def get_list_elements(x_amz_target: XAmzTargetGetListElementsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetListElementsErrorBody]`
- **Error**: `GetListElementsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetListElementsOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_get_list_elements.py` |
| `GetListElementsErrorBody` | `amazon_fraud_detector/errors/get_list_elements_error.py` |

### client.operations.get_lists_metadata

- **Route**: `POST /#GetListsMetadata`
- **Auth**: `sigv4`
- **Signature**: `def get_lists_metadata(x_amz_target: XAmzTargetGetListsMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetListsMetadataErrorBody]`
- **Error**: `GetListsMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetListsMetadataOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_get_lists_metadata.py` |
| `GetListsMetadataErrorBody` | `amazon_fraud_detector/errors/get_lists_metadata_error.py` |

### client.operations.list_event_predictions

- **Route**: `POST /#ListEventPredictions`
- **Auth**: `sigv4`
- **Signature**: `def list_event_predictions(x_amz_target: XAmzTargetListEventPredictionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListEventPredictionsErrorBody]`
- **Error**: `ListEventPredictionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListEventPredictionsOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_list_event_predictions.py` |
| `ListEventPredictionsErrorBody` | `amazon_fraud_detector/errors/list_event_predictions_error.py` |

### client.operations.put_kms_encryption_key

- **Route**: `POST /#PutKMSEncryptionKey`
- **Auth**: `sigv4`
- **Signature**: `def put_kms_encryption_key(x_amz_target: XAmzTargetPutKmsEncryptionKeyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutKmsEncryptionKeyErrorBody]`
- **Error**: `PutKmsEncryptionKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutKmsEncryptionKeyOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_put_kms_encryption_key.py` |
| `PutKmsEncryptionKeyErrorBody` | `amazon_fraud_detector/errors/put_kms_encryption_key_error.py` |

### client.operations.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_fraud_detector/errors/tag_resource_error.py` |

### client.operations.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_fraud_detector/errors/untag_resource_error.py` |

### client.operations.update_detector_version_metadata

- **Route**: `POST /#UpdateDetectorVersionMetadata`
- **Auth**: `sigv4`
- **Signature**: `def update_detector_version_metadata(x_amz_target: XAmzTargetUpdateDetectorVersionMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDetectorVersionMetadataErrorBody]`
- **Error**: `UpdateDetectorVersionMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateDetectorVersionMetadataOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_update_detector_version_metadata.py` |
| `UpdateDetectorVersionMetadataErrorBody` | `amazon_fraud_detector/errors/update_detector_version_metadata_error.py` |

### client.operations.update_detector_version_status

- **Route**: `POST /#UpdateDetectorVersionStatus`
- **Auth**: `sigv4`
- **Signature**: `def update_detector_version_status(x_amz_target: XAmzTargetUpdateDetectorVersionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDetectorVersionStatusErrorBody]`
- **Error**: `UpdateDetectorVersionStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateDetectorVersionStatusOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_update_detector_version_status.py` |
| `UpdateDetectorVersionStatusErrorBody` | `amazon_fraud_detector/errors/update_detector_version_status_error.py` |

### client.operations.update_event_label

- **Route**: `POST /#UpdateEventLabel`
- **Auth**: `sigv4`
- **Signature**: `def update_event_label(x_amz_target: XAmzTargetUpdateEventLabelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateEventLabelErrorBody]`
- **Error**: `UpdateEventLabelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateEventLabelOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_update_event_label.py` |
| `UpdateEventLabelErrorBody` | `amazon_fraud_detector/errors/update_event_label_error.py` |

### client.operations.update_model_version_status

- **Route**: `POST /#UpdateModelVersionStatus`
- **Auth**: `sigv4`
- **Signature**: `def update_model_version_status(x_amz_target: XAmzTargetUpdateModelVersionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateModelVersionStatusErrorBody]`
- **Error**: `UpdateModelVersionStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateModelVersionStatusOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_update_model_version_status.py` |
| `UpdateModelVersionStatusErrorBody` | `amazon_fraud_detector/errors/update_model_version_status_error.py` |

### client.operations.update_rule_metadata

- **Route**: `POST /#UpdateRuleMetadata`
- **Auth**: `sigv4`
- **Signature**: `def update_rule_metadata(x_amz_target: XAmzTargetUpdateRuleMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateRuleMetadataErrorBody]`
- **Error**: `UpdateRuleMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateRuleMetadataOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_update_rule_metadata.py` |
| `UpdateRuleMetadataErrorBody` | `amazon_fraud_detector/errors/update_rule_metadata_error.py` |

### client.operations.update_rule_version

- **Route**: `POST /#UpdateRuleVersion`
- **Auth**: `sigv4`
- **Signature**: `def update_rule_version(x_amz_target: XAmzTargetUpdateRuleVersionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateRuleVersionErrorBody]`
- **Error**: `UpdateRuleVersionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateRuleVersionOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_update_rule_version.py` |
| `UpdateRuleVersionErrorBody` | `amazon_fraud_detector/errors/update_rule_version_error.py` |

