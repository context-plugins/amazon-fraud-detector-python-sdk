from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.model_type import ModelTypeOrStr


class UpdateModelRequest(SdkBaseModel):
    model_id: str = Field(alias="modelId")
    """The model ID."""

    model_type: ModelTypeOrStr = Field(alias="modelType")
    """The model type."""

    description: Optional[str] = UNSET
    """The new model description."""


class UpdateModelRequestDict(TypedDict):
    model_id: str
    model_type: ModelTypeOrStr
    description: NotRequired[str]
