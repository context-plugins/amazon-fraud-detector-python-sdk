from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .model_version import ModelVersion, ModelVersionDict


class ModelScores(SdkBaseModel):
    model_version: Optional[ModelVersion] = Field(default=UNSET, alias="modelVersion")
    scores: Optional[dict[str, float]] = UNSET
    """The model's fraud prediction scores."""


class ModelScoresDict(TypedDict):
    model_version: NotRequired[ModelVersionDict]
    scores: NotRequired[dict[str, float]]
