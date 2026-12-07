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
from ..errors.cancel_batch_import_job_error import CancelBatchImportJobErrorBody, cancel_batch_import_job_error_mapper
from ..errors.create_batch_import_job_error import CreateBatchImportJobErrorBody, create_batch_import_job_error_mapper
from ..errors.delete_batch_import_job_error import DeleteBatchImportJobErrorBody, delete_batch_import_job_error_mapper
from ..errors.get_batch_import_jobs_error import GetBatchImportJobsErrorBody, get_batch_import_jobs_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_create_batch_import_job import XAmzTargetCreateBatchImportJobOrStr
from ..models.enums.x_amz_target_delete_batch_import_job import XAmzTargetDeleteBatchImportJobOrStr
from ..models.enums.x_amz_target_get_batch_import_jobs import XAmzTargetGetBatchImportJobsOrStr
from ..server.server import Server


class BatchImportJob:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BatchImportJobWithRawResponse(client, server, auth)

    def cancel_batch_import_job(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Cancels an in-progress batch import job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.cancel_batch_import_job(x_amz_target, request_options=request_options))

    def create_batch_import_job(
        self, x_amz_target: XAmzTargetCreateBatchImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a batch import job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_batch_import_job(x_amz_target, request_options=request_options))

    def delete_batch_import_job(
        self, x_amz_target: XAmzTargetDeleteBatchImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified batch import job ID record. This action does not delete the data that was batch
        imported.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_batch_import_job(x_amz_target, request_options=request_options))

    def get_batch_import_jobs(
        self, x_amz_target: XAmzTargetGetBatchImportJobsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets all batch import jobs or a specific job of the specified ID. This is a paginated API. If you provide a
        null maxResults, this action retrieves a maximum of 50 records per page. If you provide a maxResults, the value
        must be between 1 and 50. To get the next page results, provide the pagination token from the
        GetBatchImportJobsResponse as part of your request. A null pagination token fetches the records from the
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
        return unwrap(self._with_raw_response.get_batch_import_jobs(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> BatchImportJobWithRawResponse:
        return self._with_raw_response


class AsyncBatchImportJob:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBatchImportJobWithRawResponse(client, server, auth)

    async def cancel_batch_import_job(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Cancels an in-progress batch import job.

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
            await self._with_raw_response.cancel_batch_import_job(x_amz_target, request_options=request_options)
        )

    async def create_batch_import_job(
        self,
        x_amz_target: XAmzTargetCreateBatchImportJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a batch import job.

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
            await self._with_raw_response.create_batch_import_job(x_amz_target, request_options=request_options)
        )

    async def delete_batch_import_job(
        self,
        x_amz_target: XAmzTargetDeleteBatchImportJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified batch import job ID record. This action does not delete the data that was batch
        imported.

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
            await self._with_raw_response.delete_batch_import_job(x_amz_target, request_options=request_options)
        )

    async def get_batch_import_jobs(
        self,
        x_amz_target: XAmzTargetGetBatchImportJobsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets all batch import jobs or a specific job of the specified ID. This is a paginated API. If you provide a
        null maxResults, this action retrieves a maximum of 50 records per page. If you provide a maxResults, the value
        must be between 1 and 50. To get the next page results, provide the pagination token from the
        GetBatchImportJobsResponse as part of your request. A null pagination token fetches the records from the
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
            await self._with_raw_response.get_batch_import_jobs(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncBatchImportJobWithRawResponse:
        return self._with_raw_response


class BatchImportJobWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_batch_import_job(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CancelBatchImportJobErrorBody]:
        """Cancels an in-progress batch import job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelBatchImportJob"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=cancel_batch_import_job_error_mapper,
            request_options=request_options,
        )

    def create_batch_import_job(
        self, x_amz_target: XAmzTargetCreateBatchImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateBatchImportJobErrorBody]:
        """Creates a batch import job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateBatchImportJob"),
            headers=[
                param[XAmzTargetCreateBatchImportJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_batch_import_job_error_mapper,
            request_options=request_options,
        )

    def delete_batch_import_job(
        self, x_amz_target: XAmzTargetDeleteBatchImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteBatchImportJobErrorBody]:
        """Deletes the specified batch import job ID record. This action does not delete the data that was batch
        imported.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteBatchImportJob"),
            headers=[
                param[XAmzTargetDeleteBatchImportJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_batch_import_job_error_mapper,
            request_options=request_options,
        )

    def get_batch_import_jobs(
        self, x_amz_target: XAmzTargetGetBatchImportJobsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetBatchImportJobsErrorBody]:
        """Gets all batch import jobs or a specific job of the specified ID. This is a paginated API. If you provide a
        null maxResults, this action retrieves a maximum of 50 records per page. If you provide a maxResults, the value
        must be between 1 and 50. To get the next page results, provide the pagination token from the
        GetBatchImportJobsResponse as part of your request. A null pagination token fetches the records from the
        beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetBatchImportJobs"),
            headers=[
                param[XAmzTargetGetBatchImportJobsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_batch_import_jobs_error_mapper,
            request_options=request_options,
        )


class AsyncBatchImportJobWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_batch_import_job(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CancelBatchImportJobErrorBody]:
        """Cancels an in-progress batch import job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CancelBatchImportJob"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=cancel_batch_import_job_error_mapper,
            request_options=request_options,
        )

    async def create_batch_import_job(
        self,
        x_amz_target: XAmzTargetCreateBatchImportJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateBatchImportJobErrorBody]:
        """Creates a batch import job.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateBatchImportJob"),
            headers=[
                param[XAmzTargetCreateBatchImportJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_batch_import_job_error_mapper,
            request_options=request_options,
        )

    async def delete_batch_import_job(
        self,
        x_amz_target: XAmzTargetDeleteBatchImportJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteBatchImportJobErrorBody]:
        """Deletes the specified batch import job ID record. This action does not delete the data that was batch
        imported.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteBatchImportJob"),
            headers=[
                param[XAmzTargetDeleteBatchImportJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_batch_import_job_error_mapper,
            request_options=request_options,
        )

    async def get_batch_import_jobs(
        self,
        x_amz_target: XAmzTargetGetBatchImportJobsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetBatchImportJobsErrorBody]:
        """Gets all batch import jobs or a specific job of the specified ID. This is a paginated API. If you provide a
        null maxResults, this action retrieves a maximum of 50 records per page. If you provide a maxResults, the value
        must be between 1 and 50. To get the next page results, provide the pagination token from the
        GetBatchImportJobsResponse as part of your request. A null pagination token fetches the records from the
        beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetBatchImportJobs"),
            headers=[
                param[XAmzTargetGetBatchImportJobsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_batch_import_jobs_error_mapper,
            request_options=request_options,
        )
