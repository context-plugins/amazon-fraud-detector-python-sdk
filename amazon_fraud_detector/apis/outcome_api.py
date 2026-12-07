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
from ..errors.delete_outcome_error import DeleteOutcomeErrorBody, delete_outcome_error_mapper
from ..errors.get_outcomes_error import GetOutcomesErrorBody, get_outcomes_error_mapper
from ..errors.put_outcome_error import PutOutcomeErrorBody, put_outcome_error_mapper
from ..models.enums.x_amz_target_amazon_fraud_detector_outcome_api import XAmzTargetAmazonFraudDetectorOutcomeApiOrStr
from ..models.enums.x_amz_target_get_outcomes import XAmzTargetGetOutcomesOrStr
from ..models.enums.x_amz_target_put_outcome import XAmzTargetPutOutcomeOrStr
from ..server.server import Server


class OutcomeApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OutcomeApiWithRawResponse(client, server, auth)

    def delete_outcome(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorOutcomeApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an outcome. You cannot delete an outcome that is used in a rule version. When you delete an outcome,
        Amazon Fraud Detector permanently deletes that outcome and the data is no longer stored in Amazon Fraud
        Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_outcome(x_amz_target, request_options=request_options))

    def get_outcomes(
        self, x_amz_target: XAmzTargetGetOutcomesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets one or more outcomes. This is a paginated API. If you provide a null maxResults, this actions retrieves
        a maximum of 100 records per page. If you provide a maxResults, the value must be between 50 and 100. To get the
        next page results, provide the pagination token from the GetOutcomesResult as part of your request. A null
        pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_outcomes(x_amz_target, request_options=request_options))

    def put_outcome(
        self, x_amz_target: XAmzTargetPutOutcomeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates an outcome.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_outcome(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OutcomeApiWithRawResponse:
        return self._with_raw_response


class AsyncOutcomeApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOutcomeApiWithRawResponse(client, server, auth)

    async def delete_outcome(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorOutcomeApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an outcome. You cannot delete an outcome that is used in a rule version. When you delete an outcome,
        Amazon Fraud Detector permanently deletes that outcome and the data is no longer stored in Amazon Fraud
        Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_outcome(x_amz_target, request_options=request_options))

    async def get_outcomes(
        self, x_amz_target: XAmzTargetGetOutcomesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets one or more outcomes. This is a paginated API. If you provide a null maxResults, this actions retrieves
        a maximum of 100 records per page. If you provide a maxResults, the value must be between 50 and 100. To get the
        next page results, provide the pagination token from the GetOutcomesResult as part of your request. A null
        pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_outcomes(x_amz_target, request_options=request_options))

    async def put_outcome(
        self, x_amz_target: XAmzTargetPutOutcomeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates an outcome.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_outcome(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOutcomeApiWithRawResponse:
        return self._with_raw_response


class OutcomeApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_outcome(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorOutcomeApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteOutcomeErrorBody]:
        """Deletes an outcome. You cannot delete an outcome that is used in a rule version. When you delete an outcome,
        Amazon Fraud Detector permanently deletes that outcome and the data is no longer stored in Amazon Fraud
        Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteOutcome"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorOutcomeApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_outcome_error_mapper,
            request_options=request_options,
        )

    def get_outcomes(
        self, x_amz_target: XAmzTargetGetOutcomesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetOutcomesErrorBody]:
        """Gets one or more outcomes. This is a paginated API. If you provide a null maxResults, this actions retrieves
        a maximum of 100 records per page. If you provide a maxResults, the value must be between 50 and 100. To get the
        next page results, provide the pagination token from the GetOutcomesResult as part of your request. A null
        pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetOutcomes"),
            headers=[
                param[XAmzTargetGetOutcomesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_outcomes_error_mapper,
            request_options=request_options,
        )

    def put_outcome(
        self, x_amz_target: XAmzTargetPutOutcomeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutOutcomeErrorBody]:
        """Creates or updates an outcome.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutOutcome"),
            headers=[
                param[XAmzTargetPutOutcomeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_outcome_error_mapper,
            request_options=request_options,
        )


class AsyncOutcomeApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_outcome(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorOutcomeApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteOutcomeErrorBody]:
        """Deletes an outcome. You cannot delete an outcome that is used in a rule version. When you delete an outcome,
        Amazon Fraud Detector permanently deletes that outcome and the data is no longer stored in Amazon Fraud
        Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteOutcome"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorOutcomeApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_outcome_error_mapper,
            request_options=request_options,
        )

    async def get_outcomes(
        self, x_amz_target: XAmzTargetGetOutcomesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetOutcomesErrorBody]:
        """Gets one or more outcomes. This is a paginated API. If you provide a null maxResults, this actions retrieves
        a maximum of 100 records per page. If you provide a maxResults, the value must be between 50 and 100. To get the
        next page results, provide the pagination token from the GetOutcomesResult as part of your request. A null
        pagination token fetches the records from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetOutcomes"),
            headers=[
                param[XAmzTargetGetOutcomesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_outcomes_error_mapper,
            request_options=request_options,
        )

    async def put_outcome(
        self, x_amz_target: XAmzTargetPutOutcomeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutOutcomeErrorBody]:
        """Creates or updates an outcome.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutOutcome"),
            headers=[
                param[XAmzTargetPutOutcomeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_outcome_error_mapper,
            request_options=request_options,
        )
