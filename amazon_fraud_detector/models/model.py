from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.model_type import ModelTypeOrStr


class Model(SdkBaseModel):
    model_id: Optional[str] = Field(default=UNSET, alias="modelId")
    """The model ID."""

    model_type: Optional[ModelTypeOrStr] = Field(default=UNSET, alias="modelType")
    """The model type."""

    description: Optional[str] = UNSET
    """The model description."""

    event_type_name: Optional[str] = Field(default=UNSET, alias="eventTypeName")
    """The name of the event type."""

    created_time: Optional[str] = Field(default=UNSET, alias="createdTime")
    """Timestamp of when the model was created."""

    last_updated_time: Optional[str] = Field(default=UNSET, alias="lastUpdatedTime")
    """Timestamp of last time the model was updated."""

    arn: Optional[str] = UNSET
    """The ARN of the model."""


class ModelDict(TypedDict):
    model_id: NotRequired[str]
    model_type: NotRequired[ModelTypeOrStr]
    description: NotRequired[str]
    event_type_name: NotRequired[str]
    created_time: NotRequired[str]
    last_updated_time: NotRequired[str]
    arn: NotRequired[str]
