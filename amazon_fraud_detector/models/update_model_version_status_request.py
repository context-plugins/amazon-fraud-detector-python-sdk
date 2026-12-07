from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.model_type import ModelTypeOrStr
from .enums.status_update_model_version_status_request import StatusUpdateModelVersionStatusRequestOrStr


class UpdateModelVersionStatusRequest(SdkBaseModel):
    model_id: str = Field(alias="modelId")
    """The model ID of the model version to update."""

    model_type: ModelTypeOrStr = Field(alias="modelType")
    """The model type."""

    model_version_number: str = Field(alias="modelVersionNumber")
    """The model version number."""

    status: StatusUpdateModelVersionStatusRequestOrStr
    """The model version status."""


class UpdateModelVersionStatusRequestDict(TypedDict):
    model_id: str
    model_type: ModelTypeOrStr
    model_version_number: str
    status: StatusUpdateModelVersionStatusRequestOrStr
