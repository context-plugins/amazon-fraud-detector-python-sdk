from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventPredictionSummary(SdkBaseModel):
    event_id: Optional[str] = Field(default=UNSET, alias="eventId")
    """The event ID."""

    event_type_name: Optional[str] = Field(default=UNSET, alias="eventTypeName")
    """The event type."""

    event_timestamp: Optional[str] = Field(default=UNSET, alias="eventTimestamp")
    """The timestamp of the event."""

    prediction_timestamp: Optional[str] = Field(default=UNSET, alias="predictionTimestamp")
    """The timestamp when the prediction was generated."""

    detector_id: Optional[str] = Field(default=UNSET, alias="detectorId")
    """The detector ID."""

    detector_version_id: Optional[str] = Field(default=UNSET, alias="detectorVersionId")
    """The detector version ID."""


class EventPredictionSummaryDict(TypedDict):
    event_id: NotRequired[str]
    event_type_name: NotRequired[str]
    event_timestamp: NotRequired[str]
    prediction_timestamp: NotRequired[str]
    detector_id: NotRequired[str]
    detector_version_id: NotRequired[str]
