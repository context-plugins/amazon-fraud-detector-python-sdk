from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entity import Entity, EntityDict


class SendEventRequest(SdkBaseModel):
    event_id: str = Field(alias="eventId")
    """The event ID to upload."""

    event_type_name: str = Field(alias="eventTypeName")
    """The event type name of the event."""

    event_timestamp: str = Field(alias="eventTimestamp")
    """The timestamp that defines when the event under evaluation occurred. The timestamp must be specified using ISO
    8601 standard in UTC."""

    event_variables: dict[str, str] = Field(alias="eventVariables")
    """Names of the event type's variables you defined in Amazon Fraud Detector to represent data elements and their
    corresponding values for the event you are sending for evaluation."""

    assigned_label: Optional[str] = Field(default=UNSET, alias="assignedLabel")
    """The label to associate with the event. Required if specifying labelTimestamp."""

    label_timestamp: Optional[str] = Field(default=UNSET, alias="labelTimestamp")
    """The timestamp associated with the label. Required if specifying assignedLabel."""

    entities: list[Entity]
    """An array of entities."""


class SendEventRequestDict(TypedDict):
    event_id: str
    event_type_name: str
    event_timestamp: str
    event_variables: dict[str, str]
    assigned_label: NotRequired[str]
    label_timestamp: NotRequired[str]
    entities: list[EntityDict]
