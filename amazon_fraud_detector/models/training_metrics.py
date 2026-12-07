from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_data_point import MetricDataPoint, MetricDataPointDict


class TrainingMetrics(SdkBaseModel):
    auc: Optional[float] = UNSET
    """The area under the curve. This summarizes true positive rate (TPR) and false positive rate (FPR) across all
    possible model score thresholds. A model with no predictive power has an AUC of 0.5, whereas a perfect model has a
    score of 1.0."""

    metric_data_points: Optional[list[MetricDataPoint]] = Field(default=UNSET, alias="metricDataPoints")
    """The data points details."""


class TrainingMetricsDict(TypedDict):
    auc: NotRequired[float]
    metric_data_points: NotRequired[list[MetricDataPointDict]]
