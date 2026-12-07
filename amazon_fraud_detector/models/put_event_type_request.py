from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.event_ingestion_put_event_type_request import EventIngestionPutEventTypeRequestOrStr
from .event_orchestration import EventOrchestration, EventOrchestrationDict
from .tag_model import TagModel, TagModelDict


class PutEventTypeRequest(SdkBaseModel):
    name: str
    """The name."""

    description: Optional[str] = UNSET
    """The description of the event type."""

    event_variables: list[str] = Field(alias="eventVariables")
    """The event type variables."""

    labels: Optional[list[str]] = UNSET
    """The event type labels."""

    entity_types: list[str] = Field(alias="entityTypes")
    """The entity type for the event type. Example entity types: customer, merchant, account."""

    event_ingestion: Optional[EventIngestionPutEventTypeRequestOrStr] = Field(default=UNSET, alias="eventIngestion")
    """Specifies if ingestion is enabled or disabled."""

    tags: Optional[list[TagModel]] = UNSET
    """A collection of key and value pairs."""

    event_orchestration: Optional[EventOrchestration] = Field(default=UNSET, alias="eventOrchestration")


class PutEventTypeRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    event_variables: list[str]
    labels: NotRequired[list[str]]
    entity_types: list[str]
    event_ingestion: NotRequired[EventIngestionPutEventTypeRequestOrStr]
    tags: NotRequired[list[TagModelDict]]
    event_orchestration: NotRequired[EventOrchestrationDict]
