from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IngestedEventsTimeWindow(SdkBaseModel):
    start_time: str = Field(alias="startTime")
    """Timestamp of the first ingensted event."""

    end_time: str = Field(alias="endTime")
    """Timestamp of the final ingested event."""


class IngestedEventsTimeWindowDict(TypedDict):
    start_time: str
    end_time: str
