# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonFraudDetectorClient](amazon_fraud_detector/client.py)

## BatchImportJob

> Source: [BatchImportJob](amazon_fraud_detector/apis/batch_import_job.py)

<details>
<summary><code>def cancel_batch_import_job(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CancelBatchImportJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels an in-progress batch import job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.batch_import_job.with_raw_response.cancel_batch_import_job(
    XAmzTarget.AWS_HAWKS_NEST_SERVICE_FACADE_CANCEL_BATCH_IMPORT_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelBatchImportJobErrorBody
```

**Async**

```python
result = await async_client.batch_import_job.with_raw_response.cancel_batch_import_job(
    XAmzTarget.AWS_HAWKS_NEST_SERVICE_FACADE_CANCEL_BATCH_IMPORT_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelBatchImportJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_fraud_detector/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [CancelBatchImportJobErrorBody](amazon_fraud_detector/errors/cancel_batch_import_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CancelBatchImportJobErrorBody](amazon_fraud_detector/errors/cancel_batch_import_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_batch_import_job(x_amz_target: XAmzTargetCreateBatchImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateBatchImportJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a batch import job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.batch_import_job.with_raw_response.create_batch_import_job(
    XAmzTargetCreateBatchImportJob.AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_BATCH_IMPORT_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBatchImportJobErrorBody
```

**Async**

```python
result = await async_client.batch_import_job.with_raw_response.create_batch_import_job(
    XAmzTargetCreateBatchImportJob.AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_BATCH_IMPORT_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBatchImportJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateBatchImportJobOrStr](amazon_fraud_detector/models/enums/x_amz_target_create_batch_import_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [CreateBatchImportJobErrorBody](amazon_fraud_detector/errors/create_batch_import_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateBatchImportJobErrorBody](amazon_fraud_detector/errors/create_batch_import_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_batch_import_job(x_amz_target: XAmzTargetDeleteBatchImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteBatchImportJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified batch import job ID record. This action does not delete the data that was batch imported.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.batch_import_job.with_raw_response.delete_batch_import_job(
    XAmzTargetDeleteBatchImportJob.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_BATCH_IMPORT_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBatchImportJobErrorBody
```

**Async**

```python
result = await async_client.batch_import_job.with_raw_response.delete_batch_import_job(
    XAmzTargetDeleteBatchImportJob.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_BATCH_IMPORT_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBatchImportJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteBatchImportJobOrStr](amazon_fraud_detector/models/enums/x_amz_target_delete_batch_import_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [DeleteBatchImportJobErrorBody](amazon_fraud_detector/errors/delete_batch_import_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteBatchImportJobErrorBody](amazon_fraud_detector/errors/delete_batch_import_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_batch_import_jobs(x_amz_target: XAmzTargetGetBatchImportJobsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetBatchImportJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets all batch import jobs or a specific job of the specified ID. This is a paginated API. If you provide a null maxResults, this action retrieves a maximum of 50 records per page. If you provide a maxResults, the value must be between 1 and 50. To get the next page results, provide the pagination token from the GetBatchImportJobsResponse as part of your request. A null pagination token fetches the records from the beginning.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.batch_import_job.with_raw_response.get_batch_import_jobs(
    XAmzTargetGetBatchImportJobs.AWS_HAWKS_NEST_SERVICE_FACADE_GET_BATCH_IMPORT_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBatchImportJobsErrorBody
```

**Async**

```python
result = await async_client.batch_import_job.with_raw_response.get_batch_import_jobs(
    XAmzTargetGetBatchImportJobs.AWS_HAWKS_NEST_SERVICE_FACADE_GET_BATCH_IMPORT_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBatchImportJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetBatchImportJobsOrStr](amazon_fraud_detector/models/enums/x_amz_target_get_batch_import_jobs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [GetBatchImportJobsErrorBody](amazon_fraud_detector/errors/get_batch_import_jobs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetBatchImportJobsErrorBody](amazon_fraud_detector/errors/get_batch_import_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## BatchPredictionJob

> Source: [BatchPredictionJob](amazon_fraud_detector/apis/batch_prediction_job.py)

<details>
<summary><code>def cancel_batch_prediction_job(x_amz_target: XAmzTargetAmazonFraudDetectorBatchPredictionJobApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CancelBatchPredictionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels the specified batch prediction job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.batch_prediction_job.with_raw_response.cancel_batch_prediction_job(
    XAmzTargetAmazonFraudDetectorBatchPredictionJobApi.AWS_HAWKS_NEST_SERVICE_FACADE_CANCEL_BATCH_PREDICTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelBatchPredictionJobErrorBody
```

**Async**

```python
result = await async_client.batch_prediction_job.with_raw_response.cancel_batch_prediction_job(
    XAmzTargetAmazonFraudDetectorBatchPredictionJobApi.AWS_HAWKS_NEST_SERVICE_FACADE_CANCEL_BATCH_PREDICTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelBatchPredictionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonFraudDetectorBatchPredictionJobApiOrStr](amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_batch_prediction_job_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [CancelBatchPredictionJobErrorBody](amazon_fraud_detector/errors/cancel_batch_prediction_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CancelBatchPredictionJobErrorBody](amazon_fraud_detector/errors/cancel_batch_prediction_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_batch_prediction_job(x_amz_target: XAmzTargetCreateBatchPredictionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateBatchPredictionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a batch prediction job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.batch_prediction_job.with_raw_response.create_batch_prediction_job(
    XAmzTargetCreateBatchPredictionJob.AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_BATCH_PREDICTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBatchPredictionJobErrorBody
```

**Async**

```python
result = await async_client.batch_prediction_job.with_raw_response.create_batch_prediction_job(
    XAmzTargetCreateBatchPredictionJob.AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_BATCH_PREDICTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateBatchPredictionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateBatchPredictionJobOrStr](amazon_fraud_detector/models/enums/x_amz_target_create_batch_prediction_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [CreateBatchPredictionJobErrorBody](amazon_fraud_detector/errors/create_batch_prediction_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateBatchPredictionJobErrorBody](amazon_fraud_detector/errors/create_batch_prediction_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_batch_prediction_job(x_amz_target: XAmzTargetDeleteBatchPredictionJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteBatchPredictionJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a batch prediction job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.batch_prediction_job.with_raw_response.delete_batch_prediction_job(
    XAmzTargetDeleteBatchPredictionJob.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_BATCH_PREDICTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBatchPredictionJobErrorBody
```

**Async**

```python
result = await async_client.batch_prediction_job.with_raw_response.delete_batch_prediction_job(
    XAmzTargetDeleteBatchPredictionJob.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_BATCH_PREDICTION_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteBatchPredictionJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteBatchPredictionJobOrStr](amazon_fraud_detector/models/enums/x_amz_target_delete_batch_prediction_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [DeleteBatchPredictionJobErrorBody](amazon_fraud_detector/errors/delete_batch_prediction_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteBatchPredictionJobErrorBody](amazon_fraud_detector/errors/delete_batch_prediction_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_batch_prediction_jobs(x_amz_target: XAmzTargetGetBatchPredictionJobsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetBatchPredictionJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets all batch prediction jobs or a specific job if you specify a job ID. This is a paginated API. If you provide a null maxResults, this action retrieves a maximum of 50 records per page. If you provide a maxResults, the value must be between 1 and 50. To get the next page results, provide the pagination token from the GetBatchPredictionJobsResponse as part of your request. A null pagination token fetches the records from the beginning.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.batch_prediction_job.with_raw_response.get_batch_prediction_jobs(
    XAmzTargetGetBatchPredictionJobs.AWS_HAWKS_NEST_SERVICE_FACADE_GET_BATCH_PREDICTION_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBatchPredictionJobsErrorBody
```

**Async**

```python
result = await async_client.batch_prediction_job.with_raw_response.get_batch_prediction_jobs(
    XAmzTargetGetBatchPredictionJobs.AWS_HAWKS_NEST_SERVICE_FACADE_GET_BATCH_PREDICTION_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBatchPredictionJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetBatchPredictionJobsOrStr](amazon_fraud_detector/models/enums/x_amz_target_get_batch_prediction_jobs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [GetBatchPredictionJobsErrorBody](amazon_fraud_detector/errors/get_batch_prediction_jobs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetBatchPredictionJobsErrorBody](amazon_fraud_detector/errors/get_batch_prediction_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DetectorVersion

> Source: [DetectorVersion](amazon_fraud_detector/apis/detector_version.py)

<details>
<summary><code>def create_detector_version(x_amz_target: XAmzTargetAmazonFraudDetectorDetectorVersionApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDetectorVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a detector version. The detector version starts in a DRAFT status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector_version.with_raw_response.create_detector_version(
    XAmzTargetAmazonFraudDetectorDetectorVersionApi.AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_DETECTOR_VERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDetectorVersionErrorBody
```

**Async**

```python
result = await async_client.detector_version.with_raw_response.create_detector_version(
    XAmzTargetAmazonFraudDetectorDetectorVersionApi.AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_DETECTOR_VERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDetectorVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonFraudDetectorDetectorVersionApiOrStr](amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_detector_version_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [CreateDetectorVersionErrorBody](amazon_fraud_detector/errors/create_detector_version_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDetectorVersionErrorBody](amazon_fraud_detector/errors/create_detector_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_detector_version(x_amz_target: XAmzTargetDeleteDetectorVersionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDetectorVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the detector version. You cannot delete detector versions that are in ACTIVE status. When you delete a detector version, Amazon Fraud Detector permanently deletes the detector and the data is no longer stored in Amazon Fraud Detector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector_version.with_raw_response.delete_detector_version(
    XAmzTargetDeleteDetectorVersion.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_DETECTOR_VERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDetectorVersionErrorBody
```

**Async**

```python
result = await async_client.detector_version.with_raw_response.delete_detector_version(
    XAmzTargetDeleteDetectorVersion.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_DETECTOR_VERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDetectorVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDetectorVersionOrStr](amazon_fraud_detector/models/enums/x_amz_target_delete_detector_version.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [DeleteDetectorVersionErrorBody](amazon_fraud_detector/errors/delete_detector_version_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDetectorVersionErrorBody](amazon_fraud_detector/errors/delete_detector_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_detector_version(x_amz_target: XAmzTargetGetDetectorVersionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDetectorVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a particular detector version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector_version.with_raw_response.get_detector_version(
    XAmzTargetGetDetectorVersion.AWS_HAWKS_NEST_SERVICE_FACADE_GET_DETECTOR_VERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDetectorVersionErrorBody
```

**Async**

```python
result = await async_client.detector_version.with_raw_response.get_detector_version(
    XAmzTargetGetDetectorVersion.AWS_HAWKS_NEST_SERVICE_FACADE_GET_DETECTOR_VERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDetectorVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDetectorVersionOrStr](amazon_fraud_detector/models/enums/x_amz_target_get_detector_version.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [GetDetectorVersionErrorBody](amazon_fraud_detector/errors/get_detector_version_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDetectorVersionErrorBody](amazon_fraud_detector/errors/get_detector_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_detector_version(x_amz_target: XAmzTargetUpdateDetectorVersionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateDetectorVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a detector version. The detector version attributes that you can update include models, external model endpoints, rules, rule execution mode, and description. You can only update a DRAFT detector version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detector_version.with_raw_response.update_detector_version(
    XAmzTargetUpdateDetectorVersion.AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_DETECTOR_VERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDetectorVersionErrorBody
```

**Async**

```python
result = await async_client.detector_version.with_raw_response.update_detector_version(
    XAmzTargetUpdateDetectorVersion.AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_DETECTOR_VERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDetectorVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateDetectorVersionOrStr](amazon_fraud_detector/models/enums/x_amz_target_update_detector_version.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [UpdateDetectorVersionErrorBody](amazon_fraud_detector/errors/update_detector_version_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateDetectorVersionErrorBody](amazon_fraud_detector/errors/update_detector_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Detectors

> Source: [Detectors](amazon_fraud_detector/apis/detectors.py)

<details>
<summary><code>def delete_detector(x_amz_target: XAmzTargetAmazonFraudDetectorDetectorsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDetectorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the detector. Before deleting a detector, you must first delete all detector versions and rule versions associated with the detector. When you delete a detector, Amazon Fraud Detector permanently deletes the detector and the data is no longer stored in Amazon Fraud Detector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detectors.with_raw_response.delete_detector(
    XAmzTargetAmazonFraudDetectorDetectorsApi.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_DETECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDetectorErrorBody
```

**Async**

```python
result = await async_client.detectors.with_raw_response.delete_detector(
    XAmzTargetAmazonFraudDetectorDetectorsApi.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_DETECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDetectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonFraudDetectorDetectorsApiOrStr](amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_detectors_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [DeleteDetectorErrorBody](amazon_fraud_detector/errors/delete_detector_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDetectorErrorBody](amazon_fraud_detector/errors/delete_detector_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_detector(x_amz_target: XAmzTargetDescribeDetectorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDetectorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets all versions for a specified detector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detectors.with_raw_response.describe_detector(
    XAmzTargetDescribeDetector.AWS_HAWKS_NEST_SERVICE_FACADE_DESCRIBE_DETECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDetectorErrorBody
```

**Async**

```python
result = await async_client.detectors.with_raw_response.describe_detector(
    XAmzTargetDescribeDetector.AWS_HAWKS_NEST_SERVICE_FACADE_DESCRIBE_DETECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDetectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDetectorOrStr](amazon_fraud_detector/models/enums/x_amz_target_describe_detector.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [DescribeDetectorErrorBody](amazon_fraud_detector/errors/describe_detector_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDetectorErrorBody](amazon_fraud_detector/errors/describe_detector_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_detectors(x_amz_target: XAmzTargetGetDetectorsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDetectorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets all detectors or a single detector if a detectorId is specified. This is a paginated API. If you provide a null maxResults, this action retrieves a maximum of 10 records per page. If you provide a maxResults, the value must be between 5 and 10. To get the next page results, provide the pagination token from the GetDetectorsResponse as part of your request. A null pagination token fetches the records from the beginning.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detectors.with_raw_response.get_detectors(
    XAmzTargetGetDetectors.AWS_HAWKS_NEST_SERVICE_FACADE_GET_DETECTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDetectorsErrorBody
```

**Async**

```python
result = await async_client.detectors.with_raw_response.get_detectors(
    XAmzTargetGetDetectors.AWS_HAWKS_NEST_SERVICE_FACADE_GET_DETECTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDetectorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDetectorsOrStr](amazon_fraud_detector/models/enums/x_amz_target_get_detectors.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [GetDetectorsErrorBody](amazon_fraud_detector/errors/get_detectors_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDetectorsErrorBody](amazon_fraud_detector/errors/get_detectors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_detector(x_amz_target: XAmzTargetPutDetectorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutDetectorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a detector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.detectors.with_raw_response.put_detector(
    XAmzTargetPutDetector.AWS_HAWKS_NEST_SERVICE_FACADE_PUT_DETECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDetectorErrorBody
```

**Async**

```python
result = await async_client.detectors.with_raw_response.put_detector(
    XAmzTargetPutDetector.AWS_HAWKS_NEST_SERVICE_FACADE_PUT_DETECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDetectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutDetectorOrStr](amazon_fraud_detector/models/enums/x_amz_target_put_detector.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [PutDetectorErrorBody](amazon_fraud_detector/errors/put_detector_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutDetectorErrorBody](amazon_fraud_detector/errors/put_detector_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## EntityTypeApi

> Source: [EntityTypeApi](amazon_fraud_detector/apis/entity_type_api.py)

<details>
<summary><code>def delete_entity_type(x_amz_target: XAmzTargetAmazonFraudDetectorEntityTypeApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteEntityTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an entity type. You cannot delete an entity type that is included in an event type. When you delete an entity type, Amazon Fraud Detector permanently deletes that entity type and the data is no longer stored in Amazon Fraud Detector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.entity_type_api.with_raw_response.delete_entity_type(
    XAmzTargetAmazonFraudDetectorEntityTypeApi.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_ENTITY_TYPE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEntityTypeErrorBody
```

**Async**

```python
result = await async_client.entity_type_api.with_raw_response.delete_entity_type(
    XAmzTargetAmazonFraudDetectorEntityTypeApi.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_ENTITY_TYPE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEntityTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonFraudDetectorEntityTypeApiOrStr](amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_entity_type_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [DeleteEntityTypeErrorBody](amazon_fraud_detector/errors/delete_entity_type_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteEntityTypeErrorBody](amazon_fraud_detector/errors/delete_entity_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_entity_types(x_amz_target: XAmzTargetGetEntityTypesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetEntityTypesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets all entity types or a specific entity type if a name is specified. This is a paginated API. If you provide a null maxResults, this action retrieves a maximum of 10 records per page. If you provide a maxResults, the value must be between 5 and 10. To get the next page results, provide the pagination token from the GetEntityTypesResponse as part of your request. A null pagination token fetches the records from the beginning.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.entity_type_api.with_raw_response.get_entity_types(
    XAmzTargetGetEntityTypes.AWS_HAWKS_NEST_SERVICE_FACADE_GET_ENTITY_TYPES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEntityTypesErrorBody
```

**Async**

```python
result = await async_client.entity_type_api.with_raw_response.get_entity_types(
    XAmzTargetGetEntityTypes.AWS_HAWKS_NEST_SERVICE_FACADE_GET_ENTITY_TYPES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEntityTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetEntityTypesOrStr](amazon_fraud_detector/models/enums/x_amz_target_get_entity_types.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [GetEntityTypesErrorBody](amazon_fraud_detector/errors/get_entity_types_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetEntityTypesErrorBody](amazon_fraud_detector/errors/get_entity_types_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_entity_type(x_amz_target: XAmzTargetPutEntityTypeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutEntityTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates an entity type. An entity represents who is performing the event. As part of a fraud prediction, you pass the entity ID to indicate the specific entity who performed the event. An entity type classifies the entity. Example classifications include customer, merchant, or account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.entity_type_api.with_raw_response.put_entity_type(
    XAmzTargetPutEntityType.AWS_HAWKS_NEST_SERVICE_FACADE_PUT_ENTITY_TYPE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutEntityTypeErrorBody
```

**Async**

```python
result = await async_client.entity_type_api.with_raw_response.put_entity_type(
    XAmzTargetPutEntityType.AWS_HAWKS_NEST_SERVICE_FACADE_PUT_ENTITY_TYPE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutEntityTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutEntityTypeOrStr](amazon_fraud_detector/models/enums/x_amz_target_put_entity_type.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [PutEntityTypeErrorBody](amazon_fraud_detector/errors/put_entity_type_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutEntityTypeErrorBody](amazon_fraud_detector/errors/put_entity_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## EventApi

> Source: [EventApi](amazon_fraud_detector/apis/event_api.py)

<details>
<summary><code>def delete_event(x_amz_target: XAmzTargetAmazonFraudDetectorEventApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified event. When you delete an event, Amazon Fraud Detector permanently deletes that event and the event data is no longer stored in Amazon Fraud Detector. If deleteAuditHistory is True, event data is available through search for up to 30 seconds after the delete operation is completed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_api.with_raw_response.delete_event(
    XAmzTargetAmazonFraudDetectorEventApi.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_EVENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventErrorBody
```

**Async**

```python
result = await async_client.event_api.with_raw_response.delete_event(
    XAmzTargetAmazonFraudDetectorEventApi.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_EVENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonFraudDetectorEventApiOrStr](amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_event_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [DeleteEventErrorBody](amazon_fraud_detector/errors/delete_event_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteEventErrorBody](amazon_fraud_detector/errors/delete_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_events_by_event_type(x_amz_target: XAmzTargetDeleteEventsByEventTypeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteEventsByEventTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes all events of a particular event type.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_api.with_raw_response.delete_events_by_event_type(
    XAmzTargetDeleteEventsByEventType.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_EVENTS_BY_EVENT_TYPE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventsByEventTypeErrorBody
```

**Async**

```python
result = await async_client.event_api.with_raw_response.delete_events_by_event_type(
    XAmzTargetDeleteEventsByEventType.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_EVENTS_BY_EVENT_TYPE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventsByEventTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteEventsByEventTypeOrStr](amazon_fraud_detector/models/enums/x_amz_target_delete_events_by_event_type.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [DeleteEventsByEventTypeErrorBody](amazon_fraud_detector/errors/delete_events_by_event_type_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteEventsByEventTypeErrorBody](amazon_fraud_detector/errors/delete_events_by_event_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_event(x_amz_target: XAmzTargetGetEventOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves details of events stored with Amazon Fraud Detector. This action does not retrieve prediction results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_api.with_raw_response.get_event(XAmzTargetGetEvent.AWS_HAWKS_NEST_SERVICE_FACADE_GET_EVENT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventErrorBody
```

**Async**

```python
result = await async_client.event_api.with_raw_response.get_event(
    XAmzTargetGetEvent.AWS_HAWKS_NEST_SERVICE_FACADE_GET_EVENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetEventOrStr](amazon_fraud_detector/models/enums/x_amz_target_get_event.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [GetEventErrorBody](amazon_fraud_detector/errors/get_event_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetEventErrorBody](amazon_fraud_detector/errors/get_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def send_event(x_amz_target: XAmzTargetSendEventOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SendEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stores events in Amazon Fraud Detector without generating fraud predictions for those events. For example, you can use SendEvent to upload a historical dataset, which you can then later use to train a model.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_api.with_raw_response.send_event(XAmzTargetSendEvent.AWS_HAWKS_NEST_SERVICE_FACADE_SEND_EVENT)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendEventErrorBody
```

**Async**

```python
result = await async_client.event_api.with_raw_response.send_event(
    XAmzTargetSendEvent.AWS_HAWKS_NEST_SERVICE_FACADE_SEND_EVENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSendEventOrStr](amazon_fraud_detector/models/enums/x_amz_target_send_event.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [SendEventErrorBody](amazon_fraud_detector/errors/send_event_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SendEventErrorBody](amazon_fraud_detector/errors/send_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## EventTypes

> Source: [EventTypes](amazon_fraud_detector/apis/event_types.py)

<details>
<summary><code>def delete_event_type(x_amz_target: XAmzTargetAmazonFraudDetectorEventTypesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteEventTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an event type. You cannot delete an event type that is used in a detector or a model. When you delete an event type, Amazon Fraud Detector permanently deletes that event type and the data is no longer stored in Amazon Fraud Detector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_types.with_raw_response.delete_event_type(
    XAmzTargetAmazonFraudDetectorEventTypesApi.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_EVENT_TYPE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventTypeErrorBody
```

**Async**

```python
result = await async_client.event_types.with_raw_response.delete_event_type(
    XAmzTargetAmazonFraudDetectorEventTypesApi.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_EVENT_TYPE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonFraudDetectorEventTypesApiOrStr](amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_event_types_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [DeleteEventTypeErrorBody](amazon_fraud_detector/errors/delete_event_type_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteEventTypeErrorBody](amazon_fraud_detector/errors/delete_event_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_event_types(x_amz_target: XAmzTargetGetEventTypesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetEventTypesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets all event types or a specific event type if name is provided. This is a paginated API. If you provide a null maxResults, this action retrieves a maximum of 10 records per page. If you provide a maxResults, the value must be between 5 and 10. To get the next page results, provide the pagination token from the GetEventTypesResponse as part of your request. A null pagination token fetches the records from the beginning.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_types.with_raw_response.get_event_types(
    XAmzTargetGetEventTypes.AWS_HAWKS_NEST_SERVICE_FACADE_GET_EVENT_TYPES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventTypesErrorBody
```

**Async**

```python
result = await async_client.event_types.with_raw_response.get_event_types(
    XAmzTargetGetEventTypes.AWS_HAWKS_NEST_SERVICE_FACADE_GET_EVENT_TYPES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetEventTypesOrStr](amazon_fraud_detector/models/enums/x_amz_target_get_event_types.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [GetEventTypesErrorBody](amazon_fraud_detector/errors/get_event_types_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetEventTypesErrorBody](amazon_fraud_detector/errors/get_event_types_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_event_type(x_amz_target: XAmzTargetPutEventTypeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutEventTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates an event type. An event is a business activity that is evaluated for fraud risk. With Amazon Fraud Detector, you generate fraud predictions for events. An event type defines the structure for an event sent to Amazon Fraud Detector. This includes the variables sent as part of the event, the entity performing the event (such as a customer), and the labels that classify the event. Example event types include online payment transactions, account registrations, and authentications.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_types.with_raw_response.put_event_type(
    XAmzTargetPutEventType.AWS_HAWKS_NEST_SERVICE_FACADE_PUT_EVENT_TYPE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutEventTypeErrorBody
```

**Async**

```python
result = await async_client.event_types.with_raw_response.put_event_type(
    XAmzTargetPutEventType.AWS_HAWKS_NEST_SERVICE_FACADE_PUT_EVENT_TYPE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutEventTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutEventTypeOrStr](amazon_fraud_detector/models/enums/x_amz_target_put_event_type.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [PutEventTypeErrorBody](amazon_fraud_detector/errors/put_event_type_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutEventTypeErrorBody](amazon_fraud_detector/errors/put_event_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ExternalModelApi

> Source: [ExternalModelApi](amazon_fraud_detector/apis/external_model_api.py)

<details>
<summary><code>def delete_external_model(x_amz_target: XAmzTargetAmazonFraudDetectorExternalModelApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteExternalModelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a SageMaker model from Amazon Fraud Detector. You can remove an Amazon SageMaker model if it is not associated with a detector version. Removing a SageMaker model disconnects it from Amazon Fraud Detector, but the model remains available in SageMaker.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.external_model_api.with_raw_response.delete_external_model(
    XAmzTargetAmazonFraudDetectorExternalModelApi.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_EXTERNAL_MODEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteExternalModelErrorBody
```

**Async**

```python
result = await async_client.external_model_api.with_raw_response.delete_external_model(
    XAmzTargetAmazonFraudDetectorExternalModelApi.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_EXTERNAL_MODEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteExternalModelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonFraudDetectorExternalModelApiOrStr](amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_external_model_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [DeleteExternalModelErrorBody](amazon_fraud_detector/errors/delete_external_model_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteExternalModelErrorBody](amazon_fraud_detector/errors/delete_external_model_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_external_models(x_amz_target: XAmzTargetGetExternalModelsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetExternalModelsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the details for one or more Amazon SageMaker models that have been imported into the service. This is a paginated API. If you provide a null maxResults, this actions retrieves a maximum of 10 records per page. If you provide a maxResults, the value must be between 5 and 10. To get the next page results, provide the pagination token from the GetExternalModelsResult as part of your request. A null pagination token fetches the records from the beginning.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.external_model_api.with_raw_response.get_external_models(
    XAmzTargetGetExternalModels.AWS_HAWKS_NEST_SERVICE_FACADE_GET_EXTERNAL_MODELS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetExternalModelsErrorBody
```

**Async**

```python
result = await async_client.external_model_api.with_raw_response.get_external_models(
    XAmzTargetGetExternalModels.AWS_HAWKS_NEST_SERVICE_FACADE_GET_EXTERNAL_MODELS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetExternalModelsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetExternalModelsOrStr](amazon_fraud_detector/models/enums/x_amz_target_get_external_models.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [GetExternalModelsErrorBody](amazon_fraud_detector/errors/get_external_models_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetExternalModelsErrorBody](amazon_fraud_detector/errors/get_external_models_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_external_model(x_amz_target: XAmzTargetPutExternalModelOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutExternalModelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates an Amazon SageMaker model endpoint. You can also use this action to update the configuration of the model endpoint, including the IAM role and/or the mapped variables.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.external_model_api.with_raw_response.put_external_model(
    XAmzTargetPutExternalModel.AWS_HAWKS_NEST_SERVICE_FACADE_PUT_EXTERNAL_MODEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutExternalModelErrorBody
```

**Async**

```python
result = await async_client.external_model_api.with_raw_response.put_external_model(
    XAmzTargetPutExternalModel.AWS_HAWKS_NEST_SERVICE_FACADE_PUT_EXTERNAL_MODEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutExternalModelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutExternalModelOrStr](amazon_fraud_detector/models/enums/x_amz_target_put_external_model.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [PutExternalModelErrorBody](amazon_fraud_detector/errors/put_external_model_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutExternalModelErrorBody](amazon_fraud_detector/errors/put_external_model_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Labels

> Source: [Labels](amazon_fraud_detector/apis/labels.py)

<details>
<summary><code>def delete_label(x_amz_target: XAmzTargetAmazonFraudDetectorLabelsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLabelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a label. You cannot delete labels that are included in an event type in Amazon Fraud Detector. You cannot delete a label assigned to an event ID. You must first delete the relevant event ID. When you delete a label, Amazon Fraud Detector permanently deletes that label and the data is no longer stored in Amazon Fraud Detector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.labels.with_raw_response.delete_label(
    XAmzTargetAmazonFraudDetectorLabelsApi.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_LABEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLabelErrorBody
```

**Async**

```python
result = await async_client.labels.with_raw_response.delete_label(
    XAmzTargetAmazonFraudDetectorLabelsApi.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_LABEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLabelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonFraudDetectorLabelsApiOrStr](amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_labels_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [DeleteLabelErrorBody](amazon_fraud_detector/errors/delete_label_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLabelErrorBody](amazon_fraud_detector/errors/delete_label_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_labels(x_amz_target: XAmzTargetGetLabelsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLabelsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets all labels or a specific label if name is provided. This is a paginated API. If you provide a null maxResults, this action retrieves a maximum of 50 records per page. If you provide a maxResults, the value must be between 10 and 50. To get the next page results, provide the pagination token from the GetGetLabelsResponse as part of your request. A null pagination token fetches the records from the beginning.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.labels.with_raw_response.get_labels(XAmzTargetGetLabels.AWS_HAWKS_NEST_SERVICE_FACADE_GET_LABELS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLabelsErrorBody
```

**Async**

```python
result = await async_client.labels.with_raw_response.get_labels(
    XAmzTargetGetLabels.AWS_HAWKS_NEST_SERVICE_FACADE_GET_LABELS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLabelsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLabelsOrStr](amazon_fraud_detector/models/enums/x_amz_target_get_labels.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [GetLabelsErrorBody](amazon_fraud_detector/errors/get_labels_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLabelsErrorBody](amazon_fraud_detector/errors/get_labels_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_label(x_amz_target: XAmzTargetPutLabelOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutLabelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates label. A label classifies an event as fraudulent or legitimate. Labels are associated with event types and used to train supervised machine learning models in Amazon Fraud Detector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.labels.with_raw_response.put_label(XAmzTargetPutLabel.AWS_HAWKS_NEST_SERVICE_FACADE_PUT_LABEL)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutLabelErrorBody
```

**Async**

```python
result = await async_client.labels.with_raw_response.put_label(
    XAmzTargetPutLabel.AWS_HAWKS_NEST_SERVICE_FACADE_PUT_LABEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutLabelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutLabelOrStr](amazon_fraud_detector/models/enums/x_amz_target_put_label.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [PutLabelErrorBody](amazon_fraud_detector/errors/put_label_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutLabelErrorBody](amazon_fraud_detector/errors/put_label_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ListApi

> Source: [ListApi](amazon_fraud_detector/apis/list_api.py)

<details>
<summary><code>def create_list(x_amz_target: XAmzTargetAmazonFraudDetectorListApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a list. List is a set of input data for a variable in your event dataset. You use the input data in a rule that's associated with your detector. For more information, see Lists.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.create_list(
    XAmzTargetAmazonFraudDetectorListApi.AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_LIST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateListErrorBody
```

**Async**

```python
result = await async_client.list_api.with_raw_response.create_list(
    XAmzTargetAmazonFraudDetectorListApi.AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_LIST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonFraudDetectorListApiOrStr](amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_list_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [CreateListErrorBody](amazon_fraud_detector/errors/create_list_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateListErrorBody](amazon_fraud_detector/errors/create_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_list(x_amz_target: XAmzTargetDeleteListOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the list, provided it is not used in a rule. When you delete a list, Amazon Fraud Detector permanently deletes that list and the elements in the list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.delete_list(XAmzTargetDeleteList.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_LIST)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteListErrorBody
```

**Async**

```python
result = await async_client.list_api.with_raw_response.delete_list(
    XAmzTargetDeleteList.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_LIST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteListOrStr](amazon_fraud_detector/models/enums/x_amz_target_delete_list.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [DeleteListErrorBody](amazon_fraud_detector/errors/delete_list_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteListErrorBody](amazon_fraud_detector/errors/delete_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_list(x_amz_target: XAmzTargetUpdateListOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.update_list(XAmzTargetUpdateList.AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_LIST)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateListErrorBody
```

**Async**

```python
result = await async_client.list_api.with_raw_response.update_list(
    XAmzTargetUpdateList.AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_LIST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateListOrStr](amazon_fraud_detector/models/enums/x_amz_target_update_list.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [UpdateListErrorBody](amazon_fraud_detector/errors/update_list_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateListErrorBody](amazon_fraud_detector/errors/update_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ModelVersionApi

> Source: [ModelVersionApi](amazon_fraud_detector/apis/model_version_api.py)

<details>
<summary><code>def create_model_version(x_amz_target: XAmzTargetAmazonFraudDetectorModelVersionApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateModelVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a version of the model using the specified model type and model id.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.model_version_api.with_raw_response.create_model_version(
    XAmzTargetAmazonFraudDetectorModelVersionApi.AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_MODEL_VERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateModelVersionErrorBody
```

**Async**

```python
result = await async_client.model_version_api.with_raw_response.create_model_version(
    XAmzTargetAmazonFraudDetectorModelVersionApi.AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_MODEL_VERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateModelVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonFraudDetectorModelVersionApiOrStr](amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_model_version_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [CreateModelVersionErrorBody](amazon_fraud_detector/errors/create_model_version_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateModelVersionErrorBody](amazon_fraud_detector/errors/create_model_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_model_version(x_amz_target: XAmzTargetDeleteModelVersionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteModelVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a model version. You can delete models and model versions in Amazon Fraud Detector, provided that they are not associated with a detector version. When you delete a model version, Amazon Fraud Detector permanently deletes that model version and the data is no longer stored in Amazon Fraud Detector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.model_version_api.with_raw_response.delete_model_version(
    XAmzTargetDeleteModelVersion.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_MODEL_VERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteModelVersionErrorBody
```

**Async**

```python
result = await async_client.model_version_api.with_raw_response.delete_model_version(
    XAmzTargetDeleteModelVersion.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_MODEL_VERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteModelVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteModelVersionOrStr](amazon_fraud_detector/models/enums/x_amz_target_delete_model_version.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [DeleteModelVersionErrorBody](amazon_fraud_detector/errors/delete_model_version_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteModelVersionErrorBody](amazon_fraud_detector/errors/delete_model_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_model_versions(x_amz_target: XAmzTargetDescribeModelVersionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeModelVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets all of the model versions for the specified model type or for the specified model type and model ID. You can also get details for a single, specified model version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.model_version_api.with_raw_response.describe_model_versions(
    XAmzTargetDescribeModelVersions.AWS_HAWKS_NEST_SERVICE_FACADE_DESCRIBE_MODEL_VERSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeModelVersionsErrorBody
```

**Async**

```python
result = await async_client.model_version_api.with_raw_response.describe_model_versions(
    XAmzTargetDescribeModelVersions.AWS_HAWKS_NEST_SERVICE_FACADE_DESCRIBE_MODEL_VERSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeModelVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeModelVersionsOrStr](amazon_fraud_detector/models/enums/x_amz_target_describe_model_versions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [DescribeModelVersionsErrorBody](amazon_fraud_detector/errors/describe_model_versions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeModelVersionsErrorBody](amazon_fraud_detector/errors/describe_model_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_model_version(x_amz_target: XAmzTargetGetModelVersionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetModelVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the details of the specified model version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.model_version_api.with_raw_response.get_model_version(
    XAmzTargetGetModelVersion.AWS_HAWKS_NEST_SERVICE_FACADE_GET_MODEL_VERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetModelVersionErrorBody
```

**Async**

```python
result = await async_client.model_version_api.with_raw_response.get_model_version(
    XAmzTargetGetModelVersion.AWS_HAWKS_NEST_SERVICE_FACADE_GET_MODEL_VERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetModelVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetModelVersionOrStr](amazon_fraud_detector/models/enums/x_amz_target_get_model_version.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [GetModelVersionErrorBody](amazon_fraud_detector/errors/get_model_version_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetModelVersionErrorBody](amazon_fraud_detector/errors/get_model_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_model_version(x_amz_target: XAmzTargetUpdateModelVersionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateModelVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a model version. Updating a model version retrains an existing model version using updated training data and produces a new minor version of the model. You can update the training data set location and data access role attributes using this action. This action creates and trains a new minor version of the model, for example version 1.01, 1.02, 1.03.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.model_version_api.with_raw_response.update_model_version(
    XAmzTargetUpdateModelVersion.AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_MODEL_VERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateModelVersionErrorBody
```

**Async**

```python
result = await async_client.model_version_api.with_raw_response.update_model_version(
    XAmzTargetUpdateModelVersion.AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_MODEL_VERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateModelVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateModelVersionOrStr](amazon_fraud_detector/models/enums/x_amz_target_update_model_version.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [UpdateModelVersionErrorBody](amazon_fraud_detector/errors/update_model_version_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateModelVersionErrorBody](amazon_fraud_detector/errors/update_model_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ModelsApi

> Source: [ModelsApi](amazon_fraud_detector/apis/models_api.py)

<details>
<summary><code>def create_model(x_amz_target: XAmzTargetAmazonFraudDetectorModelsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateModelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a model using the specified model type.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.models_api.with_raw_response.create_model(
    XAmzTargetAmazonFraudDetectorModelsApi.AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_MODEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateModelErrorBody
```

**Async**

```python
result = await async_client.models_api.with_raw_response.create_model(
    XAmzTargetAmazonFraudDetectorModelsApi.AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_MODEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateModelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonFraudDetectorModelsApiOrStr](amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_models_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [CreateModelErrorBody](amazon_fraud_detector/errors/create_model_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateModelErrorBody](amazon_fraud_detector/errors/create_model_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_model(x_amz_target: XAmzTargetDeleteModelOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteModelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a model. You can delete models and model versions in Amazon Fraud Detector, provided that they are not associated with a detector version. When you delete a model, Amazon Fraud Detector permanently deletes that model and the data is no longer stored in Amazon Fraud Detector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.models_api.with_raw_response.delete_model(
    XAmzTargetDeleteModel.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_MODEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteModelErrorBody
```

**Async**

```python
result = await async_client.models_api.with_raw_response.delete_model(
    XAmzTargetDeleteModel.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_MODEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteModelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteModelOrStr](amazon_fraud_detector/models/enums/x_amz_target_delete_model.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [DeleteModelErrorBody](amazon_fraud_detector/errors/delete_model_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteModelErrorBody](amazon_fraud_detector/errors/delete_model_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_models(x_amz_target: XAmzTargetGetModelsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetModelsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets one or more models. Gets all models for the Amazon Web Services account if no model type and no model id provided. Gets all models for the Amazon Web Services account and model type, if the model type is specified but model id is not provided. Gets a specific model if (model type, model id) tuple is specified. This is a paginated API. If you provide a null maxResults, this action retrieves a maximum of 10 records per page. If you provide a maxResults, the value must be between 1 and 10. To get the next page results, provide the pagination token from the response as part of your request. A null pagination token fetches the records from the beginning.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.models_api.with_raw_response.get_models(XAmzTargetGetModels.AWS_HAWKS_NEST_SERVICE_FACADE_GET_MODELS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetModelsErrorBody
```

**Async**

```python
result = await async_client.models_api.with_raw_response.get_models(
    XAmzTargetGetModels.AWS_HAWKS_NEST_SERVICE_FACADE_GET_MODELS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetModelsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetModelsOrStr](amazon_fraud_detector/models/enums/x_amz_target_get_models.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [GetModelsErrorBody](amazon_fraud_detector/errors/get_models_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetModelsErrorBody](amazon_fraud_detector/errors/get_models_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_model(x_amz_target: XAmzTargetUpdateModelOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateModelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates model description.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.models_api.with_raw_response.update_model(
    XAmzTargetUpdateModel.AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_MODEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateModelErrorBody
```

**Async**

```python
result = await async_client.models_api.with_raw_response.update_model(
    XAmzTargetUpdateModel.AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_MODEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateModelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateModelOrStr](amazon_fraud_detector/models/enums/x_amz_target_update_model.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [UpdateModelErrorBody](amazon_fraud_detector/errors/update_model_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateModelErrorBody](amazon_fraud_detector/errors/update_model_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_fraud_detector/apis/operations.py)

<details>
<summary><code>def get_delete_events_by_event_type_status(x_amz_target: XAmzTargetAmazonFraudDetectorOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDeleteEventsByEventTypeStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the status of a DeleteEventsByEventType action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_delete_events_by_event_type_status(
    XAmzTargetAmazonFraudDetectorOperationsApi.AWS_HAWKS_NEST_SERVICE_FACADE_GET_DELETE_EVENTS_BY_EVENT_TYPE_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeleteEventsByEventTypeStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_delete_events_by_event_type_status(
    XAmzTargetAmazonFraudDetectorOperationsApi.AWS_HAWKS_NEST_SERVICE_FACADE_GET_DELETE_EVENTS_BY_EVENT_TYPE_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeleteEventsByEventTypeStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonFraudDetectorOperationsApiOrStr](amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [GetDeleteEventsByEventTypeStatusErrorBody](amazon_fraud_detector/errors/get_delete_events_by_event_type_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDeleteEventsByEventTypeStatusErrorBody](amazon_fraud_detector/errors/get_delete_events_by_event_type_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_event_prediction_metadata(x_amz_target: XAmzTargetGetEventPredictionMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetEventPredictionMetadataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets details of the past fraud predictions for the specified event ID, event type, detector ID, and detector version ID that was generated in the specified time period.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_event_prediction_metadata(
    XAmzTargetGetEventPredictionMetadata.AWS_HAWKS_NEST_SERVICE_FACADE_GET_EVENT_PREDICTION_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventPredictionMetadataErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_event_prediction_metadata(
    XAmzTargetGetEventPredictionMetadata.AWS_HAWKS_NEST_SERVICE_FACADE_GET_EVENT_PREDICTION_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventPredictionMetadataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetEventPredictionMetadataOrStr](amazon_fraud_detector/models/enums/x_amz_target_get_event_prediction_metadata.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [GetEventPredictionMetadataErrorBody](amazon_fraud_detector/errors/get_event_prediction_metadata_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetEventPredictionMetadataErrorBody](amazon_fraud_detector/errors/get_event_prediction_metadata_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_kms_encryption_key(x_amz_target: XAmzTargetGetKmsEncryptionKeyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetKmsEncryptionKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the encryption key if a KMS key has been specified to be used to encrypt content in Amazon Fraud Detector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_kms_encryption_key(
    XAmzTargetGetKmsEncryptionKey.AWS_HAWKS_NEST_SERVICE_FACADE_GET_KMS_ENCRYPTION_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetKmsEncryptionKeyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_kms_encryption_key(
    XAmzTargetGetKmsEncryptionKey.AWS_HAWKS_NEST_SERVICE_FACADE_GET_KMS_ENCRYPTION_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetKmsEncryptionKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetKmsEncryptionKeyOrStr](amazon_fraud_detector/models/enums/x_amz_target_get_kms_encryption_key.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [GetKmsEncryptionKeyErrorBody](amazon_fraud_detector/errors/get_kms_encryption_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetKmsEncryptionKeyErrorBody](amazon_fraud_detector/errors/get_kms_encryption_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_list_elements(x_amz_target: XAmzTargetGetListElementsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetListElementsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets all the elements in the specified list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_list_elements(
    XAmzTargetGetListElements.AWS_HAWKS_NEST_SERVICE_FACADE_GET_LIST_ELEMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetListElementsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_list_elements(
    XAmzTargetGetListElements.AWS_HAWKS_NEST_SERVICE_FACADE_GET_LIST_ELEMENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetListElementsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetListElementsOrStr](amazon_fraud_detector/models/enums/x_amz_target_get_list_elements.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [GetListElementsErrorBody](amazon_fraud_detector/errors/get_list_elements_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetListElementsErrorBody](amazon_fraud_detector/errors/get_list_elements_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lists_metadata(x_amz_target: XAmzTargetGetListsMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetListsMetadataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the metadata of either all the lists under the account or the specified list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_lists_metadata(
    XAmzTargetGetListsMetadata.AWS_HAWKS_NEST_SERVICE_FACADE_GET_LISTS_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetListsMetadataErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_lists_metadata(
    XAmzTargetGetListsMetadata.AWS_HAWKS_NEST_SERVICE_FACADE_GET_LISTS_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetListsMetadataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetListsMetadataOrStr](amazon_fraud_detector/models/enums/x_amz_target_get_lists_metadata.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [GetListsMetadataErrorBody](amazon_fraud_detector/errors/get_lists_metadata_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetListsMetadataErrorBody](amazon_fraud_detector/errors/get_lists_metadata_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_event_predictions(x_amz_target: XAmzTargetListEventPredictionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListEventPredictionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of past predictions. The list can be filtered by detector ID, detector version ID, event ID, event type, or by specifying a time period. If filter is not specified, the most recent prediction is returned. For example, the following filter lists all past predictions for xyz event type - { "eventType":{ "value": "xyz" }” } This is a paginated API. If you provide a null maxResults, this action will retrieve a maximum of 10 records per page. If you provide a maxResults, the value must be between 50 and 100. To get the next page results, provide the nextToken from the response as part of your request. A null nextToken fetches the records from the beginning.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_event_predictions(
    XAmzTargetListEventPredictions.AWS_HAWKS_NEST_SERVICE_FACADE_LIST_EVENT_PREDICTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventPredictionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_event_predictions(
    XAmzTargetListEventPredictions.AWS_HAWKS_NEST_SERVICE_FACADE_LIST_EVENT_PREDICTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventPredictionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListEventPredictionsOrStr](amazon_fraud_detector/models/enums/x_amz_target_list_event_predictions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [ListEventPredictionsErrorBody](amazon_fraud_detector/errors/list_event_predictions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListEventPredictionsErrorBody](amazon_fraud_detector/errors/list_event_predictions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_kms_encryption_key(x_amz_target: XAmzTargetPutKmsEncryptionKeyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutKmsEncryptionKeyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Specifies the KMS key to be used to encrypt content in Amazon Fraud Detector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_kms_encryption_key(
    XAmzTargetPutKmsEncryptionKey.AWS_HAWKS_NEST_SERVICE_FACADE_PUT_KMS_ENCRYPTION_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutKmsEncryptionKeyErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_kms_encryption_key(
    XAmzTargetPutKmsEncryptionKey.AWS_HAWKS_NEST_SERVICE_FACADE_PUT_KMS_ENCRYPTION_KEY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutKmsEncryptionKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutKmsEncryptionKeyOrStr](amazon_fraud_detector/models/enums/x_amz_target_put_kms_encryption_key.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [PutKmsEncryptionKeyErrorBody](amazon_fraud_detector/errors/put_kms_encryption_key_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutKmsEncryptionKeyErrorBody](amazon_fraud_detector/errors/put_kms_encryption_key_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Assigns tags to a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_resource(
    XAmzTargetTagResource.AWS_HAWKS_NEST_SERVICE_FACADE_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_resource(
    XAmzTargetTagResource.AWS_HAWKS_NEST_SERVICE_FACADE_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_fraud_detector/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [TagResourceErrorBody](amazon_fraud_detector/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_fraud_detector/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes tags from a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource(
    XAmzTargetUntagResource.AWS_HAWKS_NEST_SERVICE_FACADE_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource(
    XAmzTargetUntagResource.AWS_HAWKS_NEST_SERVICE_FACADE_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_fraud_detector/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_fraud_detector/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_fraud_detector/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_detector_version_metadata(x_amz_target: XAmzTargetUpdateDetectorVersionMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateDetectorVersionMetadataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the detector version's description. You can update the metadata for any detector version (DRAFT, ACTIVE, or INACTIVE).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_detector_version_metadata(
    XAmzTargetUpdateDetectorVersionMetadata.AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_DETECTOR_VERSION_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDetectorVersionMetadataErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_detector_version_metadata(
    XAmzTargetUpdateDetectorVersionMetadata.AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_DETECTOR_VERSION_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDetectorVersionMetadataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateDetectorVersionMetadataOrStr](amazon_fraud_detector/models/enums/x_amz_target_update_detector_version_metadata.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [UpdateDetectorVersionMetadataErrorBody](amazon_fraud_detector/errors/update_detector_version_metadata_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateDetectorVersionMetadataErrorBody](amazon_fraud_detector/errors/update_detector_version_metadata_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_detector_version_status(x_amz_target: XAmzTargetUpdateDetectorVersionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateDetectorVersionStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the detector version’s status. You can perform the following promotions or demotions using UpdateDetectorVersionStatus: DRAFT to ACTIVE, ACTIVE to INACTIVE, and INACTIVE to ACTIVE.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_detector_version_status(
    XAmzTargetUpdateDetectorVersionStatus.AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_DETECTOR_VERSION_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDetectorVersionStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_detector_version_status(
    XAmzTargetUpdateDetectorVersionStatus.AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_DETECTOR_VERSION_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDetectorVersionStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateDetectorVersionStatusOrStr](amazon_fraud_detector/models/enums/x_amz_target_update_detector_version_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [UpdateDetectorVersionStatusErrorBody](amazon_fraud_detector/errors/update_detector_version_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateDetectorVersionStatusErrorBody](amazon_fraud_detector/errors/update_detector_version_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_event_label(x_amz_target: XAmzTargetUpdateEventLabelOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateEventLabelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified event with a new label.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_event_label(
    XAmzTargetUpdateEventLabel.AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_EVENT_LABEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEventLabelErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_event_label(
    XAmzTargetUpdateEventLabel.AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_EVENT_LABEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEventLabelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateEventLabelOrStr](amazon_fraud_detector/models/enums/x_amz_target_update_event_label.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [UpdateEventLabelErrorBody](amazon_fraud_detector/errors/update_event_label_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateEventLabelErrorBody](amazon_fraud_detector/errors/update_event_label_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_model_version_status(x_amz_target: XAmzTargetUpdateModelVersionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateModelVersionStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the status of a model version. You can perform the following status updates: Change the TRAINING_IN_PROGRESS status to TRAINING_CANCELLED. Change the TRAINING_COMPLETE status to ACTIVE. Change ACTIVE to INACTIVE.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_model_version_status(
    XAmzTargetUpdateModelVersionStatus.AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_MODEL_VERSION_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateModelVersionStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_model_version_status(
    XAmzTargetUpdateModelVersionStatus.AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_MODEL_VERSION_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateModelVersionStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateModelVersionStatusOrStr](amazon_fraud_detector/models/enums/x_amz_target_update_model_version_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [UpdateModelVersionStatusErrorBody](amazon_fraud_detector/errors/update_model_version_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateModelVersionStatusErrorBody](amazon_fraud_detector/errors/update_model_version_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_rule_metadata(x_amz_target: XAmzTargetUpdateRuleMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateRuleMetadataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a rule's metadata. The description attribute can be updated.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_rule_metadata(
    XAmzTargetUpdateRuleMetadata.AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_RULE_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRuleMetadataErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_rule_metadata(
    XAmzTargetUpdateRuleMetadata.AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_RULE_METADATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRuleMetadataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateRuleMetadataOrStr](amazon_fraud_detector/models/enums/x_amz_target_update_rule_metadata.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [UpdateRuleMetadataErrorBody](amazon_fraud_detector/errors/update_rule_metadata_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateRuleMetadataErrorBody](amazon_fraud_detector/errors/update_rule_metadata_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_rule_version(x_amz_target: XAmzTargetUpdateRuleVersionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateRuleVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a rule version resulting in a new rule version. Updates a rule version resulting in a new rule version (version 1, 2, 3 ...).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_rule_version(
    XAmzTargetUpdateRuleVersion.AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_RULE_VERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRuleVersionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_rule_version(
    XAmzTargetUpdateRuleVersion.AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_RULE_VERSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRuleVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateRuleVersionOrStr](amazon_fraud_detector/models/enums/x_amz_target_update_rule_version.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [UpdateRuleVersionErrorBody](amazon_fraud_detector/errors/update_rule_version_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateRuleVersionErrorBody](amazon_fraud_detector/errors/update_rule_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## OutcomeApi

> Source: [OutcomeApi](amazon_fraud_detector/apis/outcome_api.py)

<details>
<summary><code>def delete_outcome(x_amz_target: XAmzTargetAmazonFraudDetectorOutcomeApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteOutcomeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an outcome. You cannot delete an outcome that is used in a rule version. When you delete an outcome, Amazon Fraud Detector permanently deletes that outcome and the data is no longer stored in Amazon Fraud Detector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.outcome_api.with_raw_response.delete_outcome(
    XAmzTargetAmazonFraudDetectorOutcomeApi.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_OUTCOME
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteOutcomeErrorBody
```

**Async**

```python
result = await async_client.outcome_api.with_raw_response.delete_outcome(
    XAmzTargetAmazonFraudDetectorOutcomeApi.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_OUTCOME
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteOutcomeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonFraudDetectorOutcomeApiOrStr](amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_outcome_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [DeleteOutcomeErrorBody](amazon_fraud_detector/errors/delete_outcome_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteOutcomeErrorBody](amazon_fraud_detector/errors/delete_outcome_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_outcomes(x_amz_target: XAmzTargetGetOutcomesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetOutcomesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets one or more outcomes. This is a paginated API. If you provide a null maxResults, this actions retrieves a maximum of 100 records per page. If you provide a maxResults, the value must be between 50 and 100. To get the next page results, provide the pagination token from the GetOutcomesResult as part of your request. A null pagination token fetches the records from the beginning.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.outcome_api.with_raw_response.get_outcomes(
    XAmzTargetGetOutcomes.AWS_HAWKS_NEST_SERVICE_FACADE_GET_OUTCOMES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOutcomesErrorBody
```

**Async**

```python
result = await async_client.outcome_api.with_raw_response.get_outcomes(
    XAmzTargetGetOutcomes.AWS_HAWKS_NEST_SERVICE_FACADE_GET_OUTCOMES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOutcomesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetOutcomesOrStr](amazon_fraud_detector/models/enums/x_amz_target_get_outcomes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [GetOutcomesErrorBody](amazon_fraud_detector/errors/get_outcomes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetOutcomesErrorBody](amazon_fraud_detector/errors/get_outcomes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_outcome(x_amz_target: XAmzTargetPutOutcomeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutOutcomeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates an outcome.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.outcome_api.with_raw_response.put_outcome(
    XAmzTargetPutOutcome.AWS_HAWKS_NEST_SERVICE_FACADE_PUT_OUTCOME
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutOutcomeErrorBody
```

**Async**

```python
result = await async_client.outcome_api.with_raw_response.put_outcome(
    XAmzTargetPutOutcome.AWS_HAWKS_NEST_SERVICE_FACADE_PUT_OUTCOME
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutOutcomeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutOutcomeOrStr](amazon_fraud_detector/models/enums/x_amz_target_put_outcome.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [PutOutcomeErrorBody](amazon_fraud_detector/errors/put_outcome_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutOutcomeErrorBody](amazon_fraud_detector/errors/put_outcome_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Predictions

> Source: [Predictions](amazon_fraud_detector/apis/predictions.py)

<details>
<summary><code>def get_event_prediction(x_amz_target: XAmzTargetAmazonFraudDetectorPredictionsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetEventPredictionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Evaluates an event against a detector version. If a version ID is not provided, the detector’s (ACTIVE) version is used.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.predictions.with_raw_response.get_event_prediction(
    XAmzTargetAmazonFraudDetectorPredictionsApi.AWS_HAWKS_NEST_SERVICE_FACADE_GET_EVENT_PREDICTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventPredictionErrorBody
```

**Async**

```python
result = await async_client.predictions.with_raw_response.get_event_prediction(
    XAmzTargetAmazonFraudDetectorPredictionsApi.AWS_HAWKS_NEST_SERVICE_FACADE_GET_EVENT_PREDICTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventPredictionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonFraudDetectorPredictionsApiOrStr](amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_predictions_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [GetEventPredictionErrorBody](amazon_fraud_detector/errors/get_event_prediction_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetEventPredictionErrorBody](amazon_fraud_detector/errors/get_event_prediction_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Rules

> Source: [Rules](amazon_fraud_detector/apis/rules.py)

<details>
<summary><code>def create_rule(x_amz_target: XAmzTargetAmazonFraudDetectorRulesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a rule for use with the specified detector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.create_rule(
    XAmzTargetAmazonFraudDetectorRulesApi.AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRuleErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.create_rule(
    XAmzTargetAmazonFraudDetectorRulesApi.AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonFraudDetectorRulesApiOrStr](amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_rules_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [CreateRuleErrorBody](amazon_fraud_detector/errors/create_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateRuleErrorBody](amazon_fraud_detector/errors/create_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_rule(x_amz_target: XAmzTargetDeleteRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the rule. You cannot delete a rule if it is used by an ACTIVE or INACTIVE detector version. When you delete a rule, Amazon Fraud Detector permanently deletes that rule and the data is no longer stored in Amazon Fraud Detector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.delete_rule(XAmzTargetDeleteRule.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_RULE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRuleErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.delete_rule(
    XAmzTargetDeleteRule.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteRuleOrStr](amazon_fraud_detector/models/enums/x_amz_target_delete_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [DeleteRuleErrorBody](amazon_fraud_detector/errors/delete_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRuleErrorBody](amazon_fraud_detector/errors/delete_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rules(x_amz_target: XAmzTargetGetRulesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get all rules for a detector (paginated) if ruleId and ruleVersion are not specified. Gets all rules for the detector and the ruleId if present (paginated). Gets a specific rule if both the ruleId and the ruleVersion are specified. This is a paginated API. Providing null maxResults results in retrieving maximum of 100 records per page. If you provide maxResults the value must be between 50 and 100. To get the next page result, a provide a pagination token from GetRulesResult as part of your request. Null pagination token fetches the records from the beginning.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.get_rules(XAmzTargetGetRules.AWS_HAWKS_NEST_SERVICE_FACADE_GET_RULES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRulesErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.get_rules(
    XAmzTargetGetRules.AWS_HAWKS_NEST_SERVICE_FACADE_GET_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRulesOrStr](amazon_fraud_detector/models/enums/x_amz_target_get_rules.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [GetRulesErrorBody](amazon_fraud_detector/errors/get_rules_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRulesErrorBody](amazon_fraud_detector/errors/get_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_fraud_detector/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetAmazonFraudDetectorTagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all tags associated with the resource. This is a paginated API. To get the next page results, provide the pagination token from the response as part of your request. A null pagination token fetches the records from the beginning.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource(
    XAmzTargetAmazonFraudDetectorTagsApi.AWS_HAWKS_NEST_SERVICE_FACADE_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource(
    XAmzTargetAmazonFraudDetectorTagsApi.AWS_HAWKS_NEST_SERVICE_FACADE_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonFraudDetectorTagsApiOrStr](amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_tags_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_fraud_detector/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_fraud_detector/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource2(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResource2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Assigns tags to a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource2(XAmzTargetTagResource.AWS_HAWKS_NEST_SERVICE_FACADE_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource2ErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource2(
    XAmzTargetTagResource.AWS_HAWKS_NEST_SERVICE_FACADE_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_fraud_detector/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [TagResource2ErrorBody](amazon_fraud_detector/errors/tag_resource2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResource2ErrorBody](amazon_fraud_detector/errors/tag_resource2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## VariableApi

> Source: [VariableApi](amazon_fraud_detector/apis/variable_api.py)

<details>
<summary><code>def batch_create_variable(x_amz_target: XAmzTargetAmazonFraudDetectorVariableApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchCreateVariableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a batch of variables.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.variable_api.with_raw_response.batch_create_variable(
    XAmzTargetAmazonFraudDetectorVariableApi.AWS_HAWKS_NEST_SERVICE_FACADE_BATCH_CREATE_VARIABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchCreateVariableErrorBody
```

**Async**

```python
result = await async_client.variable_api.with_raw_response.batch_create_variable(
    XAmzTargetAmazonFraudDetectorVariableApi.AWS_HAWKS_NEST_SERVICE_FACADE_BATCH_CREATE_VARIABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchCreateVariableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonFraudDetectorVariableApiOrStr](amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_variable_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [BatchCreateVariableErrorBody](amazon_fraud_detector/errors/batch_create_variable_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchCreateVariableErrorBody](amazon_fraud_detector/errors/batch_create_variable_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_variable(x_amz_target: XAmzTargetBatchGetVariableOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchGetVariableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a batch of variables.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.variable_api.with_raw_response.batch_get_variable(
    XAmzTargetBatchGetVariable.AWS_HAWKS_NEST_SERVICE_FACADE_BATCH_GET_VARIABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetVariableErrorBody
```

**Async**

```python
result = await async_client.variable_api.with_raw_response.batch_get_variable(
    XAmzTargetBatchGetVariable.AWS_HAWKS_NEST_SERVICE_FACADE_BATCH_GET_VARIABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetVariableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchGetVariableOrStr](amazon_fraud_detector/models/enums/x_amz_target_batch_get_variable.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [BatchGetVariableErrorBody](amazon_fraud_detector/errors/batch_get_variable_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchGetVariableErrorBody](amazon_fraud_detector/errors/batch_get_variable_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_variable(x_amz_target: XAmzTargetCreateVariableOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateVariableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a variable.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.variable_api.with_raw_response.create_variable(
    XAmzTargetCreateVariable.AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_VARIABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVariableErrorBody
```

**Async**

```python
result = await async_client.variable_api.with_raw_response.create_variable(
    XAmzTargetCreateVariable.AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_VARIABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateVariableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateVariableOrStr](amazon_fraud_detector/models/enums/x_amz_target_create_variable.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [CreateVariableErrorBody](amazon_fraud_detector/errors/create_variable_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateVariableErrorBody](amazon_fraud_detector/errors/create_variable_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_variable(x_amz_target: XAmzTargetDeleteVariableOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteVariableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a variable. You can't delete variables that are included in an event type in Amazon Fraud Detector. Amazon Fraud Detector automatically deletes model output variables and SageMaker model output variables when you delete the model. You can't delete these variables manually. When you delete a variable, Amazon Fraud Detector permanently deletes that variable and the data is no longer stored in Amazon Fraud Detector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.variable_api.with_raw_response.delete_variable(
    XAmzTargetDeleteVariable.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_VARIABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVariableErrorBody
```

**Async**

```python
result = await async_client.variable_api.with_raw_response.delete_variable(
    XAmzTargetDeleteVariable.AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_VARIABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteVariableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteVariableOrStr](amazon_fraud_detector/models/enums/x_amz_target_delete_variable.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [DeleteVariableErrorBody](amazon_fraud_detector/errors/delete_variable_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteVariableErrorBody](amazon_fraud_detector/errors/delete_variable_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_variables(x_amz_target: XAmzTargetGetVariablesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetVariablesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets all of the variables or the specific variable. This is a paginated API. Providing null maxSizePerPage results in retrieving maximum of 100 records per page. If you provide maxSizePerPage the value must be between 50 and 100. To get the next page result, a provide a pagination token from GetVariablesResult as part of your request. Null pagination token fetches the records from the beginning.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.variable_api.with_raw_response.get_variables(
    XAmzTargetGetVariables.AWS_HAWKS_NEST_SERVICE_FACADE_GET_VARIABLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVariablesErrorBody
```

**Async**

```python
result = await async_client.variable_api.with_raw_response.get_variables(
    XAmzTargetGetVariables.AWS_HAWKS_NEST_SERVICE_FACADE_GET_VARIABLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetVariablesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetVariablesOrStr](amazon_fraud_detector/models/enums/x_amz_target_get_variables.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [GetVariablesErrorBody](amazon_fraud_detector/errors/get_variables_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetVariablesErrorBody](amazon_fraud_detector/errors/get_variables_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_variable(x_amz_target: XAmzTargetUpdateVariableOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateVariableErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a variable.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.variable_api.with_raw_response.update_variable(
    XAmzTargetUpdateVariable.AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_VARIABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateVariableErrorBody
```

**Async**

```python
result = await async_client.variable_api.with_raw_response.update_variable(
    XAmzTargetUpdateVariable.AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_VARIABLE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateVariableErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateVariableOrStr](amazon_fraud_detector/models/enums/x_amz_target_update_variable.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_fraud_detector/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_fraud_detector/core/results.py)&#91;None, [UpdateVariableErrorBody](amazon_fraud_detector/errors/update_variable_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateVariableErrorBody](amazon_fraud_detector/errors/update_variable_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_fraud_detector/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

