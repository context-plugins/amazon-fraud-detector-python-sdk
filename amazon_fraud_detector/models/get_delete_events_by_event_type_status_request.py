from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetDeleteEventsByEventTypeStatusRequest(SdkBaseModel):
    event_type_name: str = Field(alias="eventTypeName")
    """Name of event type for which to get the deletion status."""


class GetDeleteEventsByEventTypeStatusRequestDict(TypedDict):
    event_type_name: str
