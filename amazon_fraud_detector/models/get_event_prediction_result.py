from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .external_model_outputs import ExternalModelOutputs, ExternalModelOutputsDict
from .model_scores import ModelScores, ModelScoresDict
from .rule_result import RuleResult, RuleResultDict


class GetEventPredictionResult(SdkBaseModel):
    model_scores: Optional[list[ModelScores]] = Field(default=UNSET, alias="modelScores")
    """The model scores. Amazon Fraud Detector generates model scores between 0 and 1000, where 0 is low fraud risk and
    1000 is high fraud risk. Model scores are directly related to the false positive rate (FPR). For example, a score of
    600 corresponds to an estimated 10% false positive rate whereas a score of 900 corresponds to an estimated 2% false
    positive rate."""

    rule_results: Optional[list[RuleResult]] = Field(default=UNSET, alias="ruleResults")
    """The results from the rules."""

    external_model_outputs: Optional[list[ExternalModelOutputs]] = Field(default=UNSET, alias="externalModelOutputs")
    """The model scores for Amazon SageMaker models."""


class GetEventPredictionResultDict(TypedDict):
    model_scores: NotRequired[list[ModelScoresDict]]
    rule_results: NotRequired[list[RuleResultDict]]
    external_model_outputs: NotRequired[list[ExternalModelOutputsDict]]
