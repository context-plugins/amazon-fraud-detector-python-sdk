from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.model_type import ModelTypeOrStr


class UpdateModelVersionResult(SdkBaseModel):
    model_id: Optional[str] = Field(default=UNSET, alias="modelId")
    """The model ID."""

    model_type: Optional[ModelTypeOrStr] = Field(default=UNSET, alias="modelType")
    """The model type."""

    model_version_number: Optional[str] = Field(default=UNSET, alias="modelVersionNumber")
    """The model version number of the model version updated."""

    status: Optional[str] = UNSET
    """The status of the updated model version."""


class UpdateModelVersionResultDict(TypedDict):
    model_id: NotRequired[str]
    model_type: NotRequired[ModelTypeOrStr]
    model_version_number: NotRequired[str]
    status: NotRequired[str]
