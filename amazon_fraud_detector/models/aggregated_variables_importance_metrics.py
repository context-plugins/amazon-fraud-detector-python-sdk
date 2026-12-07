from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregated_log_odds_metric import AggregatedLogOddsMetric, AggregatedLogOddsMetricDict


class AggregatedVariablesImportanceMetrics(SdkBaseModel):
    log_odds_metrics: Optional[list[AggregatedLogOddsMetric]] = Field(default=UNSET, alias="logOddsMetrics")
    """List of variables' metrics."""


class AggregatedVariablesImportanceMetricsDict(TypedDict):
    log_odds_metrics: NotRequired[list[AggregatedLogOddsMetricDict]]
