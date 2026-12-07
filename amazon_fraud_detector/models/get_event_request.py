from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetEventRequest(SdkBaseModel):
    event_id: str = Field(alias="eventId")
    """The ID of the event to retrieve."""

    event_type_name: str = Field(alias="eventTypeName")
    """The event type of the event to retrieve."""


class GetEventRequestDict(TypedDict):
    event_id: str
    event_type_name: str
