from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.model_type import ModelTypeOrStr


class ModelVersion(SdkBaseModel):
    model_id: str = Field(alias="modelId")
    """The model ID."""

    model_type: ModelTypeOrStr = Field(alias="modelType")
    """The model type."""

    model_version_number: str = Field(alias="modelVersionNumber")
    """The model version number."""

    arn: Optional[str] = UNSET
    """The model version ARN."""


class ModelVersionDict(TypedDict):
    model_id: str
    model_type: ModelTypeOrStr
    model_version_number: str
    arn: NotRequired[str]
