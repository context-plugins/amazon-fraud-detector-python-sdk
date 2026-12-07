from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .model_version_evaluation import ModelVersionEvaluation, ModelVersionEvaluationDict


class EvaluatedModelVersion(SdkBaseModel):
    model_id: Optional[str] = Field(default=UNSET, alias="modelId")
    """The model ID."""

    model_version: Optional[str] = Field(default=UNSET, alias="modelVersion")
    """The model version."""

    model_type: Optional[str] = Field(default=UNSET, alias="modelType")
    """The model type. Valid values: ONLINE_FRAUD_INSIGHTS | TRANSACTION_FRAUD_INSIGHTS"""

    evaluations: Optional[list[ModelVersionEvaluation]] = UNSET
    """Evaluations generated for the model version."""


class EvaluatedModelVersionDict(TypedDict):
    model_id: NotRequired[str]
    model_version: NotRequired[str]
    model_type: NotRequired[str]
    evaluations: NotRequired[list[ModelVersionEvaluationDict]]
