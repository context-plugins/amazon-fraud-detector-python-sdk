from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_prediction_summary import EventPredictionSummary, EventPredictionSummaryDict


class ListEventPredictionsResult(SdkBaseModel):
    event_prediction_summaries: Optional[list[EventPredictionSummary]] = Field(
        default=UNSET, alias="eventPredictionSummaries"
    )
    """The summary of the past predictions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Identifies the next page of results to return. Use the token to make the call again to retrieve the next page.
    Keep all other arguments unchanged. Each pagination token expires after 24 hours."""


class ListEventPredictionsResultDict(TypedDict):
    event_prediction_summaries: NotRequired[list[EventPredictionSummaryDict]]
    next_token: NotRequired[str]
