from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.events_deletion_status import EventsDeletionStatusOrStr


class GetDeleteEventsByEventTypeStatusResult(SdkBaseModel):
    event_type_name: Optional[str] = Field(default=UNSET, alias="eventTypeName")
    """The event type name."""

    events_deletion_status: Optional[EventsDeletionStatusOrStr] = Field(default=UNSET, alias="eventsDeletionStatus")
    """The deletion status."""


class GetDeleteEventsByEventTypeStatusResultDict(TypedDict):
    event_type_name: NotRequired[str]
    events_deletion_status: NotRequired[EventsDeletionStatusOrStr]
