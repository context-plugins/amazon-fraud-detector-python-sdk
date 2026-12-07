from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteEventsByEventTypeRequest(SdkBaseModel):
    event_type_name: str = Field(alias="eventTypeName")
    """The name of the event type."""


class DeleteEventsByEventTypeRequestDict(TypedDict):
    event_type_name: str
