from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.model_type import ModelTypeOrStr
from .tag_model import TagModel, TagModelDict


class CreateModelRequest(SdkBaseModel):
    model_id: str = Field(alias="modelId")
    """The model ID."""

    model_type: ModelTypeOrStr = Field(alias="modelType")
    """The model type."""

    description: Optional[str] = UNSET
    """The model description."""

    event_type_name: str = Field(alias="eventTypeName")
    """The name of the event type."""

    tags: Optional[list[TagModel]] = UNSET
    """A collection of key and value pairs."""


class CreateModelRequestDict(TypedDict):
    model_id: str
    model_type: ModelTypeOrStr
    description: NotRequired[str]
    event_type_name: str
    tags: NotRequired[list[TagModelDict]]
