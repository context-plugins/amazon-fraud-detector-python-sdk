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
from ..errors.get_event_prediction_error import GetEventPredictionErrorBody, get_event_prediction_error_mapper
from ..models.enums.x_amz_target_amazon_fraud_detector_predictions_api import (
    XAmzTargetAmazonFraudDetectorPredictionsApiOrStr,
)
from ..server.server import Server


class Predictions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PredictionsWithRawResponse(client, server, auth)

    def get_event_prediction(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorPredictionsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Evaluates an event against a detector version. If a version ID is not provided, the detector’s (ACTIVE)
        version is used.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ResourceUnavailableException InternalServerException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_event_prediction(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> PredictionsWithRawResponse:
        return self._with_raw_response


class AsyncPredictions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPredictionsWithRawResponse(client, server, auth)

    async def get_event_prediction(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorPredictionsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Evaluates an event against a detector version. If a version ID is not provided, the detector’s (ACTIVE)
        version is used.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ResourceUnavailableException InternalServerException
                ResourceNotFoundException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_event_prediction(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPredictionsWithRawResponse:
        return self._with_raw_response


class PredictionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_event_prediction(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorPredictionsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEventPredictionErrorBody]:
        """Evaluates an event against a detector version. If a version ID is not provided, the detector’s (ACTIVE)
        version is used.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetEventPrediction"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorPredictionsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_event_prediction_error_mapper,
            request_options=request_options,
        )


class AsyncPredictionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_event_prediction(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorPredictionsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEventPredictionErrorBody]:
        """Evaluates an event against a detector version. If a version ID is not provided, the detector’s (ACTIVE)
        version is used.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetEventPrediction"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorPredictionsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_event_prediction_error_mapper,
            request_options=request_options,
        )
