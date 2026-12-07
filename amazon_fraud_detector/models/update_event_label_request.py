from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateEventLabelRequest(SdkBaseModel):
    event_id: str = Field(alias="eventId")
    """The ID of the event associated with the label to update."""

    event_type_name: str = Field(alias="eventTypeName")
    """The event type of the event associated with the label to update."""

    assigned_label: str = Field(alias="assignedLabel")
    """The new label to assign to the event."""

    label_timestamp: str = Field(alias="labelTimestamp")
    """The timestamp associated with the label. The timestamp must be specified using ISO 8601 standard in UTC."""


class UpdateEventLabelRequestDict(TypedDict):
    event_id: str
    event_type_name: str
    assigned_label: str
    label_timestamp: str
