from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tfi_metric_data_point import TfiMetricDataPoint, TfiMetricDataPointDict
from .tfi_model_performance import TfiModelPerformance, TfiModelPerformanceDict


class TfiTrainingMetricsValue(SdkBaseModel):
    metric_data_points: Optional[list[TfiMetricDataPoint]] = Field(default=UNSET, alias="metricDataPoints")
    """The model's performance metrics data points."""

    model_performance: Optional[TfiModelPerformance] = Field(default=UNSET, alias="modelPerformance")


class TfiTrainingMetricsValueDict(TypedDict):
    metric_data_points: NotRequired[list[TfiMetricDataPointDict]]
    model_performance: NotRequired[TfiModelPerformanceDict]
