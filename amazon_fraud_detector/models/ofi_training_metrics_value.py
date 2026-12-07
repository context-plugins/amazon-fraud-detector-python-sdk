from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ofi_metric_data_point import OfiMetricDataPoint, OfiMetricDataPointDict
from .ofi_model_performance import OfiModelPerformance, OfiModelPerformanceDict


class OfiTrainingMetricsValue(SdkBaseModel):
    metric_data_points: Optional[list[OfiMetricDataPoint]] = Field(default=UNSET, alias="metricDataPoints")
    """The model's performance metrics data points."""

    model_performance: Optional[OfiModelPerformance] = Field(default=UNSET, alias="modelPerformance")


class OfiTrainingMetricsValueDict(TypedDict):
    metric_data_points: NotRequired[list[OfiMetricDataPointDict]]
    model_performance: NotRequired[OfiModelPerformanceDict]
