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
from ..errors.create_model_error import CreateModelErrorBody, create_model_error_mapper
from ..errors.delete_model_error import DeleteModelErrorBody, delete_model_error_mapper
from ..errors.get_models_error import GetModelsErrorBody, get_models_error_mapper
from ..errors.update_model_error import UpdateModelErrorBody, update_model_error_mapper
from ..models.enums.x_amz_target_amazon_fraud_detector_models_api import XAmzTargetAmazonFraudDetectorModelsApiOrStr
from ..models.enums.x_amz_target_delete_model import XAmzTargetDeleteModelOrStr
from ..models.enums.x_amz_target_get_models import XAmzTargetGetModelsOrStr
from ..models.enums.x_amz_target_update_model import XAmzTargetUpdateModelOrStr
from ..server.server import Server


class ModelsApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ModelsApiWithRawResponse(client, server, auth)

    def create_model(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorModelsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a model using the specified model type.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_model(x_amz_target, request_options=request_options))

    def delete_model(
        self, x_amz_target: XAmzTargetDeleteModelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a model. You can delete models and model versions in Amazon Fraud Detector, provided that they are
        not associated with a detector version. When you delete a model, Amazon Fraud Detector permanently deletes that
        model and the data is no longer stored in Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_model(x_amz_target, request_options=request_options))

    def get_models(
        self, x_amz_target: XAmzTargetGetModelsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets one or more models. Gets all models for the Amazon Web Services account if no model type and no model id
        provided. Gets all models for the Amazon Web Services account and model type, if the model type is specified but
        model id is not provided. Gets a specific model if (model type, model id) tuple is specified. This is a
        paginated API. If you provide a null maxResults, this action retrieves a maximum of 10 records per page. If you
        provide a maxResults, the value must be between 1 and 10. To get the next page results, provide the pagination
        token from the response as part of your request. A null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_models(x_amz_target, request_options=request_options))

    def update_model(
        self, x_amz_target: XAmzTargetUpdateModelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates model description.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_model(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ModelsApiWithRawResponse:
        return self._with_raw_response


class AsyncModelsApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncModelsApiWithRawResponse(client, server, auth)

    async def create_model(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorModelsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a model using the specified model type.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_model(x_amz_target, request_options=request_options))

    async def delete_model(
        self, x_amz_target: XAmzTargetDeleteModelOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a model. You can delete models and model versions in Amazon Fraud Detector, provided that they are
        not associated with a detector version. When you delete a model, Amazon Fraud Detector permanently deletes that
        model and the data is no longer stored in Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_model(x_amz_target, request_options=request_options))

    async def get_models(
        self, x_amz_target: XAmzTargetGetModelsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets one or more models. Gets all models for the Amazon Web Services account if no model type and no model id
        provided. Gets all models for the Amazon Web Services account and model type, if the model type is specified but
        model id is not provided. Gets a specific model if (model type, model id) tuple is specified. This is a
        paginated API. If you provide a null maxResults, this action retrieves a maximum of 10 records per page. If you
        provide a maxResults, the value must be between 1 and 10. To get the next page results, provide the pagination
        token from the response as part of your request. A null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_models(x_amz_target, request_options=request_options))

    async def update_model(
        self, x_amz_target: XAmzTargetUpdateModelOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates model description.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_model(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncModelsApiWithRawResponse:
        return self._with_raw_response


class ModelsApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_model(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorModelsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateModelErrorBody]:
        """Creates a model using the specified model type.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateModel"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorModelsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_model_error_mapper,
            request_options=request_options,
        )

    def delete_model(
        self, x_amz_target: XAmzTargetDeleteModelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteModelErrorBody]:
        """Deletes a model. You can delete models and model versions in Amazon Fraud Detector, provided that they are
        not associated with a detector version. When you delete a model, Amazon Fraud Detector permanently deletes that
        model and the data is no longer stored in Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteModel"),
            headers=[
                param[XAmzTargetDeleteModelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_model_error_mapper,
            request_options=request_options,
        )

    def get_models(
        self, x_amz_target: XAmzTargetGetModelsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetModelsErrorBody]:
        """Gets one or more models. Gets all models for the Amazon Web Services account if no model type and no model id
        provided. Gets all models for the Amazon Web Services account and model type, if the model type is specified but
        model id is not provided. Gets a specific model if (model type, model id) tuple is specified. This is a
        paginated API. If you provide a null maxResults, this action retrieves a maximum of 10 records per page. If you
        provide a maxResults, the value must be between 1 and 10. To get the next page results, provide the pagination
        token from the response as part of your request. A null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetModels"),
            headers=[
                param[XAmzTargetGetModelsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_models_error_mapper,
            request_options=request_options,
        )

    def update_model(
        self, x_amz_target: XAmzTargetUpdateModelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateModelErrorBody]:
        """Updates model description.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateModel"),
            headers=[
                param[XAmzTargetUpdateModelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_model_error_mapper,
            request_options=request_options,
        )


class AsyncModelsApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_model(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorModelsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateModelErrorBody]:
        """Creates a model using the specified model type.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateModel"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorModelsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_model_error_mapper,
            request_options=request_options,
        )

    async def delete_model(
        self, x_amz_target: XAmzTargetDeleteModelOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteModelErrorBody]:
        """Deletes a model. You can delete models and model versions in Amazon Fraud Detector, provided that they are
        not associated with a detector version. When you delete a model, Amazon Fraud Detector permanently deletes that
        model and the data is no longer stored in Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteModel"),
            headers=[
                param[XAmzTargetDeleteModelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_model_error_mapper,
            request_options=request_options,
        )

    async def get_models(
        self, x_amz_target: XAmzTargetGetModelsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetModelsErrorBody]:
        """Gets one or more models. Gets all models for the Amazon Web Services account if no model type and no model id
        provided. Gets all models for the Amazon Web Services account and model type, if the model type is specified but
        model id is not provided. Gets a specific model if (model type, model id) tuple is specified. This is a
        paginated API. If you provide a null maxResults, this action retrieves a maximum of 10 records per page. If you
        provide a maxResults, the value must be between 1 and 10. To get the next page results, provide the pagination
        token from the response as part of your request. A null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetModels"),
            headers=[
                param[XAmzTargetGetModelsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_models_error_mapper,
            request_options=request_options,
        )

    async def update_model(
        self, x_amz_target: XAmzTargetUpdateModelOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateModelErrorBody]:
        """Updates model description.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateModel"),
            headers=[
                param[XAmzTargetUpdateModelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_model_error_mapper,
            request_options=request_options,
        )
