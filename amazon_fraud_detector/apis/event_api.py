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
from ..errors.delete_event_error import DeleteEventErrorBody, delete_event_error_mapper
from ..errors.delete_events_by_event_type_error import (
    DeleteEventsByEventTypeErrorBody,
    delete_events_by_event_type_error_mapper,
)
from ..errors.get_event_error import GetEventErrorBody, get_event_error_mapper
from ..errors.send_event_error import SendEventErrorBody, send_event_error_mapper
from ..models.enums.x_amz_target_amazon_fraud_detector_event_api import XAmzTargetAmazonFraudDetectorEventApiOrStr
from ..models.enums.x_amz_target_delete_events_by_event_type import XAmzTargetDeleteEventsByEventTypeOrStr
from ..models.enums.x_amz_target_get_event import XAmzTargetGetEventOrStr
from ..models.enums.x_amz_target_send_event import XAmzTargetSendEventOrStr
from ..server.server import Server


class EventApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EventApiWithRawResponse(client, server, auth)

    def delete_event(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorEventApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified event. When you delete an event, Amazon Fraud Detector permanently deletes that event
        and the event data is no longer stored in Amazon Fraud Detector. If deleteAuditHistory is True, event data is
        available through search for up to 30 seconds after the delete operation is completed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_event(x_amz_target, request_options=request_options))

    def delete_events_by_event_type(
        self,
        x_amz_target: XAmzTargetDeleteEventsByEventTypeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes all events of a particular event type.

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
            self._with_raw_response.delete_events_by_event_type(x_amz_target, request_options=request_options)
        )

    def get_event(
        self, x_amz_target: XAmzTargetGetEventOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves details of events stored with Amazon Fraud Detector. This action does not retrieve prediction
        results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_event(x_amz_target, request_options=request_options))

    def send_event(
        self, x_amz_target: XAmzTargetSendEventOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Stores events in Amazon Fraud Detector without generating fraud predictions for those events. For example,
        you can use SendEvent to upload a historical dataset, which you can then later use to train a model.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.send_event(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> EventApiWithRawResponse:
        return self._with_raw_response


class AsyncEventApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEventApiWithRawResponse(client, server, auth)

    async def delete_event(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorEventApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified event. When you delete an event, Amazon Fraud Detector permanently deletes that event
        and the event data is no longer stored in Amazon Fraud Detector. If deleteAuditHistory is True, event data is
        available through search for up to 30 seconds after the delete operation is completed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.delete_event(x_amz_target, request_options=request_options))

    async def delete_events_by_event_type(
        self,
        x_amz_target: XAmzTargetDeleteEventsByEventTypeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes all events of a particular event type.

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
            await self._with_raw_response.delete_events_by_event_type(x_amz_target, request_options=request_options)
        )

    async def get_event(
        self, x_amz_target: XAmzTargetGetEventOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves details of events stored with Amazon Fraud Detector. This action does not retrieve prediction
        results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_event(x_amz_target, request_options=request_options))

    async def send_event(
        self, x_amz_target: XAmzTargetSendEventOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Stores events in Amazon Fraud Detector without generating fraud predictions for those events. For example,
        you can use SendEvent to upload a historical dataset, which you can then later use to train a model.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.send_event(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncEventApiWithRawResponse:
        return self._with_raw_response


class EventApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_event(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorEventApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteEventErrorBody]:
        """Deletes the specified event. When you delete an event, Amazon Fraud Detector permanently deletes that event
        and the event data is no longer stored in Amazon Fraud Detector. If deleteAuditHistory is True, event data is
        available through search for up to 30 seconds after the delete operation is completed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEvent"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorEventApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_event_error_mapper,
            request_options=request_options,
        )

    def delete_events_by_event_type(
        self,
        x_amz_target: XAmzTargetDeleteEventsByEventTypeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteEventsByEventTypeErrorBody]:
        """Deletes all events of a particular event type.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEventsByEventType"),
            headers=[
                param[XAmzTargetDeleteEventsByEventTypeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_events_by_event_type_error_mapper,
            request_options=request_options,
        )

    def get_event(
        self, x_amz_target: XAmzTargetGetEventOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetEventErrorBody]:
        """Retrieves details of events stored with Amazon Fraud Detector. This action does not retrieve prediction
        results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetEvent"),
            headers=[
                param[XAmzTargetGetEventOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_event_error_mapper,
            request_options=request_options,
        )

    def send_event(
        self, x_amz_target: XAmzTargetSendEventOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SendEventErrorBody]:
        """Stores events in Amazon Fraud Detector without generating fraud predictions for those events. For example,
        you can use SendEvent to upload a historical dataset, which you can then later use to train a model.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SendEvent"),
            headers=[
                param[XAmzTargetSendEventOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=send_event_error_mapper,
            request_options=request_options,
        )


class AsyncEventApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_event(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorEventApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteEventErrorBody]:
        """Deletes the specified event. When you delete an event, Amazon Fraud Detector permanently deletes that event
        and the event data is no longer stored in Amazon Fraud Detector. If deleteAuditHistory is True, event data is
        available through search for up to 30 seconds after the delete operation is completed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEvent"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorEventApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_event_error_mapper,
            request_options=request_options,
        )

    async def delete_events_by_event_type(
        self,
        x_amz_target: XAmzTargetDeleteEventsByEventTypeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteEventsByEventTypeErrorBody]:
        """Deletes all events of a particular event type.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEventsByEventType"),
            headers=[
                param[XAmzTargetDeleteEventsByEventTypeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_events_by_event_type_error_mapper,
            request_options=request_options,
        )

    async def get_event(
        self, x_amz_target: XAmzTargetGetEventOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetEventErrorBody]:
        """Retrieves details of events stored with Amazon Fraud Detector. This action does not retrieve prediction
        results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetEvent"),
            headers=[
                param[XAmzTargetGetEventOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_event_error_mapper,
            request_options=request_options,
        )

    async def send_event(
        self, x_amz_target: XAmzTargetSendEventOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, SendEventErrorBody]:
        """Stores events in Amazon Fraud Detector without generating fraud predictions for those events. For example,
        you can use SendEvent to upload a historical dataset, which you can then later use to train a model.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SendEvent"),
            headers=[
                param[XAmzTargetSendEventOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=send_event_error_mapper,
            request_options=request_options,
        )
