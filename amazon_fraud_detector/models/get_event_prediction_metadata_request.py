from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetEventPredictionMetadataRequest(SdkBaseModel):
    event_id: str = Field(alias="eventId")
    """The event ID."""

    event_type_name: str = Field(alias="eventTypeName")
    """The event type associated with the detector specified for the prediction."""

    detector_id: str = Field(alias="detectorId")
    """The detector ID."""

    detector_version_id: str = Field(alias="detectorVersionId")
    """The detector version ID."""

    prediction_timestamp: str = Field(alias="predictionTimestamp")
    """The timestamp that defines when the prediction was generated. The timestamp must be specified using ISO 8601
    standard in UTC. We recommend calling ListEventPredictions first, and using the predictionTimestamp value in the
    response to provide an accurate prediction timestamp value."""


class GetEventPredictionMetadataRequestDict(TypedDict):
    event_id: str
    event_type_name: str
    detector_id: str
    detector_version_id: str
    prediction_timestamp: str
