from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .external_model import ExternalModel, ExternalModelDict


class GetExternalModelsResult(SdkBaseModel):
    external_models: Optional[list[ExternalModel]] = Field(default=UNSET, alias="externalModels")
    """Gets the Amazon SageMaker models."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next page token to be used in subsequent requests."""


class GetExternalModelsResultDict(TypedDict):
    external_models: NotRequired[list[ExternalModelDict]]
    next_token: NotRequired[str]
