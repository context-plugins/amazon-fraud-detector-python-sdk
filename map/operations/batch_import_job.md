<!-- Generated file — do not edit; regenerated with the SDK. -->

# BatchImportJob — operations

Accessor: `client.batch_import_job` · Source: `amazon_fraud_detector/apis/batch_import_job.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.batch_import_job.cancel_batch_import_job

- **Route**: `POST /#CancelBatchImportJob`
- **Auth**: `sigv4`
- **Signature**: `def cancel_batch_import_job(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CancelBatchImportJobErrorBody]`
- **Error**: `CancelBatchImportJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_fraud_detector/models/enums/x_amz_target.py` |
| `CancelBatchImportJobErrorBody` | `amazon_fraud_detector/errors/cancel_batch_import_job_error.py` |

### client.batch_import_job.create_batch_import_job

- **Route**: `POST /#CreateBatchImportJob`
- **Auth**: `sigv4`
- **Signature**: `def create_batch_import_job(x_amz_target: XAmzTargetCreateBatchImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateBatchImportJobErrorBody]`
- **Error**: `CreateBatchImportJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateBatchImportJobOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_create_batch_import_job.py` |
| `CreateBatchImportJobErrorBody` | `amazon_fraud_detector/errors/create_batch_import_job_error.py` |

### client.batch_import_job.delete_batch_import_job

- **Route**: `POST /#DeleteBatchImportJob`
- **Auth**: `sigv4`
- **Signature**: `def delete_batch_import_job(x_amz_target: XAmzTargetDeleteBatchImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteBatchImportJobErrorBody]`
- **Error**: `DeleteBatchImportJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteBatchImportJobOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_delete_batch_import_job.py` |
| `DeleteBatchImportJobErrorBody` | `amazon_fraud_detector/errors/delete_batch_import_job_error.py` |

### client.batch_import_job.get_batch_import_jobs

- **Route**: `POST /#GetBatchImportJobs`
- **Auth**: `sigv4`
- **Signature**: `def get_batch_import_jobs(x_amz_target: XAmzTargetGetBatchImportJobsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetBatchImportJobsErrorBody]`
- **Error**: `GetBatchImportJobsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetBatchImportJobsOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_get_batch_import_jobs.py` |
| `GetBatchImportJobsErrorBody` | `amazon_fraud_detector/errors/get_batch_import_jobs_error.py` |

