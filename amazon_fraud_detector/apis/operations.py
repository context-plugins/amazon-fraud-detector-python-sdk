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
from ..errors.get_delete_events_by_event_type_status_error import (
    GetDeleteEventsByEventTypeStatusErrorBody,
    get_delete_events_by_event_type_status_error_mapper,
)
from ..errors.get_event_prediction_metadata_error import (
    GetEventPredictionMetadataErrorBody,
    get_event_prediction_metadata_error_mapper,
)
from ..errors.get_kms_encryption_key_error import GetKmsEncryptionKeyErrorBody, get_kms_encryption_key_error_mapper
from ..errors.get_list_elements_error import GetListElementsErrorBody, get_list_elements_error_mapper
from ..errors.get_lists_metadata_error import GetListsMetadataErrorBody, get_lists_metadata_error_mapper
from ..errors.list_event_predictions_error import ListEventPredictionsErrorBody, list_event_predictions_error_mapper
from ..errors.put_kms_encryption_key_error import PutKmsEncryptionKeyErrorBody, put_kms_encryption_key_error_mapper
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..errors.update_detector_version_metadata_error import (
    UpdateDetectorVersionMetadataErrorBody,
    update_detector_version_metadata_error_mapper,
)
from ..errors.update_detector_version_status_error import (
    UpdateDetectorVersionStatusErrorBody,
    update_detector_version_status_error_mapper,
)
from ..errors.update_event_label_error import UpdateEventLabelErrorBody, update_event_label_error_mapper
from ..errors.update_model_version_status_error import (
    UpdateModelVersionStatusErrorBody,
    update_model_version_status_error_mapper,
)
from ..errors.update_rule_metadata_error import UpdateRuleMetadataErrorBody, update_rule_metadata_error_mapper
from ..errors.update_rule_version_error import UpdateRuleVersionErrorBody, update_rule_version_error_mapper
from ..models.enums.x_amz_target_amazon_fraud_detector_operations_api import (
    XAmzTargetAmazonFraudDetectorOperationsApiOrStr,
)
from ..models.enums.x_amz_target_get_event_prediction_metadata import XAmzTargetGetEventPredictionMetadataOrStr
from ..models.enums.x_amz_target_get_kms_encryption_key import XAmzTargetGetKmsEncryptionKeyOrStr
from ..models.enums.x_amz_target_get_list_elements import XAmzTargetGetListElementsOrStr
from ..models.enums.x_amz_target_get_lists_metadata import XAmzTargetGetListsMetadataOrStr
from ..models.enums.x_amz_target_list_event_predictions import XAmzTargetListEventPredictionsOrStr
from ..models.enums.x_amz_target_put_kms_encryption_key import XAmzTargetPutKmsEncryptionKeyOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..models.enums.x_amz_target_update_detector_version_metadata import XAmzTargetUpdateDetectorVersionMetadataOrStr
from ..models.enums.x_amz_target_update_detector_version_status import XAmzTargetUpdateDetectorVersionStatusOrStr
from ..models.enums.x_amz_target_update_event_label import XAmzTargetUpdateEventLabelOrStr
from ..models.enums.x_amz_target_update_model_version_status import XAmzTargetUpdateModelVersionStatusOrStr
from ..models.enums.x_amz_target_update_rule_metadata import XAmzTargetUpdateRuleMetadataOrStr
from ..models.enums.x_amz_target_update_rule_version import XAmzTargetUpdateRuleVersionOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def get_delete_events_by_event_type_status(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the status of a DeleteEventsByEventType action.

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
            self._with_raw_response.get_delete_events_by_event_type_status(
                x_amz_target, request_options=request_options
            ),
        )

    def get_event_prediction_metadata(
        self,
        x_amz_target: XAmzTargetGetEventPredictionMetadataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets details of the past fraud predictions for the specified event ID, event type, detector ID, and detector
        version ID that was generated in the specified time period.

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
            self._with_raw_response.get_event_prediction_metadata(x_amz_target, request_options=request_options)
        )

    def get_kms_encryption_key(
        self, x_amz_target: XAmzTargetGetKmsEncryptionKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets the encryption key if a KMS key has been specified to be used to encrypt content in Amazon Fraud
        Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_kms_encryption_key(x_amz_target, request_options=request_options))

    def get_list_elements(
        self, x_amz_target: XAmzTargetGetListElementsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets all the elements in the specified list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_list_elements(x_amz_target, request_options=request_options))

    def get_lists_metadata(
        self, x_amz_target: XAmzTargetGetListsMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets the metadata of either all the lists under the account or the specified list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_lists_metadata(x_amz_target, request_options=request_options))

    def list_event_predictions(
        self, x_amz_target: XAmzTargetListEventPredictionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets a list of past predictions. The list can be filtered by detector ID, detector version ID, event ID,
        event type, or by specifying a time period. If filter is not specified, the most recent prediction is returned.
        For example, the following filter lists all past predictions for xyz event type - { "eventType":{ "value": "xyz"
        }” } This is a paginated API. If you provide a null maxResults, this action will retrieve a maximum of 10
        records per page. If you provide a maxResults, the value must be between 50 and 100. To get the next page
        results, provide the nextToken from the response as part of your request. A null nextToken fetches the records
        from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_event_predictions(x_amz_target, request_options=request_options))

    def put_kms_encryption_key(
        self, x_amz_target: XAmzTargetPutKmsEncryptionKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Specifies the KMS key to be used to encrypt content in Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_kms_encryption_key(x_amz_target, request_options=request_options))

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Assigns tags to a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes tags from a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    def update_detector_version_metadata(
        self,
        x_amz_target: XAmzTargetUpdateDetectorVersionMetadataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the detector version's description. You can update the metadata for any detector version (DRAFT,
        ACTIVE, or INACTIVE).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_detector_version_metadata(x_amz_target, request_options=request_options)
        )

    def update_detector_version_status(
        self,
        x_amz_target: XAmzTargetUpdateDetectorVersionStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the detector version’s status. You can perform the following promotions or demotions using
        UpdateDetectorVersionStatus: DRAFT to ACTIVE, ACTIVE to INACTIVE, and INACTIVE to ACTIVE.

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
            self._with_raw_response.update_detector_version_status(x_amz_target, request_options=request_options)
        )

    def update_event_label(
        self, x_amz_target: XAmzTargetUpdateEventLabelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the specified event with a new label.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_event_label(x_amz_target, request_options=request_options))

    def update_model_version_status(
        self,
        x_amz_target: XAmzTargetUpdateModelVersionStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the status of a model version. You can perform the following status updates: Change the
        TRAINING_IN_PROGRESS status to TRAINING_CANCELLED. Change the TRAINING_COMPLETE status to ACTIVE. Change ACTIVE
        to INACTIVE.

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
            self._with_raw_response.update_model_version_status(x_amz_target, request_options=request_options)
        )

    def update_rule_metadata(
        self, x_amz_target: XAmzTargetUpdateRuleMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a rule's metadata. The description attribute can be updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_rule_metadata(x_amz_target, request_options=request_options))

    def update_rule_version(
        self, x_amz_target: XAmzTargetUpdateRuleVersionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a rule version resulting in a new rule version. Updates a rule version resulting in a new rule
        version (version 1, 2, 3 ...).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_rule_version(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def get_delete_events_by_event_type_status(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the status of a DeleteEventsByEventType action.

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
            await self._with_raw_response.get_delete_events_by_event_type_status(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_event_prediction_metadata(
        self,
        x_amz_target: XAmzTargetGetEventPredictionMetadataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets details of the past fraud predictions for the specified event ID, event type, detector ID, and detector
        version ID that was generated in the specified time period.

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
            await self._with_raw_response.get_event_prediction_metadata(x_amz_target, request_options=request_options)
        )

    async def get_kms_encryption_key(
        self,
        x_amz_target: XAmzTargetGetKmsEncryptionKeyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the encryption key if a KMS key has been specified to be used to encrypt content in Amazon Fraud
        Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_kms_encryption_key(x_amz_target, request_options=request_options)
        )

    async def get_list_elements(
        self, x_amz_target: XAmzTargetGetListElementsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets all the elements in the specified list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_list_elements(x_amz_target, request_options=request_options))

    async def get_lists_metadata(
        self, x_amz_target: XAmzTargetGetListsMetadataOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets the metadata of either all the lists under the account or the specified list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_lists_metadata(x_amz_target, request_options=request_options))

    async def list_event_predictions(
        self,
        x_amz_target: XAmzTargetListEventPredictionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets a list of past predictions. The list can be filtered by detector ID, detector version ID, event ID,
        event type, or by specifying a time period. If filter is not specified, the most recent prediction is returned.
        For example, the following filter lists all past predictions for xyz event type - { "eventType":{ "value": "xyz"
        }” } This is a paginated API. If you provide a null maxResults, this action will retrieve a maximum of 10
        records per page. If you provide a maxResults, the value must be between 50 and 100. To get the next page
        results, provide the nextToken from the response as part of your request. A null nextToken fetches the records
        from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_event_predictions(x_amz_target, request_options=request_options)
        )

    async def put_kms_encryption_key(
        self,
        x_amz_target: XAmzTargetPutKmsEncryptionKeyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Specifies the KMS key to be used to encrypt content in Amazon Fraud Detector.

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
            await self._with_raw_response.put_kms_encryption_key(x_amz_target, request_options=request_options)
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Assigns tags to a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes tags from a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ThrottlingException ValidationException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    async def update_detector_version_metadata(
        self,
        x_amz_target: XAmzTargetUpdateDetectorVersionMetadataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the detector version's description. You can update the metadata for any detector version (DRAFT,
        ACTIVE, or INACTIVE).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_detector_version_metadata(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_detector_version_status(
        self,
        x_amz_target: XAmzTargetUpdateDetectorVersionStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the detector version’s status. You can perform the following promotions or demotions using
        UpdateDetectorVersionStatus: DRAFT to ACTIVE, ACTIVE to INACTIVE, and INACTIVE to ACTIVE.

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
            await self._with_raw_response.update_detector_version_status(x_amz_target, request_options=request_options)
        )

    async def update_event_label(
        self, x_amz_target: XAmzTargetUpdateEventLabelOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the specified event with a new label.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_event_label(x_amz_target, request_options=request_options))

    async def update_model_version_status(
        self,
        x_amz_target: XAmzTargetUpdateModelVersionStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the status of a model version. You can perform the following status updates: Change the
        TRAINING_IN_PROGRESS status to TRAINING_CANCELLED. Change the TRAINING_COMPLETE status to ACTIVE. Change ACTIVE
        to INACTIVE.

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
            await self._with_raw_response.update_model_version_status(x_amz_target, request_options=request_options)
        )

    async def update_rule_metadata(
        self,
        x_amz_target: XAmzTargetUpdateRuleMetadataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a rule's metadata. The description attribute can be updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_rule_metadata(x_amz_target, request_options=request_options))

    async def update_rule_version(
        self,
        x_amz_target: XAmzTargetUpdateRuleVersionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a rule version resulting in a new rule version. Updates a rule version resulting in a new rule
        version (version 1, 2, 3 ...).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_rule_version(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_delete_events_by_event_type_status(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDeleteEventsByEventTypeStatusErrorBody]:
        """Retrieves the status of a DeleteEventsByEventType action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDeleteEventsByEventTypeStatus"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_delete_events_by_event_type_status_error_mapper,
            request_options=request_options,
        )

    def get_event_prediction_metadata(
        self,
        x_amz_target: XAmzTargetGetEventPredictionMetadataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEventPredictionMetadataErrorBody]:
        """Gets details of the past fraud predictions for the specified event ID, event type, detector ID, and detector
        version ID that was generated in the specified time period.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetEventPredictionMetadata"),
            headers=[
                param[XAmzTargetGetEventPredictionMetadataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_event_prediction_metadata_error_mapper,
            request_options=request_options,
        )

    def get_kms_encryption_key(
        self, x_amz_target: XAmzTargetGetKmsEncryptionKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetKmsEncryptionKeyErrorBody]:
        """Gets the encryption key if a KMS key has been specified to be used to encrypt content in Amazon Fraud
        Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetKMSEncryptionKey"),
            headers=[
                param[XAmzTargetGetKmsEncryptionKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_kms_encryption_key_error_mapper,
            request_options=request_options,
        )

    def get_list_elements(
        self, x_amz_target: XAmzTargetGetListElementsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetListElementsErrorBody]:
        """Gets all the elements in the specified list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetListElements"),
            headers=[
                param[XAmzTargetGetListElementsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_list_elements_error_mapper,
            request_options=request_options,
        )

    def get_lists_metadata(
        self, x_amz_target: XAmzTargetGetListsMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetListsMetadataErrorBody]:
        """Gets the metadata of either all the lists under the account or the specified list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetListsMetadata"),
            headers=[
                param[XAmzTargetGetListsMetadataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_lists_metadata_error_mapper,
            request_options=request_options,
        )

    def list_event_predictions(
        self, x_amz_target: XAmzTargetListEventPredictionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListEventPredictionsErrorBody]:
        """Gets a list of past predictions. The list can be filtered by detector ID, detector version ID, event ID,
        event type, or by specifying a time period. If filter is not specified, the most recent prediction is returned.
        For example, the following filter lists all past predictions for xyz event type - { "eventType":{ "value": "xyz"
        }” } This is a paginated API. If you provide a null maxResults, this action will retrieve a maximum of 10
        records per page. If you provide a maxResults, the value must be between 50 and 100. To get the next page
        results, provide the nextToken from the response as part of your request. A null nextToken fetches the records
        from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListEventPredictions"),
            headers=[
                param[XAmzTargetListEventPredictionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_event_predictions_error_mapper,
            request_options=request_options,
        )

    def put_kms_encryption_key(
        self, x_amz_target: XAmzTargetPutKmsEncryptionKeyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutKmsEncryptionKeyErrorBody]:
        """Specifies the KMS key to be used to encrypt content in Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutKMSEncryptionKey"),
            headers=[
                param[XAmzTargetPutKmsEncryptionKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_kms_encryption_key_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Assigns tags to a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes tags from a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def update_detector_version_metadata(
        self,
        x_amz_target: XAmzTargetUpdateDetectorVersionMetadataOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateDetectorVersionMetadataErrorBody]:
        """Updates the detector version's description. You can update the metadata for any detector version (DRAFT,
        ACTIVE, or INACTIVE).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDetectorVersionMetadata"),
            headers=[
                param[XAmzTargetUpdateDetectorVersionMetadataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_detector_version_metadata_error_mapper,
            request_options=request_options,
        )

    def update_detector_version_status(
        self,
        x_amz_target: XAmzTargetUpdateDetectorVersionStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateDetectorVersionStatusErrorBody]:
        """Updates the detector version’s status. You can perform the following promotions or demotions using
        UpdateDetectorVersionStatus: DRAFT to ACTIVE, ACTIVE to INACTIVE, and INACTIVE to ACTIVE.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDetectorVersionStatus"),
            headers=[
                param[XAmzTargetUpdateDetectorVersionStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_detector_version_status_error_mapper,
            request_options=request_options,
        )

    def update_event_label(
        self, x_amz_target: XAmzTargetUpdateEventLabelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateEventLabelErrorBody]:
        """Updates the specified event with a new label.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateEventLabel"),
            headers=[
                param[XAmzTargetUpdateEventLabelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_event_label_error_mapper,
            request_options=request_options,
        )

    def update_model_version_status(
        self,
        x_amz_target: XAmzTargetUpdateModelVersionStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateModelVersionStatusErrorBody]:
        """Updates the status of a model version. You can perform the following status updates: Change the
        TRAINING_IN_PROGRESS status to TRAINING_CANCELLED. Change the TRAINING_COMPLETE status to ACTIVE. Change ACTIVE
        to INACTIVE.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateModelVersionStatus"),
            headers=[
                param[XAmzTargetUpdateModelVersionStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_model_version_status_error_mapper,
            request_options=request_options,
        )

    def update_rule_metadata(
        self, x_amz_target: XAmzTargetUpdateRuleMetadataOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateRuleMetadataErrorBody]:
        """Updates a rule's metadata. The description attribute can be updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateRuleMetadata"),
            headers=[
                param[XAmzTargetUpdateRuleMetadataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_rule_metadata_error_mapper,
            request_options=request_options,
        )

    def update_rule_version(
        self, x_amz_target: XAmzTargetUpdateRuleVersionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateRuleVersionErrorBody]:
        """Updates a rule version resulting in a new rule version. Updates a rule version resulting in a new rule
        version (version 1, 2, 3 ...).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateRuleVersion"),
            headers=[
                param[XAmzTargetUpdateRuleVersionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_rule_version_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_delete_events_by_event_type_status(
        self,
        x_amz_target: XAmzTargetAmazonFraudDetectorOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDeleteEventsByEventTypeStatusErrorBody]:
        """Retrieves the status of a DeleteEventsByEventType action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDeleteEventsByEventTypeStatus"),
            headers=[
                param[XAmzTargetAmazonFraudDetectorOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_delete_events_by_event_type_status_error_mapper,
            request_options=request_options,
        )

    async def get_event_prediction_metadata(
        self,
        x_amz_target: XAmzTargetGetEventPredictionMetadataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetEventPredictionMetadataErrorBody]:
        """Gets details of the past fraud predictions for the specified event ID, event type, detector ID, and detector
        version ID that was generated in the specified time period.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetEventPredictionMetadata"),
            headers=[
                param[XAmzTargetGetEventPredictionMetadataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_event_prediction_metadata_error_mapper,
            request_options=request_options,
        )

    async def get_kms_encryption_key(
        self,
        x_amz_target: XAmzTargetGetKmsEncryptionKeyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetKmsEncryptionKeyErrorBody]:
        """Gets the encryption key if a KMS key has been specified to be used to encrypt content in Amazon Fraud
        Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetKMSEncryptionKey"),
            headers=[
                param[XAmzTargetGetKmsEncryptionKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_kms_encryption_key_error_mapper,
            request_options=request_options,
        )

    async def get_list_elements(
        self, x_amz_target: XAmzTargetGetListElementsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetListElementsErrorBody]:
        """Gets all the elements in the specified list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetListElements"),
            headers=[
                param[XAmzTargetGetListElementsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_list_elements_error_mapper,
            request_options=request_options,
        )

    async def get_lists_metadata(
        self, x_amz_target: XAmzTargetGetListsMetadataOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetListsMetadataErrorBody]:
        """Gets the metadata of either all the lists under the account or the specified list.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetListsMetadata"),
            headers=[
                param[XAmzTargetGetListsMetadataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_lists_metadata_error_mapper,
            request_options=request_options,
        )

    async def list_event_predictions(
        self,
        x_amz_target: XAmzTargetListEventPredictionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListEventPredictionsErrorBody]:
        """Gets a list of past predictions. The list can be filtered by detector ID, detector version ID, event ID,
        event type, or by specifying a time period. If filter is not specified, the most recent prediction is returned.
        For example, the following filter lists all past predictions for xyz event type - { "eventType":{ "value": "xyz"
        }” } This is a paginated API. If you provide a null maxResults, this action will retrieve a maximum of 10
        records per page. If you provide a maxResults, the value must be between 50 and 100. To get the next page
        results, provide the nextToken from the response as part of your request. A null nextToken fetches the records
        from the beginning.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListEventPredictions"),
            headers=[
                param[XAmzTargetListEventPredictionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_event_predictions_error_mapper,
            request_options=request_options,
        )

    async def put_kms_encryption_key(
        self,
        x_amz_target: XAmzTargetPutKmsEncryptionKeyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutKmsEncryptionKeyErrorBody]:
        """Specifies the KMS key to be used to encrypt content in Amazon Fraud Detector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutKMSEncryptionKey"),
            headers=[
                param[XAmzTargetPutKmsEncryptionKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_kms_encryption_key_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Assigns tags to a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes tags from a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def update_detector_version_metadata(
        self,
        x_amz_target: XAmzTargetUpdateDetectorVersionMetadataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateDetectorVersionMetadataErrorBody]:
        """Updates the detector version's description. You can update the metadata for any detector version (DRAFT,
        ACTIVE, or INACTIVE).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDetectorVersionMetadata"),
            headers=[
                param[XAmzTargetUpdateDetectorVersionMetadataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_detector_version_metadata_error_mapper,
            request_options=request_options,
        )

    async def update_detector_version_status(
        self,
        x_amz_target: XAmzTargetUpdateDetectorVersionStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateDetectorVersionStatusErrorBody]:
        """Updates the detector version’s status. You can perform the following promotions or demotions using
        UpdateDetectorVersionStatus: DRAFT to ACTIVE, ACTIVE to INACTIVE, and INACTIVE to ACTIVE.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDetectorVersionStatus"),
            headers=[
                param[XAmzTargetUpdateDetectorVersionStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_detector_version_status_error_mapper,
            request_options=request_options,
        )

    async def update_event_label(
        self, x_amz_target: XAmzTargetUpdateEventLabelOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateEventLabelErrorBody]:
        """Updates the specified event with a new label.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateEventLabel"),
            headers=[
                param[XAmzTargetUpdateEventLabelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_event_label_error_mapper,
            request_options=request_options,
        )

    async def update_model_version_status(
        self,
        x_amz_target: XAmzTargetUpdateModelVersionStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateModelVersionStatusErrorBody]:
        """Updates the status of a model version. You can perform the following status updates: Change the
        TRAINING_IN_PROGRESS status to TRAINING_CANCELLED. Change the TRAINING_COMPLETE status to ACTIVE. Change ACTIVE
        to INACTIVE.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateModelVersionStatus"),
            headers=[
                param[XAmzTargetUpdateModelVersionStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_model_version_status_error_mapper,
            request_options=request_options,
        )

    async def update_rule_metadata(
        self,
        x_amz_target: XAmzTargetUpdateRuleMetadataOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateRuleMetadataErrorBody]:
        """Updates a rule's metadata. The description attribute can be updated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateRuleMetadata"),
            headers=[
                param[XAmzTargetUpdateRuleMetadataOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_rule_metadata_error_mapper,
            request_options=request_options,
        )

    async def update_rule_version(
        self,
        x_amz_target: XAmzTargetUpdateRuleVersionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateRuleVersionErrorBody]:
        """Updates a rule version resulting in a new rule version. Updates a rule version resulting in a new rule
        version (version 1, 2, 3 ...).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateRuleVersion"),
            headers=[
                param[XAmzTargetUpdateRuleVersionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_rule_version_error_mapper,
            request_options=request_options,
        )
