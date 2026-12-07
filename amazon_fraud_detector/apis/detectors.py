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
from ..errors.delete_detector_error import DeleteDetectorErrorBody, delete_detector_error_mapper
from ..errors.describe_detector_error import DescribeDetectorErrorBody, describe_detector_error_mapper
from ..errors.get_detectors_error import GetDetectorsErrorBody, get_detectors_error_mapper
from ..errors.put_detector_error import PutDetectorErrorBody, put_detector_error_mapper
from ..models.enums.x_amz_target_amazon_fraud_detector_detectors_api import (
    XAmzTargetAmazonFraudDetectorDetectorsApiOrStr,
)
from ..models.enums.x_amz_target_describe_detector import XAmzTargetDescribeDetectorOrStr
from ..models.enums.x_amz_target_get_detectors import XAmzTargetGetDetectorsOrStr
from ..models.enums.x_amz_target_put_detector import XAmzTargetPutDetectorOrStr
from ..server.server import Server


class Detectors:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DetectorsWithRawResponse(client, server, auth)

    def delete_detector(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorDetectorsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the detector. Before deleting a detector, you must first delete all detector versions and rule
        versions associated with the detector. When you delete a detector, Amazon Fraud Detector permanently deletes the
        detector and the data is no longer stored in Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_detector(x_amz_target, request_options=request_options))

    def describe_detector(
        self, x_amz_target: XAmzTargetDescribeDetectorOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets all versions for a specified detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_detector(x_amz_target, request_options=request_options))

    def get_detectors(
        self, x_amz_target: XAmzTargetGetDetectorsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets all detectors or a single detector if a detectorId is specified. This is a paginated API. If you provide
        a null maxResults, this action retrieves a maximum of 10 records per page. If you provide a maxResults, the
        value must be between 5 and 10. To get the next page results, provide the pagination token from the
        GetDetectorsResponse as part of your request. A null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_detectors(x_amz_target, request_options=request_options))

    def put_detector(
        self, x_amz_target: XAmzTargetPutDetectorOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates a detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_detector(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DetectorsWithRawResponse:
        return self._with_raw_response


class AsyncDetectors:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDetectorsWithRawResponse(client, server, auth)

    async def delete_detector(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorDetectorsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the detector. Before deleting a detector, you must first delete all detector versions and rule
        versions associated with the detector. When you delete a detector, Amazon Fraud Detector permanently deletes the
        detector and the data is no longer stored in Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_detector(x_amz_target, request_options=request_options))

    async def describe_detector(
        self, x_amz_target: XAmzTargetDescribeDetectorOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets all versions for a specified detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_detector(x_amz_target, request_options=request_options))

    async def get_detectors(
        self, x_amz_target: XAmzTargetGetDetectorsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets all detectors or a single detector if a detectorId is specified. This is a paginated API. If you provide
        a null maxResults, this action retrieves a maximum of 10 records per page. If you provide a maxResults, the
        value must be between 5 and 10. To get the next page results, provide the pagination token from the
        GetDetectorsResponse as part of your request. A null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_detectors(x_amz_target, request_options=request_options))

    async def put_detector(
        self, x_amz_target: XAmzTargetPutDetectorOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates a detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_detector(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDetectorsWithRawResponse:
        return self._with_raw_response


class DetectorsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_detector(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorDetectorsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDetectorErrorBody]:
        """Deletes the detector. Before deleting a detector, you must first delete all detector versions and rule
        versions associated with the detector. When you delete a detector, Amazon Fraud Detector permanently deletes the
        detector and the data is no longer stored in Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDetector"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorDetectorsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_detector_error_mapper,
            request_options=request_options,
        )

    def describe_detector(
        self, x_amz_target: XAmzTargetDescribeDetectorOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeDetectorErrorBody]:
        """Gets all versions for a specified detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDetector"),
            headers=[
                param[XAmzTargetDescribeDetectorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_detector_error_mapper,
            request_options=request_options,
        )

    def get_detectors(
        self, x_amz_target: XAmzTargetGetDetectorsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDetectorsErrorBody]:
        """Gets all detectors or a single detector if a detectorId is specified. This is a paginated API. If you provide
        a null maxResults, this action retrieves a maximum of 10 records per page. If you provide a maxResults, the
        value must be between 5 and 10. To get the next page results, provide the pagination token from the
        GetDetectorsResponse as part of your request. A null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDetectors"),
            headers=[
                param[XAmzTargetGetDetectorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_detectors_error_mapper,
            request_options=request_options,
        )

    def put_detector(
        self, x_amz_target: XAmzTargetPutDetectorOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutDetectorErrorBody]:
        """Creates or updates a detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutDetector"),
            headers=[
                param[XAmzTargetPutDetectorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_detector_error_mapper,
            request_options=request_options,
        )


class AsyncDetectorsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_detector(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorDetectorsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDetectorErrorBody]:
        """Deletes the detector. Before deleting a detector, you must first delete all detector versions and rule
        versions associated with the detector. When you delete a detector, Amazon Fraud Detector permanently deletes the
        detector and the data is no longer stored in Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDetector"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorDetectorsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_detector_error_mapper,
            request_options=request_options,
        )

    async def describe_detector(
        self, x_amz_target: XAmzTargetDescribeDetectorOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeDetectorErrorBody]:
        """Gets all versions for a specified detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDetector"),
            headers=[
                param[XAmzTargetDescribeDetectorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_detector_error_mapper,
            request_options=request_options,
        )

    async def get_detectors(
        self, x_amz_target: XAmzTargetGetDetectorsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDetectorsErrorBody]:
        """Gets all detectors or a single detector if a detectorId is specified. This is a paginated API. If you provide
        a null maxResults, this action retrieves a maximum of 10 records per page. If you provide a maxResults, the
        value must be between 5 and 10. To get the next page results, provide the pagination token from the
        GetDetectorsResponse as part of your request. A null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDetectors"),
            headers=[
                param[XAmzTargetGetDetectorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_detectors_error_mapper,
            request_options=request_options,
        )

    async def put_detector(
        self, x_amz_target: XAmzTargetPutDetectorOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutDetectorErrorBody]:
        """Creates or updates a detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutDetector"),
            headers=[
                param[XAmzTargetPutDetectorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_detector_error_mapper,
            request_options=request_options,
        )
