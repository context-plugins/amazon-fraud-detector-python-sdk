from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ati_metric_data_point import AtiMetricDataPoint, AtiMetricDataPointDict
from .ati_model_performance import AtiModelPerformance, AtiModelPerformanceDict


class AtiTrainingMetricsValue(SdkBaseModel):
    metric_data_points: Optional[list[AtiMetricDataPoint]] = Field(default=UNSET, alias="metricDataPoints")
    """The model's performance metrics data points."""

    model_performance: Optional[AtiModelPerformance] = Field(default=UNSET, alias="modelPerformance")


class AtiTrainingMetricsValueDict(TypedDict):
    metric_data_points: NotRequired[list[AtiMetricDataPointDict]]
    model_performance: NotRequired[AtiModelPerformanceDict]
