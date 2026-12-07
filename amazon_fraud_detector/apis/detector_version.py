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
from ..errors.create_detector_version_error import CreateDetectorVersionErrorBody, create_detector_version_error_mapper
from ..errors.delete_detector_version_error import DeleteDetectorVersionErrorBody, delete_detector_version_error_mapper
from ..errors.get_detector_version_error import GetDetectorVersionErrorBody, get_detector_version_error_mapper
from ..errors.update_detector_version_error import UpdateDetectorVersionErrorBody, update_detector_version_error_mapper
from ..models.enums.x_amz_target_amazon_fraud_detector_detector_version_api import (
    XAmzTargetAmazonFraudDetectorDetectorVersionApiOrStr,
)
from ..models.enums.x_amz_target_delete_detector_version import XAmzTargetDeleteDetectorVersionOrStr
from ..models.enums.x_amz_target_get_detector_version import XAmzTargetGetDetectorVersionOrStr
from ..models.enums.x_amz_target_update_detector_version import XAmzTargetUpdateDetectorVersionOrStr
from ..server.server import Server


class DetectorVersion:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DetectorVersionWithRawResponse(client, server, auth)

    def create_detector_version(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorDetectorVersionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a detector version. The detector version starts in a DRAFT status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_detector_version(x_amz_target, request_options=request_options))

    def delete_detector_version(
        self, x_amz_target: XAmzTargetDeleteDetectorVersionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the detector version. You cannot delete detector versions that are in ACTIVE status. When you delete
        a detector version, Amazon Fraud Detector permanently deletes the detector and the data is no longer stored in
        Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_detector_version(x_amz_target, request_options=request_options))

    def get_detector_version(
        self, x_amz_target: XAmzTargetGetDetectorVersionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets a particular detector version.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_detector_version(x_amz_target, request_options=request_options))

    def update_detector_version(
        self, x_amz_target: XAmzTargetUpdateDetectorVersionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a detector version. The detector version attributes that you can update include models, external
        model endpoints, rules, rule execution mode, and description. You can only update a DRAFT detector version.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_detector_version(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DetectorVersionWithRawResponse:
        return self._with_raw_response


class AsyncDetectorVersion:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDetectorVersionWithRawResponse(client, server, auth)

    async def create_detector_version(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorDetectorVersionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a detector version. The detector version starts in a DRAFT status.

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
            await self._with_raw_response.create_detector_version(x_amz_target, request_options=request_options)
        )

    async def delete_detector_version(
        self,
        x_amz_target: XAmzTargetDeleteDetectorVersionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the detector version. You cannot delete detector versions that are in ACTIVE status. When you delete
        a detector version, Amazon Fraud Detector permanently deletes the detector and the data is no longer stored in
        Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_detector_version(x_amz_target, request_options=request_options)
        )

    async def get_detector_version(
        self,
        x_amz_target: XAmzTargetGetDetectorVersionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets a particular detector version.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_detector_version(x_amz_target, request_options=request_options))

    async def update_detector_version(
        self,
        x_amz_target: XAmzTargetUpdateDetectorVersionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a detector version. The detector version attributes that you can update include models, external
        model endpoints, rules, rule execution mode, and description. You can only update a DRAFT detector version.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_detector_version(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDetectorVersionWithRawResponse:
        return self._with_raw_response


class DetectorVersionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_detector_version(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorDetectorVersionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDetectorVersionErrorBody]:
        """Creates a detector version. The detector version starts in a DRAFT status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDetectorVersion"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorDetectorVersionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_detector_version_error_mapper,
            request_options=request_options,
        )

    def delete_detector_version(
        self, x_amz_target: XAmzTargetDeleteDetectorVersionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDetectorVersionErrorBody]:
        """Deletes the detector version. You cannot delete detector versions that are in ACTIVE status. When you delete
        a detector version, Amazon Fraud Detector permanently deletes the detector and the data is no longer stored in
        Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDetectorVersion"),
            headers=[
                param[XAmzTargetDeleteDetectorVersionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_detector_version_error_mapper,
            request_options=request_options,
        )

    def get_detector_version(
        self, x_amz_target: XAmzTargetGetDetectorVersionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDetectorVersionErrorBody]:
        """Gets a particular detector version.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDetectorVersion"),
            headers=[
                param[XAmzTargetGetDetectorVersionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_detector_version_error_mapper,
            request_options=request_options,
        )

    def update_detector_version(
        self, x_amz_target: XAmzTargetUpdateDetectorVersionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateDetectorVersionErrorBody]:
        """Updates a detector version. The detector version attributes that you can update include models, external
        model endpoints, rules, rule execution mode, and description. You can only update a DRAFT detector version.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDetectorVersion"),
            headers=[
                param[XAmzTargetUpdateDetectorVersionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_detector_version_error_mapper,
            request_options=request_options,
        )


class AsyncDetectorVersionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_detector_version(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorDetectorVersionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDetectorVersionErrorBody]:
        """Creates a detector version. The detector version starts in a DRAFT status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateDetectorVersion"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorDetectorVersionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_detector_version_error_mapper,
            request_options=request_options,
        )

    async def delete_detector_version(
        self,
        x_amz_target: XAmzTargetDeleteDetectorVersionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDetectorVersionErrorBody]:
        """Deletes the detector version. You cannot delete detector versions that are in ACTIVE status. When you delete
        a detector version, Amazon Fraud Detector permanently deletes the detector and the data is no longer stored in
        Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDetectorVersion"),
            headers=[
                param[XAmzTargetDeleteDetectorVersionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_detector_version_error_mapper,
            request_options=request_options,
        )

    async def get_detector_version(
        self,
        x_amz_target: XAmzTargetGetDetectorVersionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDetectorVersionErrorBody]:
        """Gets a particular detector version.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDetectorVersion"),
            headers=[
                param[XAmzTargetGetDetectorVersionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_detector_version_error_mapper,
            request_options=request_options,
        )

    async def update_detector_version(
        self,
        x_amz_target: XAmzTargetUpdateDetectorVersionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateDetectorVersionErrorBody]:
        """Updates a detector version. The detector version attributes that you can update include models, external
        model endpoints, rules, rule execution mode, and description. You can only update a DRAFT detector version.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDetectorVersion"),
            headers=[
                param[XAmzTargetUpdateDetectorVersionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_detector_version_error_mapper,
            request_options=request_options,
        )
