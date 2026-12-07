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
from ..errors.create_rule_error import CreateRuleErrorBody, create_rule_error_mapper
from ..errors.delete_rule_error import DeleteRuleErrorBody, delete_rule_error_mapper
from ..errors.get_rules_error import GetRulesErrorBody, get_rules_error_mapper
from ..models.enums.x_amz_target_amazon_fraud_detector_rules_api import XAmzTargetAmazonFraudDetectorRulesApiOrStr
from ..models.enums.x_amz_target_delete_rule import XAmzTargetDeleteRuleOrStr
from ..models.enums.x_amz_target_get_rules import XAmzTargetGetRulesOrStr
from ..server.server import Server


class Rules:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RulesWithRawResponse(client, server, auth)

    def create_rule(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorRulesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a rule for use with the specified detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_rule(x_amz_target, request_options=request_options))

    def delete_rule(
        self, x_amz_target: XAmzTargetDeleteRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the rule. You cannot delete a rule if it is used by an ACTIVE or INACTIVE detector version. When you
        delete a rule, Amazon Fraud Detector permanently deletes that rule and the data is no longer stored in Amazon
        Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_rule(x_amz_target, request_options=request_options))

    def get_rules(
        self, x_amz_target: XAmzTargetGetRulesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Get all rules for a detector (paginated) if ruleId and ruleVersion are not specified. Gets all rules for the
        detector and the ruleId if present (paginated). Gets a specific rule if both the ruleId and the ruleVersion are
        specified. This is a paginated API. Providing null maxResults results in retrieving maximum of 100 records per
        page. If you provide maxResults the value must be between 50 and 100. To get the next page result, a provide a
        pagination token from GetRulesResult as part of your request. Null pagination token fetches the records from the
        beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_rules(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> RulesWithRawResponse:
        return self._with_raw_response


class AsyncRules:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRulesWithRawResponse(client, server, auth)

    async def create_rule(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorRulesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a rule for use with the specified detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_rule(x_amz_target, request_options=request_options))

    async def delete_rule(
        self, x_amz_target: XAmzTargetDeleteRuleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the rule. You cannot delete a rule if it is used by an ACTIVE or INACTIVE detector version. When you
        delete a rule, Amazon Fraud Detector permanently deletes that rule and the data is no longer stored in Amazon
        Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_rule(x_amz_target, request_options=request_options))

    async def get_rules(
        self, x_amz_target: XAmzTargetGetRulesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Get all rules for a detector (paginated) if ruleId and ruleVersion are not specified. Gets all rules for the
        detector and the ruleId if present (paginated). Gets a specific rule if both the ruleId and the ruleVersion are
        specified. This is a paginated API. Providing null maxResults results in retrieving maximum of 100 records per
        page. If you provide maxResults the value must be between 50 and 100. To get the next page result, a provide a
        pagination token from GetRulesResult as part of your request. Null pagination token fetches the records from the
        beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_rules(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRulesWithRawResponse:
        return self._with_raw_response


class RulesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_rule(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorRulesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateRuleErrorBody]:
        """Creates a rule for use with the specified detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateRule"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorRulesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_rule_error_mapper,
            request_options=request_options,
        )

    def delete_rule(
        self, x_amz_target: XAmzTargetDeleteRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteRuleErrorBody]:
        """Deletes the rule. You cannot delete a rule if it is used by an ACTIVE or INACTIVE detector version. When you
        delete a rule, Amazon Fraud Detector permanently deletes that rule and the data is no longer stored in Amazon
        Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRule"),
            headers=[
                param[XAmzTargetDeleteRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_rule_error_mapper,
            request_options=request_options,
        )

    def get_rules(
        self, x_amz_target: XAmzTargetGetRulesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetRulesErrorBody]:
        """Get all rules for a detector (paginated) if ruleId and ruleVersion are not specified. Gets all rules for the
        detector and the ruleId if present (paginated). Gets a specific rule if both the ruleId and the ruleVersion are
        specified. This is a paginated API. Providing null maxResults results in retrieving maximum of 100 records per
        page. If you provide maxResults the value must be between 50 and 100. To get the next page result, a provide a
        pagination token from GetRulesResult as part of your request. Null pagination token fetches the records from the
        beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRules"),
            headers=[
                param[XAmzTargetGetRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_rules_error_mapper,
            request_options=request_options,
        )


class AsyncRulesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_rule(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorRulesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateRuleErrorBody]:
        """Creates a rule for use with the specified detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateRule"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorRulesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_rule_error_mapper,
            request_options=request_options,
        )

    async def delete_rule(
        self, x_amz_target: XAmzTargetDeleteRuleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteRuleErrorBody]:
        """Deletes the rule. You cannot delete a rule if it is used by an ACTIVE or INACTIVE detector version. When you
        delete a rule, Amazon Fraud Detector permanently deletes that rule and the data is no longer stored in Amazon
        Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRule"),
            headers=[
                param[XAmzTargetDeleteRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_rule_error_mapper,
            request_options=request_options,
        )

    async def get_rules(
        self, x_amz_target: XAmzTargetGetRulesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetRulesErrorBody]:
        """Get all rules for a detector (paginated) if ruleId and ruleVersion are not specified. Gets all rules for the
        detector and the ruleId if present (paginated). Gets a specific rule if both the ruleId and the ruleVersion are
        specified. This is a paginated API. Providing null maxResults results in retrieving maximum of 100 records per
        page. If you provide maxResults the value must be between 50 and 100. To get the next page result, a provide a
        pagination token from GetRulesResult as part of your request. Null pagination token fetches the records from the
        beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRules"),
            headers=[
                param[XAmzTargetGetRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_rules_error_mapper,
            request_options=request_options,
        )
