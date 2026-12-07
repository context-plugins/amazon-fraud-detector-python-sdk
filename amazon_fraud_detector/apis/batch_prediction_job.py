from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.cancel_batch_prediction_job_error import (
    CancelBatchPredictionJobErrorBody,
    cancel_batch_prediction_job_error_mapper,
)
from ..errors.create_batch_prediction_job_error import (
    CreateBatchPredictionJobErrorBody,
    create_batch_prediction_job_error_mapper,
)
from ..errors.delete_batch_prediction_job_error import (
    DeleteBatchPredictionJobErrorBody,
    delete_batch_prediction_job_error_mapper,
)
from ..errors.get_batch_prediction_jobs_error import (
    GetBatchPredictionJobsErrorBody,
    get_batch_prediction_jobs_error_mapper,
)
from ..models.enums.x_amz_target_amazon_fraud_detector_batch_prediction_job_api import (
    XAmzTargetAmazonFraudDetectorBatchPredictionJobApiOrStr,
)
from ..models.enums.x_amz_target_create_batch_prediction_job import XAmzTargetCreateBatchPredictionJobOrStr
from ..models.enums.x_amz_target_delete_batch_prediction_job import XAmzTargetDeleteBatchPredictionJobOrStr
from ..models.enums.x_amz_target_get_batch_prediction_jobs import XAmzTargetGetBatchPredictionJobsOrStr
from ..server.server import Server


class BatchPredictionJob:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BatchPredictionJobWithRawResponse(client, server, auth)

    def cancel_batch_prediction_job(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorBatchPredictionJobApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels the specified batch prediction job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.cancel_batch_prediction_job(x_amz_target, request_options=request_options)
        )

    def create_batch_prediction_job(
        self,
        x_amz_target: XAmzTargetCreateBatchPredictionJobOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a batch prediction job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_batch_prediction_job(x_amz_target, request_options=request_options)
        )

    def delete_batch_prediction_job(
        self,
        x_amz_target: XAmzTargetDeleteBatchPredictionJobOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a batch prediction job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_batch_prediction_job(x_amz_target, request_options=request_options)
        )

    def get_batch_prediction_jobs(
        self,
        x_amz_target: XAmzTargetGetBatchPredictionJobsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets all batch prediction jobs or a specific job if you specify a job ID. This is a paginated API. If you
        provide a null maxResults, this action retrieves a maximum of 50 records per page. If you provide a maxResults,
        the value must be between 1 and 50. To get the next page results, provide the pagination token from the
        GetBatchPredictionJobsResponse as part of your request. A null pagination token fetches the records from the
        beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_batch_prediction_jobs(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> BatchPredictionJobWithRawResponse:
        return self._with_raw_response


class AsyncBatchPredictionJob:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBatchPredictionJobWithRawResponse(client, server, auth)

    async def cancel_batch_prediction_job(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorBatchPredictionJobApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels the specified batch prediction job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_batch_prediction_job(x_amz_target, request_options=request_options)
        )

    async def create_batch_prediction_job(
        self,
        x_amz_target: XAmzTargetCreateBatchPredictionJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a batch prediction job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_batch_prediction_job(x_amz_target, request_options=request_options)
        )

    async def delete_batch_prediction_job(
        self,
        x_amz_target: XAmzTargetDeleteBatchPredictionJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a batch prediction job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_batch_prediction_job(x_amz_target, request_options=request_options)
        )

    async def get_batch_prediction_jobs(
        self,
        x_amz_target: XAmzTargetGetBatchPredictionJobsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets all batch prediction jobs or a specific job if you specify a job ID. This is a paginated API. If you
        provide a null maxResults, this action retrieves a maximum of 50 records per page. If you provide a maxResults,
        the value must be between 1 and 50. To get the next page results, provide the pagination token from the
        GetBatchPredictionJobsResponse as part of your request. A null pagination token fetches the records from the
        beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_batch_prediction_jobs(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncBatchPredictionJobWithRawResponse:
        return self._with_raw_response


class BatchPredictionJobWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_batch_prediction_job(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorBatchPredictionJobApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelBatchPredictionJobErrorBody]:
        """Cancels the specified batch prediction job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelBatchPredictionJob"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorBatchPredictionJobApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=cancel_batch_prediction_job_error_mapper,
            request_options=request_options,
        )

    def create_batch_prediction_job(
        self,
        x_amz_target: XAmzTargetCreateBatchPredictionJobOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateBatchPredictionJobErrorBody]:
        """Creates a batch prediction job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateBatchPredictionJob"),
            headers=[
                param[XAmzTargetCreateBatchPredictionJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_batch_prediction_job_error_mapper,
            request_options=request_options,
        )

    def delete_batch_prediction_job(
        self,
        x_amz_target: XAmzTargetDeleteBatchPredictionJobOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteBatchPredictionJobErrorBody]:
        """Deletes a batch prediction job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteBatchPredictionJob"),
            headers=[
                param[XAmzTargetDeleteBatchPredictionJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_batch_prediction_job_error_mapper,
            request_options=request_options,
        )

    def get_batch_prediction_jobs(
        self,
        x_amz_target: XAmzTargetGetBatchPredictionJobsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetBatchPredictionJobsErrorBody]:
        """Gets all batch prediction jobs or a specific job if you specify a job ID. This is a paginated API. If you
        provide a null maxResults, this action retrieves a maximum of 50 records per page. If you provide a maxResults,
        the value must be between 1 and 50. To get the next page results, provide the pagination token from the
        GetBatchPredictionJobsResponse as part of your request. A null pagination token fetches the records from the
        beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetBatchPredictionJobs"),
            headers=[
                param[XAmzTargetGetBatchPredictionJobsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_batch_prediction_jobs_error_mapper,
            request_options=request_options,
        )


class AsyncBatchPredictionJobWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_batch_prediction_job(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorBatchPredictionJobApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelBatchPredictionJobErrorBody]:
        """Cancels the specified batch prediction job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelBatchPredictionJob"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorBatchPredictionJobApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=cancel_batch_prediction_job_error_mapper,
            request_options=request_options,
        )

    async def create_batch_prediction_job(
        self,
        x_amz_target: XAmzTargetCreateBatchPredictionJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateBatchPredictionJobErrorBody]:
        """Creates a batch prediction job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateBatchPredictionJob"),
            headers=[
                param[XAmzTargetCreateBatchPredictionJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_batch_prediction_job_error_mapper,
            request_options=request_options,
        )

    async def delete_batch_prediction_job(
        self,
        x_amz_target: XAmzTargetDeleteBatchPredictionJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteBatchPredictionJobErrorBody]:
        """Deletes a batch prediction job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteBatchPredictionJob"),
            headers=[
                param[XAmzTargetDeleteBatchPredictionJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_batch_prediction_job_error_mapper,
            request_options=request_options,
        )

    async def get_batch_prediction_jobs(
        self,
        x_amz_target: XAmzTargetGetBatchPredictionJobsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetBatchPredictionJobsErrorBody]:
        """Gets all batch prediction jobs or a specific job if you specify a job ID. This is a paginated API. If you
        provide a null maxResults, this action retrieves a maximum of 50 records per page. If you provide a maxResults,
        the value must be between 1 and 50. To get the next page results, provide the pagination token from the
        GetBatchPredictionJobsResponse as part of your request. A null pagination token fetches the records from the
        beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetBatchPredictionJobs"),
            headers=[
                param[XAmzTargetGetBatchPredictionJobsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_batch_prediction_jobs_error_mapper,
            request_options=request_options,
        )
