from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PredictionTimeRange(SdkBaseModel):
    start_time: str = Field(alias="startTime")
    """The start time of the time period for when the predictions were generated."""

    end_time: str = Field(alias="endTime")
    """The end time of the time period for when the predictions were generated."""


class PredictionTimeRangeDict(TypedDict):
    start_time: str
    end_time: str
