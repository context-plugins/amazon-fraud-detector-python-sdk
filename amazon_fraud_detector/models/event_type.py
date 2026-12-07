from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.event_ingestion import EventIngestionOrStr
from .event_orchestration import EventOrchestration, EventOrchestrationDict
from .ingested_event_statistics import IngestedEventStatistics, IngestedEventStatisticsDict


class EventType(SdkBaseModel):
    name: Optional[str] = UNSET
    """The event type name."""

    description: Optional[str] = UNSET
    """The event type description."""

    event_variables: Optional[list[str]] = Field(default=UNSET, alias="eventVariables")
    """The event type event variables."""

    labels: Optional[list[str]] = UNSET
    """The event type labels."""

    entity_types: Optional[list[str]] = Field(default=UNSET, alias="entityTypes")
    """The event type entity types."""

    event_ingestion: Optional[EventIngestionOrStr] = Field(default=UNSET, alias="eventIngestion")
    """If Enabled, Amazon Fraud Detector stores event data when you generate a prediction and uses that data to update
    calculated variables in near real-time. Amazon Fraud Detector uses this data, known as INGESTED_EVENTS, to train
    your model and improve fraud predictions."""

    ingested_event_statistics: Optional[IngestedEventStatistics] = Field(default=UNSET, alias="ingestedEventStatistics")
    last_updated_time: Optional[str] = Field(default=UNSET, alias="lastUpdatedTime")
    """Timestamp of when the event type was last updated."""

    created_time: Optional[str] = Field(default=UNSET, alias="createdTime")
    """Timestamp of when the event type was created."""

    arn: Optional[str] = UNSET
    """The entity type ARN."""

    event_orchestration: Optional[EventOrchestration] = Field(default=UNSET, alias="eventOrchestration")


class EventTypeDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    event_variables: NotRequired[list[str]]
    labels: NotRequired[list[str]]
    entity_types: NotRequired[list[str]]
    event_ingestion: NotRequired[EventIngestionOrStr]
    ingested_event_statistics: NotRequired[IngestedEventStatisticsDict]
    last_updated_time: NotRequired[str]
    created_time: NotRequired[str]
    arn: NotRequired[str]
    event_orchestration: NotRequired[EventOrchestrationDict]
