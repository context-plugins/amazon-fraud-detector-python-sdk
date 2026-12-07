from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IngestedEventStatistics(SdkBaseModel):
    number_of_events: Optional[int] = Field(default=UNSET, alias="numberOfEvents")
    """The number of stored events."""

    event_data_size_in_bytes: Optional[int] = Field(default=UNSET, alias="eventDataSizeInBytes")
    """The total size of the stored events."""

    least_recent_event: Optional[str] = Field(default=UNSET, alias="leastRecentEvent")
    """The oldest stored event."""

    most_recent_event: Optional[str] = Field(default=UNSET, alias="mostRecentEvent")
    """The newest stored event."""

    last_updated_time: Optional[str] = Field(default=UNSET, alias="lastUpdatedTime")
    """Timestamp of when the stored event was last updated."""


class IngestedEventStatisticsDict(TypedDict):
    number_of_events: NotRequired[int]
    event_data_size_in_bytes: NotRequired[int]
    least_recent_event: NotRequired[str]
    most_recent_event: NotRequired[str]
    last_updated_time: NotRequired[str]
