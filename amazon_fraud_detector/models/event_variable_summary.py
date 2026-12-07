from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventVariableSummary(SdkBaseModel):
    name: Optional[str] = UNSET
    """The event variable name."""

    value: Optional[str] = UNSET
    """The value of the event variable."""

    source: Optional[str] = UNSET
    """The event variable source."""


class EventVariableSummaryDict(TypedDict):
    name: NotRequired[str]
    value: NotRequired[str]
    source: NotRequired[str]
