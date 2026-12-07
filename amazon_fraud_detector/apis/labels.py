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
from ..errors.delete_label_error import DeleteLabelErrorBody, delete_label_error_mapper
from ..errors.get_labels_error import GetLabelsErrorBody, get_labels_error_mapper
from ..errors.put_label_error import PutLabelErrorBody, put_label_error_mapper
from ..models.enums.x_amz_target_amazon_fraud_detector_labels_api import XAmzTargetAmazonFraudDetectorLabelsApiOrStr
from ..models.enums.x_amz_target_get_labels import XAmzTargetGetLabelsOrStr
from ..models.enums.x_amz_target_put_label import XAmzTargetPutLabelOrStr
from ..server.server import Server


class Labels:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LabelsWithRawResponse(client, server, auth)

    def delete_label(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorLabelsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a label. You cannot delete labels that are included in an event type in Amazon Fraud Detector. You
        cannot delete a label assigned to an event ID. You must first delete the relevant event ID. When you delete a
        label, Amazon Fraud Detector permanently deletes that label and the data is no longer stored in Amazon Fraud
        Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_label(x_amz_target, request_options=request_options))

    def get_labels(
        self, x_amz_target: XAmzTargetGetLabelsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets all labels or a specific label if name is provided. This is a paginated API. If you provide a null
        maxResults, this action retrieves a maximum of 50 records per page. If you provide a maxResults, the value must
        be between 10 and 50. To get the next page results, provide the pagination token from the GetGetLabelsResponse
        as part of your request. A null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_labels(x_amz_target, request_options=request_options))

    def put_label(
        self, x_amz_target: XAmzTargetPutLabelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates label. A label classifies an event as fraudulent or legitimate. Labels are associated with
        event types and used to train supervised machine learning models in Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_label(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> LabelsWithRawResponse:
        return self._with_raw_response


class AsyncLabels:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLabelsWithRawResponse(client, server, auth)

    async def delete_label(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorLabelsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a label. You cannot delete labels that are included in an event type in Amazon Fraud Detector. You
        cannot delete a label assigned to an event ID. You must first delete the relevant event ID. When you delete a
        label, Amazon Fraud Detector permanently deletes that label and the data is no longer stored in Amazon Fraud
        Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.delete_label(x_amz_target, request_options=request_options))

    async def get_labels(
        self, x_amz_target: XAmzTargetGetLabelsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets all labels or a specific label if name is provided. This is a paginated API. If you provide a null
        maxResults, this action retrieves a maximum of 50 records per page. If you provide a maxResults, the value must
        be between 10 and 50. To get the next page results, provide the pagination token from the GetGetLabelsResponse
        as part of your request. A null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_labels(x_amz_target, request_options=request_options))

    async def put_label(
        self, x_amz_target: XAmzTargetPutLabelOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates label. A label classifies an event as fraudulent or legitimate. Labels are associated with
        event types and used to train supervised machine learning models in Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_label(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLabelsWithRawResponse:
        return self._with_raw_response


class LabelsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_label(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorLabelsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLabelErrorBody]:
        """Deletes a label. You cannot delete labels that are included in an event type in Amazon Fraud Detector. You
        cannot delete a label assigned to an event ID. You must first delete the relevant event ID. When you delete a
        label, Amazon Fraud Detector permanently deletes that label and the data is no longer stored in Amazon Fraud
        Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLabel"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorLabelsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_label_error_mapper,
            request_options=request_options,
        )

    def get_labels(
        self, x_amz_target: XAmzTargetGetLabelsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLabelsErrorBody]:
        """Gets all labels or a specific label if name is provided. This is a paginated API. If you provide a null
        maxResults, this action retrieves a maximum of 50 records per page. If you provide a maxResults, the value must
        be between 10 and 50. To get the next page results, provide the pagination token from the GetGetLabelsResponse
        as part of your request. A null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLabels"),
            headers=[
                param[XAmzTargetGetLabelsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_labels_error_mapper,
            request_options=request_options,
        )

    def put_label(
        self, x_amz_target: XAmzTargetPutLabelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutLabelErrorBody]:
        """Creates or updates label. A label classifies an event as fraudulent or legitimate. Labels are associated with
        event types and used to train supervised machine learning models in Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutLabel"),
            headers=[
                param[XAmzTargetPutLabelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_label_error_mapper,
            request_options=request_options,
        )


class AsyncLabelsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_label(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorLabelsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLabelErrorBody]:
        """Deletes a label. You cannot delete labels that are included in an event type in Amazon Fraud Detector. You
        cannot delete a label assigned to an event ID. You must first delete the relevant event ID. When you delete a
        label, Amazon Fraud Detector permanently deletes that label and the data is no longer stored in Amazon Fraud
        Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLabel"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorLabelsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_label_error_mapper,
            request_options=request_options,
        )

    async def get_labels(
        self, x_amz_target: XAmzTargetGetLabelsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLabelsErrorBody]:
        """Gets all labels or a specific label if name is provided. This is a paginated API. If you provide a null
        maxResults, this action retrieves a maximum of 50 records per page. If you provide a maxResults, the value must
        be between 10 and 50. To get the next page results, provide the pagination token from the GetGetLabelsResponse
        as part of your request. A null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLabels"),
            headers=[
                param[XAmzTargetGetLabelsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_labels_error_mapper,
            request_options=request_options,
        )

    async def put_label(
        self, x_amz_target: XAmzTargetPutLabelOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutLabelErrorBody]:
        """Creates or updates label. A label classifies an event as fraudulent or legitimate. Labels are associated with
        event types and used to train supervised machine learning models in Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutLabel"),
            headers=[
                param[XAmzTargetPutLabelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_label_error_mapper,
            request_options=request_options,
        )
