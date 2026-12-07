from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregated_variables_importance_metrics import (
    AggregatedVariablesImportanceMetrics,
    AggregatedVariablesImportanceMetricsDict,
)
from .data_validation_metrics import DataValidationMetrics, DataValidationMetricsDict
from .training_metrics_v2 import TrainingMetricsV2, TrainingMetricsV2Dict
from .variable_importance_metrics import VariableImportanceMetrics, VariableImportanceMetricsDict


class TrainingResultV2(SdkBaseModel):
    data_validation_metrics: Optional[DataValidationMetrics] = Field(default=UNSET, alias="dataValidationMetrics")
    training_metrics_v2: Optional[TrainingMetricsV2] = Field(default=UNSET, alias="trainingMetricsV2")
    variable_importance_metrics: Optional[VariableImportanceMetrics] = Field(
        default=UNSET, alias="variableImportanceMetrics"
    )
    aggregated_variables_importance_metrics: Optional[AggregatedVariablesImportanceMetrics] = Field(
        default=UNSET, alias="aggregatedVariablesImportanceMetrics"
    )


class TrainingResultV2Dict(TypedDict):
    data_validation_metrics: NotRequired[DataValidationMetricsDict]
    training_metrics_v2: NotRequired[TrainingMetricsV2Dict]
    variable_importance_metrics: NotRequired[VariableImportanceMetricsDict]
    aggregated_variables_importance_metrics: NotRequired[AggregatedVariablesImportanceMetricsDict]
