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
from ..errors.delete_event_type_error import DeleteEventTypeErrorBody, delete_event_type_error_mapper
from ..errors.get_event_types_error import GetEventTypesErrorBody, get_event_types_error_mapper
from ..errors.put_event_type_error import PutEventTypeErrorBody, put_event_type_error_mapper
from ..models.enums.x_amz_target_amazon_fraud_detector_event_types_api import (
    XAmzTargetAmazonFraudDetectorEventTypesApiOrStr,
)
from ..models.enums.x_amz_target_get_event_types import XAmzTargetGetEventTypesOrStr
from ..models.enums.x_amz_target_put_event_type import XAmzTargetPutEventTypeOrStr
from ..server.server import Server


class EventTypes:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EventTypesWithRawResponse(client, server, auth)

    def delete_event_type(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorEventTypesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an event type. You cannot delete an event type that is used in a detector or a model. When you delete
        an event type, Amazon Fraud Detector permanently deletes that event type and the data is no longer stored in
        Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_event_type(x_amz_target, request_options=request_options))

    def get_event_types(
        self, x_amz_target: XAmzTargetGetEventTypesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets all event types or a specific event type if name is provided. This is a paginated API. If you provide a
        null maxResults, this action retrieves a maximum of 10 records per page. If you provide a maxResults, the value
        must be between 5 and 10. To get the next page results, provide the pagination token from the
        GetEventTypesResponse as part of your request. A null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_event_types(x_amz_target, request_options=request_options))

    def put_event_type(
        self, x_amz_target: XAmzTargetPutEventTypeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates an event type. An event is a business activity that is evaluated for fraud risk. With
        Amazon Fraud Detector, you generate fraud predictions for events. An event type defines the structure for an
        event sent to Amazon Fraud Detector. This includes the variables sent as part of the event, the entity
        performing the event (such as a customer), and the labels that classify the event. Example event types include
        online payment transactions, account registrations, and authentications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_event_type(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> EventTypesWithRawResponse:
        return self._with_raw_response


class AsyncEventTypes:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEventTypesWithRawResponse(client, server, auth)

    async def delete_event_type(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorEventTypesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an event type. You cannot delete an event type that is used in a detector or a model. When you delete
        an event type, Amazon Fraud Detector permanently deletes that event type and the data is no longer stored in
        Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_event_type(x_amz_target, request_options=request_options))

    async def get_event_types(
        self, x_amz_target: XAmzTargetGetEventTypesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets all event types or a specific event type if name is provided. This is a paginated API. If you provide a
        null maxResults, this action retrieves a maximum of 10 records per page. If you provide a maxResults, the value
        must be between 5 and 10. To get the next page results, provide the pagination token from the
        GetEventTypesResponse as part of your request. A null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_event_types(x_amz_target, request_options=request_options))

    async def put_event_type(
        self, x_amz_target: XAmzTargetPutEventTypeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates an event type. An event is a business activity that is evaluated for fraud risk. With
        Amazon Fraud Detector, you generate fraud predictions for events. An event type defines the structure for an
        event sent to Amazon Fraud Detector. This includes the variables sent as part of the event, the entity
        performing the event (such as a customer), and the labels that classify the event. Example event types include
        online payment transactions, account registrations, and authentications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_event_type(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncEventTypesWithRawResponse:
        return self._with_raw_response


class EventTypesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_event_type(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorEventTypesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteEventTypeErrorBody]:
        """Deletes an event type. You cannot delete an event type that is used in a detector or a model. When you delete
        an event type, Amazon Fraud Detector permanently deletes that event type and the data is no longer stored in
        Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEventType"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorEventTypesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_event_type_error_mapper,
            request_options=request_options,
        )

    def get_event_types(
        self, x_amz_target: XAmzTargetGetEventTypesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetEventTypesErrorBody]:
        """Gets all event types or a specific event type if name is provided. This is a paginated API. If you provide a
        null maxResults, this action retrieves a maximum of 10 records per page. If you provide a maxResults, the value
        must be between 5 and 10. To get the next page results, provide the pagination token from the
        GetEventTypesResponse as part of your request. A null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetEventTypes"),
            headers=[
                param[XAmzTargetGetEventTypesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_event_types_error_mapper,
            request_options=request_options,
        )

    def put_event_type(
        self, x_amz_target: XAmzTargetPutEventTypeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutEventTypeErrorBody]:
        """Creates or updates an event type. An event is a business activity that is evaluated for fraud risk. With
        Amazon Fraud Detector, you generate fraud predictions for events. An event type defines the structure for an
        event sent to Amazon Fraud Detector. This includes the variables sent as part of the event, the entity
        performing the event (such as a customer), and the labels that classify the event. Example event types include
        online payment transactions, account registrations, and authentications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutEventType"),
            headers=[
                param[XAmzTargetPutEventTypeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_event_type_error_mapper,
            request_options=request_options,
        )


class AsyncEventTypesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_event_type(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorEventTypesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteEventTypeErrorBody]:
        """Deletes an event type. You cannot delete an event type that is used in a detector or a model. When you delete
        an event type, Amazon Fraud Detector permanently deletes that event type and the data is no longer stored in
        Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEventType"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorEventTypesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_event_type_error_mapper,
            request_options=request_options,
        )

    async def get_event_types(
        self, x_amz_target: XAmzTargetGetEventTypesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetEventTypesErrorBody]:
        """Gets all event types or a specific event type if name is provided. This is a paginated API. If you provide a
        null maxResults, this action retrieves a maximum of 10 records per page. If you provide a maxResults, the value
        must be between 5 and 10. To get the next page results, provide the pagination token from the
        GetEventTypesResponse as part of your request. A null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetEventTypes"),
            headers=[
                param[XAmzTargetGetEventTypesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_event_types_error_mapper,
            request_options=request_options,
        )

    async def put_event_type(
        self, x_amz_target: XAmzTargetPutEventTypeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutEventTypeErrorBody]:
        """Creates or updates an event type. An event is a business activity that is evaluated for fraud risk. With
        Amazon Fraud Detector, you generate fraud predictions for events. An event type defines the structure for an
        event sent to Amazon Fraud Detector. This includes the variables sent as part of the event, the entity
        performing the event (such as a customer), and the labels that classify the event. Example event types include
        online payment transactions, account registrations, and authentications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutEventType"),
            headers=[
                param[XAmzTargetPutEventTypeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_event_type_error_mapper,
            request_options=request_options,
        )
