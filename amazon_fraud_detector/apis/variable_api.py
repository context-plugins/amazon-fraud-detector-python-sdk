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
from ..errors.batch_create_variable_error import BatchCreateVariableErrorBody, batch_create_variable_error_mapper
from ..errors.batch_get_variable_error import BatchGetVariableErrorBody, batch_get_variable_error_mapper
from ..errors.create_variable_error import CreateVariableErrorBody, create_variable_error_mapper
from ..errors.delete_variable_error import DeleteVariableErrorBody, delete_variable_error_mapper
from ..errors.get_variables_error import GetVariablesErrorBody, get_variables_error_mapper
from ..errors.update_variable_error import UpdateVariableErrorBody, update_variable_error_mapper
from ..models.enums.x_amz_target_amazon_fraud_detector_variable_api import XAmzTargetAmazonFraudDetectorVariableApiOrStr
from ..models.enums.x_amz_target_batch_get_variable import XAmzTargetBatchGetVariableOrStr
from ..models.enums.x_amz_target_create_variable import XAmzTargetCreateVariableOrStr
from ..models.enums.x_amz_target_delete_variable import XAmzTargetDeleteVariableOrStr
from ..models.enums.x_amz_target_get_variables import XAmzTargetGetVariablesOrStr
from ..models.enums.x_amz_target_update_variable import XAmzTargetUpdateVariableOrStr
from ..server.server import Server


class VariableApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VariableApiWithRawResponse(client, server, auth)

    def batch_create_variable(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorVariableApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a batch of variables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.batch_create_variable(x_amz_target, request_options=request_options))

    def batch_get_variable(
        self, x_amz_target: XAmzTargetBatchGetVariableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets a batch of variables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.batch_get_variable(x_amz_target, request_options=request_options))

    def create_variable(
        self, x_amz_target: XAmzTargetCreateVariableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a variable.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_variable(x_amz_target, request_options=request_options))

    def delete_variable(
        self, x_amz_target: XAmzTargetDeleteVariableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a variable. You can't delete variables that are included in an event type in Amazon Fraud Detector.
        Amazon Fraud Detector automatically deletes model output variables and SageMaker model output variables when you
        delete the model. You can't delete these variables manually. When you delete a variable, Amazon Fraud Detector
        permanently deletes that variable and the data is no longer stored in Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_variable(x_amz_target, request_options=request_options))

    def get_variables(
        self, x_amz_target: XAmzTargetGetVariablesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets all of the variables or the specific variable. This is a paginated API. Providing null maxSizePerPage
        results in retrieving maximum of 100 records per page. If you provide maxSizePerPage the value must be between
        50 and 100. To get the next page result, a provide a pagination token from GetVariablesResult as part of your
        request. Null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_variables(x_amz_target, request_options=request_options))

    def update_variable(
        self, x_amz_target: XAmzTargetUpdateVariableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a variable.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_variable(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> VariableApiWithRawResponse:
        return self._with_raw_response


class AsyncVariableApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVariableApiWithRawResponse(client, server, auth)

    async def batch_create_variable(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorVariableApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a batch of variables.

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
            await self._with_raw_response.batch_create_variable(x_amz_target, request_options=request_options)
        )

    async def batch_get_variable(
        self, x_amz_target: XAmzTargetBatchGetVariableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets a batch of variables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.batch_get_variable(x_amz_target, request_options=request_options))

    async def create_variable(
        self, x_amz_target: XAmzTargetCreateVariableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a variable.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_variable(x_amz_target, request_options=request_options))

    async def delete_variable(
        self, x_amz_target: XAmzTargetDeleteVariableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a variable. You can't delete variables that are included in an event type in Amazon Fraud Detector.
        Amazon Fraud Detector automatically deletes model output variables and SageMaker model output variables when you
        delete the model. You can't delete these variables manually. When you delete a variable, Amazon Fraud Detector
        permanently deletes that variable and the data is no longer stored in Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_variable(x_amz_target, request_options=request_options))

    async def get_variables(
        self, x_amz_target: XAmzTargetGetVariablesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets all of the variables or the specific variable. This is a paginated API. Providing null maxSizePerPage
        results in retrieving maximum of 100 records per page. If you provide maxSizePerPage the value must be between
        50 and 100. To get the next page result, a provide a pagination token from GetVariablesResult as part of your
        request. Null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_variables(x_amz_target, request_options=request_options))

    async def update_variable(
        self, x_amz_target: XAmzTargetUpdateVariableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates a variable.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_variable(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncVariableApiWithRawResponse:
        return self._with_raw_response


class VariableApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_create_variable(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorVariableApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchCreateVariableErrorBody]:
        """Creates a batch of variables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchCreateVariable"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorVariableApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_create_variable_error_mapper,
            request_options=request_options,
        )

    def batch_get_variable(
        self, x_amz_target: XAmzTargetBatchGetVariableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchGetVariableErrorBody]:
        """Gets a batch of variables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetVariable"),
            headers=[
                param[XAmzTargetBatchGetVariableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_variable_error_mapper,
            request_options=request_options,
        )

    def create_variable(
        self, x_amz_target: XAmzTargetCreateVariableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateVariableErrorBody]:
        """Creates a variable.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateVariable"),
            headers=[
                param[XAmzTargetCreateVariableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_variable_error_mapper,
            request_options=request_options,
        )

    def delete_variable(
        self, x_amz_target: XAmzTargetDeleteVariableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteVariableErrorBody]:
        """Deletes a variable. You can't delete variables that are included in an event type in Amazon Fraud Detector.
        Amazon Fraud Detector automatically deletes model output variables and SageMaker model output variables when you
        delete the model. You can't delete these variables manually. When you delete a variable, Amazon Fraud Detector
        permanently deletes that variable and the data is no longer stored in Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteVariable"),
            headers=[
                param[XAmzTargetDeleteVariableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_variable_error_mapper,
            request_options=request_options,
        )

    def get_variables(
        self, x_amz_target: XAmzTargetGetVariablesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetVariablesErrorBody]:
        """Gets all of the variables or the specific variable. This is a paginated API. Providing null maxSizePerPage
        results in retrieving maximum of 100 records per page. If you provide maxSizePerPage the value must be between
        50 and 100. To get the next page result, a provide a pagination token from GetVariablesResult as part of your
        request. Null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetVariables"),
            headers=[
                param[XAmzTargetGetVariablesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_variables_error_mapper,
            request_options=request_options,
        )

    def update_variable(
        self, x_amz_target: XAmzTargetUpdateVariableOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateVariableErrorBody]:
        """Updates a variable.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateVariable"),
            headers=[
                param[XAmzTargetUpdateVariableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_variable_error_mapper,
            request_options=request_options,
        )


class AsyncVariableApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_create_variable(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorVariableApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchCreateVariableErrorBody]:
        """Creates a batch of variables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchCreateVariable"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorVariableApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_create_variable_error_mapper,
            request_options=request_options,
        )

    async def batch_get_variable(
        self, x_amz_target: XAmzTargetBatchGetVariableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchGetVariableErrorBody]:
        """Gets a batch of variables.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetVariable"),
            headers=[
                param[XAmzTargetBatchGetVariableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_variable_error_mapper,
            request_options=request_options,
        )

    async def create_variable(
        self, x_amz_target: XAmzTargetCreateVariableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateVariableErrorBody]:
        """Creates a variable.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateVariable"),
            headers=[
                param[XAmzTargetCreateVariableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_variable_error_mapper,
            request_options=request_options,
        )

    async def delete_variable(
        self, x_amz_target: XAmzTargetDeleteVariableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteVariableErrorBody]:
        """Deletes a variable. You can't delete variables that are included in an event type in Amazon Fraud Detector.
        Amazon Fraud Detector automatically deletes model output variables and SageMaker model output variables when you
        delete the model. You can't delete these variables manually. When you delete a variable, Amazon Fraud Detector
        permanently deletes that variable and the data is no longer stored in Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteVariable"),
            headers=[
                param[XAmzTargetDeleteVariableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_variable_error_mapper,
            request_options=request_options,
        )

    async def get_variables(
        self, x_amz_target: XAmzTargetGetVariablesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetVariablesErrorBody]:
        """Gets all of the variables or the specific variable. This is a paginated API. Providing null maxSizePerPage
        results in retrieving maximum of 100 records per page. If you provide maxSizePerPage the value must be between
        50 and 100. To get the next page result, a provide a pagination token from GetVariablesResult as part of your
        request. Null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetVariables"),
            headers=[
                param[XAmzTargetGetVariablesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_variables_error_mapper,
            request_options=request_options,
        )

    async def update_variable(
        self, x_amz_target: XAmzTargetUpdateVariableOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateVariableErrorBody]:
        """Updates a variable.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateVariable"),
            headers=[
                param[XAmzTargetUpdateVariableOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_variable_error_mapper,
            request_options=request_options,
        )
