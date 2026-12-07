from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .prediction_explanations import PredictionExplanations, PredictionExplanationsDict


class ModelVersionEvaluation(SdkBaseModel):
    output_variable_name: Optional[str] = Field(default=UNSET, alias="outputVariableName")
    """The output variable name."""

    evaluation_score: Optional[str] = Field(default=UNSET, alias="evaluationScore")
    """The evaluation score generated for the model version."""

    prediction_explanations: Optional[PredictionExplanations] = Field(default=UNSET, alias="predictionExplanations")


class ModelVersionEvaluationDict(TypedDict):
    output_variable_name: NotRequired[str]
    evaluation_score: NotRequired[str]
    prediction_explanations: NotRequired[PredictionExplanationsDict]
