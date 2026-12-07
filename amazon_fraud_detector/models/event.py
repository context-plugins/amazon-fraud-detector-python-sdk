from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entity import Entity, EntityDict


class Event(SdkBaseModel):
    event_id: Optional[str] = Field(default=UNSET, alias="eventId")
    """The event ID."""

    event_type_name: Optional[str] = Field(default=UNSET, alias="eventTypeName")
    """The event type."""

    event_timestamp: Optional[str] = Field(default=UNSET, alias="eventTimestamp")
    """The timestamp that defines when the event under evaluation occurred. The timestamp must be specified using ISO
    8601 standard in UTC."""

    event_variables: Optional[dict[str, str]] = Field(default=UNSET, alias="eventVariables")
    """Names of the event type's variables you defined in Amazon Fraud Detector to represent data elements and their
    corresponding values for the event you are sending for evaluation."""

    current_label: Optional[str] = Field(default=UNSET, alias="currentLabel")
    """The label associated with the event."""

    label_timestamp: Optional[str] = Field(default=UNSET, alias="labelTimestamp")
    """The timestamp associated with the label to update. The timestamp must be specified using ISO 8601 standard in
    UTC."""

    entities: Optional[list[Entity]] = UNSET
    """The event entities."""


class EventDict(TypedDict):
    event_id: NotRequired[str]
    event_type_name: NotRequired[str]
    event_timestamp: NotRequired[str]
    event_variables: NotRequired[dict[str, str]]
    current_label: NotRequired[str]
    label_timestamp: NotRequired[str]
    entities: NotRequired[list[EntityDict]]
