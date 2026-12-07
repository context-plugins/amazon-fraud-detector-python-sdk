from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class PutDetectorRequest(SdkBaseModel):
    detector_id: str = Field(alias="detectorId")
    """The detector ID."""

    description: Optional[str] = UNSET
    """The description of the detector."""

    event_type_name: str = Field(alias="eventTypeName")
    """The name of the event type."""

    tags: Optional[list[TagModel]] = UNSET
    """A collection of key and value pairs."""


class PutDetectorRequestDict(TypedDict):
    detector_id: str
    description: NotRequired[str]
    event_type_name: str
    tags: NotRequired[list[TagModelDict]]
