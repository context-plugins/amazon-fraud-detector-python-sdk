from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.model_type import ModelTypeOrStr


class GetModelVersionRequest(SdkBaseModel):
    model_id: str = Field(alias="modelId")
    """The model ID."""

    model_type: ModelTypeOrStr = Field(alias="modelType")
    """The model type."""

    model_version_number: str = Field(alias="modelVersionNumber")
    """The model version number."""


class GetModelVersionRequestDict(TypedDict):
    model_id: str
    model_type: ModelTypeOrStr
    model_version_number: str
