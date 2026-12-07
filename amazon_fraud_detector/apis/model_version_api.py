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
from ..errors.create_model_version_error import CreateModelVersionErrorBody, create_model_version_error_mapper
from ..errors.delete_model_version_error import DeleteModelVersionErrorBody, delete_model_version_error_mapper
from ..errors.describe_model_versions_error import DescribeModelVersionsErrorBody, describe_model_versions_error_mapper
from ..errors.get_model_version_error import GetModelVersionErrorBody, get_model_version_error_mapper
from ..errors.update_model_version_error import UpdateModelVersionErrorBody, update_model_version_error_mapper
from ..models.enums.x_amz_target_amazon_fraud_detector_model_version_api import (
    XAmzTargetAmazonFraudDetectorModelVersionApiOrStr,
)
from ..models.enums.x_amz_target_delete_model_version import XAmzTargetDeleteModelVersionOrStr
from ..models.enums.x_amz_target_describe_model_versions import XAmzTargetDescribeModelVersionsOrStr
from ..models.enums.x_amz_target_get_model_version import XAmzTargetGetModelVersionOrStr
from ..models.enums.x_amz_target_update_model_version import XAmzTargetUpdateModelVersionOrStr
from ..server.server import Server


class ModelVersionApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ModelVersionApiWithRawResponse(client, server, auth)

    def create_model_version(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorModelVersionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a version of the model using the specified model type and model id.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_model_version(x_amz_target, request_options=request_options))

    def delete_model_version(
        self, x_amz_target: XAmzTargetDeleteModelVersionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a model version. You can delete models and model versions in Amazon Fraud Detector, provided that
        they are not associated with a detector version. When you delete a model version, Amazon Fraud Detector
        permanently deletes that model version and the data is no longer stored in Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_model_version(x_amz_target, request_options=request_options))

    def describe_model_versions(
        self, x_amz_target: XAmzTargetDescribeModelVersionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets all of the model versions for the specified model type or for the specified model type and model ID. You
        can also get details for a single, specified model version.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_model_versions(x_amz_target, request_options=request_options))

    def get_model_version(
        self, x_amz_target: XAmzTargetGetModelVersionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets the details of the specified model version.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_model_version(x_amz_target, request_options=request_options))

    def update_model_version(
        self, x_amz_target: XAmzTargetUpdateModelVersionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a model version. Updating a model version retrains an existing model version using updated training
        data and produces a new minor version of the model. You can update the training data set location and data
        access role attributes using this action. This action creates and trains a new minor version of the model, for
        example version 1.01, 1.02, 1.03.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_model_version(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ModelVersionApiWithRawResponse:
        return self._with_raw_response


class AsyncModelVersionApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncModelVersionApiWithRawResponse(client, server, auth)

    async def create_model_version(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorModelVersionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a version of the model using the specified model type and model id.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_model_version(x_amz_target, request_options=request_options))

    async def delete_model_version(
        self,
        x_amz_target: XAmzTargetDeleteModelVersionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a model version. You can delete models and model versions in Amazon Fraud Detector, provided that
        they are not associated with a detector version. When you delete a model version, Amazon Fraud Detector
        permanently deletes that model version and the data is no longer stored in Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_model_version(x_amz_target, request_options=request_options))

    async def describe_model_versions(
        self,
        x_amz_target: XAmzTargetDescribeModelVersionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets all of the model versions for the specified model type or for the specified model type and model ID. You
        can also get details for a single, specified model version.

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
            await self._with_raw_response.describe_model_versions(x_amz_target, request_options=request_options)
        )

    async def get_model_version(
        self, x_amz_target: XAmzTargetGetModelVersionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets the details of the specified model version.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_model_version(x_amz_target, request_options=request_options))

    async def update_model_version(
        self,
        x_amz_target: XAmzTargetUpdateModelVersionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a model version. Updating a model version retrains an existing model version using updated training
        data and produces a new minor version of the model. You can update the training data set location and data
        access role attributes using this action. This action creates and trains a new minor version of the model, for
        example version 1.01, 1.02, 1.03.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_model_version(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncModelVersionApiWithRawResponse:
        return self._with_raw_response


class ModelVersionApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_model_version(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorModelVersionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateModelVersionErrorBody]:
        """Creates a version of the model using the specified model type and model id.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateModelVersion"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorModelVersionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_model_version_error_mapper,
            request_options=request_options,
        )

    def delete_model_version(
        self, x_amz_target: XAmzTargetDeleteModelVersionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteModelVersionErrorBody]:
        """Deletes a model version. You can delete models and model versions in Amazon Fraud Detector, provided that
        they are not associated with a detector version. When you delete a model version, Amazon Fraud Detector
        permanently deletes that model version and the data is no longer stored in Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteModelVersion"),
            headers=[
                param[XAmzTargetDeleteModelVersionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_model_version_error_mapper,
            request_options=request_options,
        )

    def describe_model_versions(
        self, x_amz_target: XAmzTargetDescribeModelVersionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeModelVersionsErrorBody]:
        """Gets all of the model versions for the specified model type or for the specified model type and model ID. You
        can also get details for a single, specified model version.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeModelVersions"),
            headers=[
                param[XAmzTargetDescribeModelVersionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_model_versions_error_mapper,
            request_options=request_options,
        )

    def get_model_version(
        self, x_amz_target: XAmzTargetGetModelVersionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetModelVersionErrorBody]:
        """Gets the details of the specified model version.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetModelVersion"),
            headers=[
                param[XAmzTargetGetModelVersionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_model_version_error_mapper,
            request_options=request_options,
        )

    def update_model_version(
        self, x_amz_target: XAmzTargetUpdateModelVersionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateModelVersionErrorBody]:
        """Updates a model version. Updating a model version retrains an existing model version using updated training
        data and produces a new minor version of the model. You can update the training data set location and data
        access role attributes using this action. This action creates and trains a new minor version of the model, for
        example version 1.01, 1.02, 1.03.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateModelVersion"),
            headers=[
                param[XAmzTargetUpdateModelVersionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_model_version_error_mapper,
            request_options=request_options,
        )


class AsyncModelVersionApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_model_version(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorModelVersionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateModelVersionErrorBody]:
        """Creates a version of the model using the specified model type and model id.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateModelVersion"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorModelVersionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_model_version_error_mapper,
            request_options=request_options,
        )

    async def delete_model_version(
        self,
        x_amz_target: XAmzTargetDeleteModelVersionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteModelVersionErrorBody]:
        """Deletes a model version. You can delete models and model versions in Amazon Fraud Detector, provided that
        they are not associated with a detector version. When you delete a model version, Amazon Fraud Detector
        permanently deletes that model version and the data is no longer stored in Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteModelVersion"),
            headers=[
                param[XAmzTargetDeleteModelVersionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_model_version_error_mapper,
            request_options=request_options,
        )

    async def describe_model_versions(
        self,
        x_amz_target: XAmzTargetDescribeModelVersionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeModelVersionsErrorBody]:
        """Gets all of the model versions for the specified model type or for the specified model type and model ID. You
        can also get details for a single, specified model version.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeModelVersions"),
            headers=[
                param[XAmzTargetDescribeModelVersionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_model_versions_error_mapper,
            request_options=request_options,
        )

    async def get_model_version(
        self, x_amz_target: XAmzTargetGetModelVersionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetModelVersionErrorBody]:
        """Gets the details of the specified model version.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetModelVersion"),
            headers=[
                param[XAmzTargetGetModelVersionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_model_version_error_mapper,
            request_options=request_options,
        )

    async def update_model_version(
        self,
        x_amz_target: XAmzTargetUpdateModelVersionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateModelVersionErrorBody]:
        """Updates a model version. Updating a model version retrains an existing model version using updated training
        data and produces a new minor version of the model. You can update the training data set location and data
        access role attributes using this action. This action creates and trains a new minor version of the model, for
        example version 1.01, 1.02, 1.03.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateModelVersion"),
            headers=[
                param[XAmzTargetUpdateModelVersionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_model_version_error_mapper,
            request_options=request_options,
        )
