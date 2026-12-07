from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_type import EventType, EventTypeDict


class GetEventTypesResult(SdkBaseModel):
    event_types: Optional[list[EventType]] = Field(default=UNSET, alias="eventTypes")
    """An array of event types."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next page token."""


class GetEventTypesResultDict(TypedDict):
    event_types: NotRequired[list[EventTypeDict]]
    next_token: NotRequired[str]
