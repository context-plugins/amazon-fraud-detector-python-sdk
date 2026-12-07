from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteEventTypeRequest(SdkBaseModel):
    name: str
    """The name of the event type to delete."""


class DeleteEventTypeRequestDict(TypedDict):
    name: str
