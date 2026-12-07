<!-- Generated file — do not edit; regenerated with the SDK. -->

# BatchPredictionJob — operations

Accessor: `client.batch_prediction_job` · Source: `amazon_fraud_detector/apis/batch_prediction_job.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.batch_prediction_job.cancel_batch_prediction_job

- **Route**: `POST /#CancelBatchPredictionJob`
- **Auth**: `sigv4`
- **Signature**: `def cancel_batch_prediction_job(x_amz_target: XAmzTargetAmazonFraudDetectorBatchPredictionJobApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CancelBatchPredictionJobErrorBody]`
- **Error**: `CancelBatchPredictionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonFraudDetectorBatchPredictionJobApiOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_batch_prediction_job_api.py` |
| `CancelBatchPredictionJobErrorBody` | `amazon_fraud_detector/errors/cancel_batch_prediction_job_error.py` |

### client.batch_prediction_job.create_batch_prediction_job

- **Route**: `POST /#CreateBatchPredictionJob`
- **Auth**: `sigv4`
- **Signature**: `def create_batch_prediction_job(x_amz_target: XAmzTargetCreateBatchPredictionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateBatchPredictionJobErrorBody]`
- **Error**: `CreateBatchPredictionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateBatchPredictionJobOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_create_batch_prediction_job.py` |
| `CreateBatchPredictionJobErrorBody` | `amazon_fraud_detector/errors/create_batch_prediction_job_error.py` |

### client.batch_prediction_job.delete_batch_prediction_job

- **Route**: `POST /#DeleteBatchPredictionJob`
- **Auth**: `sigv4`
- **Signature**: `def delete_batch_prediction_job(x_amz_target: XAmzTargetDeleteBatchPredictionJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteBatchPredictionJobErrorBody]`
- **Error**: `DeleteBatchPredictionJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteBatchPredictionJobOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_delete_batch_prediction_job.py` |
| `DeleteBatchPredictionJobErrorBody` | `amazon_fraud_detector/errors/delete_batch_prediction_job_error.py` |

### client.batch_prediction_job.get_batch_prediction_jobs

- **Route**: `POST /#GetBatchPredictionJobs`
- **Auth**: `sigv4`
- **Signature**: `def get_batch_prediction_jobs(x_amz_target: XAmzTargetGetBatchPredictionJobsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetBatchPredictionJobsErrorBody]`
- **Error**: `GetBatchPredictionJobsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetBatchPredictionJobsOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_get_batch_prediction_jobs.py` |
| `GetBatchPredictionJobsErrorBody` | `amazon_fraud_detector/errors/get_batch_prediction_jobs_error.py` |

