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
from ..errors.create_list_error import CreateListErrorBody, create_list_error_mapper
from ..errors.delete_list_error import DeleteListErrorBody, delete_list_error_mapper
from ..errors.update_list_error import UpdateListErrorBody, update_list_error_mapper
from ..models.enums.x_amz_target_amazon_fraud_detector_list_api import XAmzTargetAmazonFraudDetectorListApiOrStr
from ..models.enums.x_amz_target_delete_list import XAmzTargetDeleteListOrStr
from ..models.enums.x_amz_target_update_list import XAmzTargetUpdateListOrStr
from ..server.server import Server


class ListApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListApiWithRawResponse(client, server, auth)

    def create_list(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorListApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a list. List is a set of input data for a variable in your event dataset. You use the input data in a
        rule that's associated with your detector. For more information, see Lists.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_list(x_amz_target, request_options=request_options))

    def delete_list(
        self, x_amz_target: XAmzTargetDeleteListOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the list, provided it is not used in a rule. When you delete a list, Amazon Fraud Detector
        permanently deletes that list and the elements in the list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_list(x_amz_target, request_options=request_options))

    def update_list(
        self, x_amz_target: XAmzTargetUpdateListOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_list(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ListApiWithRawResponse:
        return self._with_raw_response


class AsyncListApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListApiWithRawResponse(client, server, auth)

    async def create_list(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorListApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a list. List is a set of input data for a variable in your event dataset. You use the input data in a
        rule that's associated with your detector. For more information, see Lists.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_list(x_amz_target, request_options=request_options))

    async def delete_list(
        self, x_amz_target: XAmzTargetDeleteListOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the list, provided it is not used in a rule. When you delete a list, Amazon Fraud Detector
        permanently deletes that list and the elements in the list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_list(x_amz_target, request_options=request_options))

    async def update_list(
        self, x_amz_target: XAmzTargetUpdateListOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates a list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_list(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncListApiWithRawResponse:
        return self._with_raw_response


class ListApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_list(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorListApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateListErrorBody]:
        """Creates a list. List is a set of input data for a variable in your event dataset. You use the input data in a
        rule that's associated with your detector. For more information, see Lists.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateList"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorListApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_list_error_mapper,
            request_options=request_options,
        )

    def delete_list(
        self, x_amz_target: XAmzTargetDeleteListOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteListErrorBody]:
        """Deletes the list, provided it is not used in a rule. When you delete a list, Amazon Fraud Detector
        permanently deletes that list and the elements in the list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteList"),
            headers=[
                param[XAmzTargetDeleteListOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_list_error_mapper,
            request_options=request_options,
        )

    def update_list(
        self, x_amz_target: XAmzTargetUpdateListOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateListErrorBody]:
        """Updates a list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateList"),
            headers=[
                param[XAmzTargetUpdateListOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_list_error_mapper,
            request_options=request_options,
        )


class AsyncListApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_list(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorListApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateListErrorBody]:
        """Creates a list. List is a set of input data for a variable in your event dataset. You use the input data in a
        rule that's associated with your detector. For more information, see Lists.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateList"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorListApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_list_error_mapper,
            request_options=request_options,
        )

    async def delete_list(
        self, x_amz_target: XAmzTargetDeleteListOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteListErrorBody]:
        """Deletes the list, provided it is not used in a rule. When you delete a list, Amazon Fraud Detector
        permanently deletes that list and the elements in the list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteList"),
            headers=[
                param[XAmzTargetDeleteListOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_list_error_mapper,
            request_options=request_options,
        )

    async def update_list(
        self, x_amz_target: XAmzTargetUpdateListOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateListErrorBody]:
        """Updates a list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateList"),
            headers=[
                param[XAmzTargetUpdateListOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_list_error_mapper,
            request_options=request_options,
        )
