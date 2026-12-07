from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_validation_metrics import DataValidationMetrics, DataValidationMetricsDict
from .training_metrics import TrainingMetrics, TrainingMetricsDict
from .variable_importance_metrics import VariableImportanceMetrics, VariableImportanceMetricsDict


class TrainingResult(SdkBaseModel):
    data_validation_metrics: Optional[DataValidationMetrics] = Field(default=UNSET, alias="dataValidationMetrics")
    training_metrics: Optional[TrainingMetrics] = Field(default=UNSET, alias="trainingMetrics")
    variable_importance_metrics: Optional[VariableImportanceMetrics] = Field(
        default=UNSET, alias="variableImportanceMetrics"
    )


class TrainingResultDict(TypedDict):
    data_validation_metrics: NotRequired[DataValidationMetricsDict]
    training_metrics: NotRequired[TrainingMetricsDict]
    variable_importance_metrics: NotRequired[VariableImportanceMetricsDict]
