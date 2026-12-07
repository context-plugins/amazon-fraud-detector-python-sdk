from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteEventsByEventTypeResult(SdkBaseModel):
    event_type_name: Optional[str] = Field(default=UNSET, alias="eventTypeName")
    """Name of event type for which to delete the events."""

    events_deletion_status: Optional[str] = Field(default=UNSET, alias="eventsDeletionStatus")
    """The status of the delete request."""


class DeleteEventsByEventTypeResultDict(TypedDict):
    event_type_name: NotRequired[str]
    events_deletion_status: NotRequired[str]
