from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.model_type_delete_model_version_request import ModelTypeDeleteModelVersionRequestOrStr


class DeleteModelVersionRequest(SdkBaseModel):
    model_id: str = Field(alias="modelId")
    """The model ID of the model version to delete."""

    model_type: ModelTypeDeleteModelVersionRequestOrStr = Field(alias="modelType")
    """The model type of the model version to delete."""

    model_version_number: str = Field(alias="modelVersionNumber")
    """The model version number of the model version to delete."""


class DeleteModelVersionRequestDict(TypedDict):
    model_id: str
    model_type: ModelTypeDeleteModelVersionRequestOrStr
    model_version_number: str
