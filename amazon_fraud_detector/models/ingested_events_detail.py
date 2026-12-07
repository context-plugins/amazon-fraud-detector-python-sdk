from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .ingested_events_time_window import IngestedEventsTimeWindow, IngestedEventsTimeWindowDict


class IngestedEventsDetail(SdkBaseModel):
    ingested_events_time_window: IngestedEventsTimeWindow = Field(alias="ingestedEventsTimeWindow")


class IngestedEventsDetailDict(TypedDict):
    ingested_events_time_window: IngestedEventsTimeWindowDict
