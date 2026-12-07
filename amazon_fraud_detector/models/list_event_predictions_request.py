from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter_condition import FilterCondition, FilterConditionDict
from .prediction_time_range import PredictionTimeRange, PredictionTimeRangeDict


class ListEventPredictionsRequest(SdkBaseModel):
    event_id: Optional[FilterCondition] = Field(default=UNSET, alias="eventId")
    event_type: Optional[FilterCondition] = Field(default=UNSET, alias="eventType")
    detector_id: Optional[FilterCondition] = Field(default=UNSET, alias="detectorId")
    detector_version_id: Optional[FilterCondition] = Field(default=UNSET, alias="detectorVersionId")
    prediction_time_range: Optional[PredictionTimeRange] = Field(default=UNSET, alias="predictionTimeRange")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Identifies the next page of results to return. Use the token to make the call again to retrieve the next page.
    Keep all other arguments unchanged. Each pagination token expires after 24 hours."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of predictions to return for the request."""


class ListEventPredictionsRequestDict(TypedDict):
    event_id: NotRequired[FilterConditionDict]
    event_type: NotRequired[FilterConditionDict]
    detector_id: NotRequired[FilterConditionDict]
    detector_version_id: NotRequired[FilterConditionDict]
    prediction_time_range: NotRequired[PredictionTimeRangeDict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
