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
from ..errors.delete_entity_type_error import DeleteEntityTypeErrorBody, delete_entity_type_error_mapper
from ..errors.get_entity_types_error import GetEntityTypesErrorBody, get_entity_types_error_mapper
from ..errors.put_entity_type_error import PutEntityTypeErrorBody, put_entity_type_error_mapper
from ..models.enums.x_amz_target_amazon_fraud_detector_entity_type_api import (
    XAmzTargetAmazonFraudDetectorEntityTypeApiOrStr,
)
from ..models.enums.x_amz_target_get_entity_types import XAmzTargetGetEntityTypesOrStr
from ..models.enums.x_amz_target_put_entity_type import XAmzTargetPutEntityTypeOrStr
from ..server.server import Server


class EntityTypeApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EntityTypeApiWithRawResponse(client, server, auth)

    def delete_entity_type(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorEntityTypeApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an entity type. You cannot delete an entity type that is included in an event type. When you delete
        an entity type, Amazon Fraud Detector permanently deletes that entity type and the data is no longer stored in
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
        return unwrap(self._with_raw_response.delete_entity_type(x_amz_target, request_options=request_options))

    def get_entity_types(
        self, x_amz_target: XAmzTargetGetEntityTypesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets all entity types or a specific entity type if a name is specified. This is a paginated API. If you
        provide a null maxResults, this action retrieves a maximum of 10 records per page. If you provide a maxResults,
        the value must be between 5 and 10. To get the next page results, provide the pagination token from the
        GetEntityTypesResponse as part of your request. A null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_entity_types(x_amz_target, request_options=request_options))

    def put_entity_type(
        self, x_amz_target: XAmzTargetPutEntityTypeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates an entity type. An entity represents who is performing the event. As part of a fraud
        prediction, you pass the entity ID to indicate the specific entity who performed the event. An entity type
        classifies the entity. Example classifications include customer, merchant, or account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_entity_type(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> EntityTypeApiWithRawResponse:
        return self._with_raw_response


class AsyncEntityTypeApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEntityTypeApiWithRawResponse(client, server, auth)

    async def delete_entity_type(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorEntityTypeApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an entity type. You cannot delete an entity type that is included in an event type. When you delete
        an entity type, Amazon Fraud Detector permanently deletes that entity type and the data is no longer stored in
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
        return unwrap(await self._with_raw_response.delete_entity_type(x_amz_target, request_options=request_options))

    async def get_entity_types(
        self, x_amz_target: XAmzTargetGetEntityTypesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets all entity types or a specific entity type if a name is specified. This is a paginated API. If you
        provide a null maxResults, this action retrieves a maximum of 10 records per page. If you provide a maxResults,
        the value must be between 5 and 10. To get the next page results, provide the pagination token from the
        GetEntityTypesResponse as part of your request. A null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_entity_types(x_amz_target, request_options=request_options))

    async def put_entity_type(
        self, x_amz_target: XAmzTargetPutEntityTypeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates an entity type. An entity represents who is performing the event. As part of a fraud
        prediction, you pass the entity ID to indicate the specific entity who performed the event. An entity type
        classifies the entity. Example classifications include customer, merchant, or account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_entity_type(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncEntityTypeApiWithRawResponse:
        return self._with_raw_response


class EntityTypeApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_entity_type(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorEntityTypeApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteEntityTypeErrorBody]:
        """Deletes an entity type. You cannot delete an entity type that is included in an event type. When you delete
        an entity type, Amazon Fraud Detector permanently deletes that entity type and the data is no longer stored in
        Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEntityType"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorEntityTypeApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_entity_type_error_mapper,
            request_options=request_options,
        )

    def get_entity_types(
        self, x_amz_target: XAmzTargetGetEntityTypesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetEntityTypesErrorBody]:
        """Gets all entity types or a specific entity type if a name is specified. This is a paginated API. If you
        provide a null maxResults, this action retrieves a maximum of 10 records per page. If you provide a maxResults,
        the value must be between 5 and 10. To get the next page results, provide the pagination token from the
        GetEntityTypesResponse as part of your request. A null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetEntityTypes"),
            headers=[
                param[XAmzTargetGetEntityTypesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_entity_types_error_mapper,
            request_options=request_options,
        )

    def put_entity_type(
        self, x_amz_target: XAmzTargetPutEntityTypeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutEntityTypeErrorBody]:
        """Creates or updates an entity type. An entity represents who is performing the event. As part of a fraud
        prediction, you pass the entity ID to indicate the specific entity who performed the event. An entity type
        classifies the entity. Example classifications include customer, merchant, or account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutEntityType"),
            headers=[
                param[XAmzTargetPutEntityTypeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_entity_type_error_mapper,
            request_options=request_options,
        )


class AsyncEntityTypeApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_entity_type(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorEntityTypeApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteEntityTypeErrorBody]:
        """Deletes an entity type. You cannot delete an entity type that is included in an event type. When you delete
        an entity type, Amazon Fraud Detector permanently deletes that entity type and the data is no longer stored in
        Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEntityType"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorEntityTypeApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_entity_type_error_mapper,
            request_options=request_options,
        )

    async def get_entity_types(
        self, x_amz_target: XAmzTargetGetEntityTypesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetEntityTypesErrorBody]:
        """Gets all entity types or a specific entity type if a name is specified. This is a paginated API. If you
        provide a null maxResults, this action retrieves a maximum of 10 records per page. If you provide a maxResults,
        the value must be between 5 and 10. To get the next page results, provide the pagination token from the
        GetEntityTypesResponse as part of your request. A null pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetEntityTypes"),
            headers=[
                param[XAmzTargetGetEntityTypesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_entity_types_error_mapper,
            request_options=request_options,
        )

    async def put_entity_type(
        self, x_amz_target: XAmzTargetPutEntityTypeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutEntityTypeErrorBody]:
        """Creates or updates an entity type. An entity represents who is performing the event. As part of a fraud
        prediction, you pass the entity ID to indicate the specific entity who performed the event. An entity type
        classifies the entity. Example classifications include customer, merchant, or account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutEntityType"),
            headers=[
                param[XAmzTargetPutEntityTypeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_entity_type_error_mapper,
            request_options=request_options,
        )
