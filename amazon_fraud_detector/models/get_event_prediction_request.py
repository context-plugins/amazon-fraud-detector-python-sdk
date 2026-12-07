from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entity import Entity, EntityDict
from .model_endpoint_data_blob import ModelEndpointDataBlob, ModelEndpointDataBlobDict


class GetEventPredictionRequest(SdkBaseModel):
    detector_id: str = Field(alias="detectorId")
    """The detector ID."""

    detector_version_id: Optional[str] = Field(default=UNSET, alias="detectorVersionId")
    """The detector version ID."""

    event_id: str = Field(alias="eventId")
    """The unique ID used to identify the event."""

    event_type_name: str = Field(alias="eventTypeName")
    """The event type associated with the detector specified for the prediction."""

    entities: list[Entity]
    """The entity type (associated with the detector's event type) and specific entity ID representing who performed the
    event. If an entity id is not available, use "UNKNOWN."
    """

    event_timestamp: str = Field(alias="eventTimestamp")
    """Timestamp that defines when the event under evaluation occurred. The timestamp must be specified using ISO 8601
    standard in UTC."""

    event_variables: dict[str, str] = Field(alias="eventVariables")
    """Names of the event type's variables you defined in Amazon Fraud Detector to represent data elements and their
    corresponding values for the event you are sending for evaluation. You must provide at least one eventVariable To
    ensure most accurate fraud prediction and to simplify your data preparation, Amazon Fraud Detector will replace all
    missing variables or values as follows: For Amazon Fraud Detector trained models: If a null value is provided
    explicitly for a variable or if a variable is missing, model will replace the null value or the missing variable (no
    variable name in the eventVariabl"""

    external_model_endpoint_data_blobs: Optional[dict[str, ModelEndpointDataBlob]] = Field(
        default=UNSET, alias="externalModelEndpointDataBlobs"
    )
    """The Amazon SageMaker model endpoint input data blobs."""


class GetEventPredictionRequestDict(TypedDict):
    detector_id: str
    detector_version_id: NotRequired[str]
    event_id: str
    event_type_name: str
    entities: list[EntityDict]
    event_timestamp: str
    event_variables: dict[str, str]
    external_model_endpoint_data_blobs: NotRequired[dict[str, ModelEndpointDataBlobDict]]
