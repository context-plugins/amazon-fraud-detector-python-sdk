from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EventOrchestration(SdkBaseModel):
    event_bridge_enabled: bool = Field(alias="eventBridgeEnabled")
    """Specifies if event orchestration is enabled through Amazon EventBridge."""


class EventOrchestrationDict(TypedDict):
    event_bridge_enabled: bool
