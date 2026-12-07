from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event import Event, EventDict


class GetEventResult(SdkBaseModel):
    event: Optional[Event] = UNSET


class GetEventResultDict(TypedDict):
    event: NotRequired[EventDict]
