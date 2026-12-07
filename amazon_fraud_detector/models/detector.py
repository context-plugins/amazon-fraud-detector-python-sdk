from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Detector(SdkBaseModel):
    detector_id: Optional[str] = Field(default=UNSET, alias="detectorId")
    """The detector ID."""

    description: Optional[str] = UNSET
    """The detector description."""

    event_type_name: Optional[str] = Field(default=UNSET, alias="eventTypeName")
    """The name of the event type."""

    last_updated_time: Optional[str] = Field(default=UNSET, alias="lastUpdatedTime")
    """Timestamp of when the detector was last updated."""

    created_time: Optional[str] = Field(default=UNSET, alias="createdTime")
    """Timestamp of when the detector was created."""

    arn: Optional[str] = UNSET
    """The detector ARN."""


class DetectorDict(TypedDict):
    detector_id: NotRequired[str]
    description: NotRequired[str]
    event_type_name: NotRequired[str]
    last_updated_time: NotRequired[str]
    created_time: NotRequired[str]
    arn: NotRequired[str]
