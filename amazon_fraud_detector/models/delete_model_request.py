from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.model_type_delete_model_request import ModelTypeDeleteModelRequestOrStr


class DeleteModelRequest(SdkBaseModel):
    model_id: str = Field(alias="modelId")
    """The model ID of the model to delete."""

    model_type: ModelTypeDeleteModelRequestOrStr = Field(alias="modelType")
    """The model type of the model to delete."""


class DeleteModelRequestDict(TypedDict):
    model_id: str
    model_type: ModelTypeDeleteModelRequestOrStr
