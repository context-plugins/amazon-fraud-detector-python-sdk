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
from ..errors.delete_external_model_error import DeleteExternalModelErrorBody, delete_external_model_error_mapper
from ..errors.get_external_models_error import GetExternalModelsErrorBody, get_external_models_error_mapper
from ..errors.put_external_model_error import PutExternalModelErrorBody, put_external_model_error_mapper
from ..models.enums.x_amz_target_amazon_fraud_detector_external_model_api import (
    XAmzTargetAmazonFraudDetectorExternalModelApiOrStr,
)
from ..models.enums.x_amz_target_get_external_models import XAmzTargetGetExternalModelsOrStr
from ..models.enums.x_amz_target_put_external_model import XAmzTargetPutExternalModelOrStr
from ..server.server import Server


class ExternalModelApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ExternalModelApiWithRawResponse(client, server, auth)

    def delete_external_model(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorExternalModelApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes a SageMaker model from Amazon Fraud Detector. You can remove an Amazon SageMaker model if it is not
        associated with a detector version. Removing a SageMaker model disconnects it from Amazon Fraud Detector, but
        the model remains available in SageMaker.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_external_model(x_amz_target, request_options=request_options))

    def get_external_models(
        self, x_amz_target: XAmzTargetGetExternalModelsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets the details for one or more Amazon SageMaker models that have been imported into the service. This is a
        paginated API. If you provide a null maxResults, this actions retrieves a maximum of 10 records per page. If you
        provide a maxResults, the value must be between 5 and 10. To get the next page results, provide the pagination
        token from the GetExternalModelsResult as part of your request. A null pagination token fetches the records from
        the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_external_models(x_amz_target, request_options=request_options))

    def put_external_model(
        self, x_amz_target: XAmzTargetPutExternalModelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates an Amazon SageMaker model endpoint. You can also use this action to update the
        configuration of the model endpoint, including the IAM role and/or the mapped variables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_external_model(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ExternalModelApiWithRawResponse:
        return self._with_raw_response


class AsyncExternalModelApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncExternalModelApiWithRawResponse(client, server, auth)

    async def delete_external_model(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorExternalModelApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes a SageMaker model from Amazon Fraud Detector. You can remove an Amazon SageMaker model if it is not
        associated with a detector version. Removing a SageMaker model disconnects it from Amazon Fraud Detector, but
        the model remains available in SageMaker.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_external_model(x_amz_target, request_options=request_options)
        )

    async def get_external_models(
        self,
        x_amz_target: XAmzTargetGetExternalModelsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the details for one or more Amazon SageMaker models that have been imported into the service. This is a
        paginated API. If you provide a null maxResults, this actions retrieves a maximum of 10 records per page. If you
        provide a maxResults, the value must be between 5 and 10. To get the next page results, provide the pagination
        token from the GetExternalModelsResult as part of your request. A null pagination token fetches the records from
        the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_external_models(x_amz_target, request_options=request_options))

    async def put_external_model(
        self, x_amz_target: XAmzTargetPutExternalModelOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates an Amazon SageMaker model endpoint. You can also use this action to update the
        configuration of the model endpoint, including the IAM role and/or the mapped variables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_external_model(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncExternalModelApiWithRawResponse:
        return self._with_raw_response


class ExternalModelApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_external_model(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorExternalModelApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteExternalModelErrorBody]:
        """Removes a SageMaker model from Amazon Fraud Detector. You can remove an Amazon SageMaker model if it is not
        associated with a detector version. Removing a SageMaker model disconnects it from Amazon Fraud Detector, but
        the model remains available in SageMaker.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteExternalModel"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorExternalModelApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_external_model_error_mapper,
            request_options=request_options,
        )

    def get_external_models(
        self, x_amz_target: XAmzTargetGetExternalModelsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetExternalModelsErrorBody]:
        """Gets the details for one or more Amazon SageMaker models that have been imported into the service. This is a
        paginated API. If you provide a null maxResults, this actions retrieves a maximum of 10 records per page. If you
        provide a maxResults, the value must be between 5 and 10. To get the next page results, provide the pagination
        token from the GetExternalModelsResult as part of your request. A null pagination token fetches the records from
        the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetExternalModels"),
            headers=[
                param[XAmzTargetGetExternalModelsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_external_models_error_mapper,
            request_options=request_options,
        )

    def put_external_model(
        self, x_amz_target: XAmzTargetPutExternalModelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutExternalModelErrorBody]:
        """Creates or updates an Amazon SageMaker model endpoint. You can also use this action to update the
        configuration of the model endpoint, including the IAM role and/or the mapped variables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutExternalModel"),
            headers=[
                param[XAmzTargetPutExternalModelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_external_model_error_mapper,
            request_options=request_options,
        )


class AsyncExternalModelApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_external_model(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorExternalModelApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteExternalModelErrorBody]:
        """Removes a SageMaker model from Amazon Fraud Detector. You can remove an Amazon SageMaker model if it is not
        associated with a detector version. Removing a SageMaker model disconnects it from Amazon Fraud Detector, but
        the model remains available in SageMaker.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteExternalModel"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorExternalModelApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_external_model_error_mapper,
            request_options=request_options,
        )

    async def get_external_models(
        self,
        x_amz_target: XAmzTargetGetExternalModelsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetExternalModelsErrorBody]:
        """Gets the details for one or more Amazon SageMaker models that have been imported into the service. This is a
        paginated API. If you provide a null maxResults, this actions retrieves a maximum of 10 records per page. If you
        provide a maxResults, the value must be between 5 and 10. To get the next page results, provide the pagination
        token from the GetExternalModelsResult as part of your request. A null pagination token fetches the records from
        the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetExternalModels"),
            headers=[
                param[XAmzTargetGetExternalModelsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_external_models_error_mapper,
            request_options=request_options,
        )

    async def put_external_model(
        self, x_amz_target: XAmzTargetPutExternalModelOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutExternalModelErrorBody]:
        """Creates or updates an Amazon SageMaker model endpoint. You can also use this action to update the
        configuration of the model endpoint, including the IAM role and/or the mapped variables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutExternalModel"),
            headers=[
                param[XAmzTargetPutExternalModelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_external_model_error_mapper,
            request_options=request_options,
        )
