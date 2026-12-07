from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .log_odds_metric import LogOddsMetric, LogOddsMetricDict


class VariableImportanceMetrics(SdkBaseModel):
    log_odds_metrics: Optional[list[LogOddsMetric]] = Field(default=UNSET, alias="logOddsMetrics")
    """List of variable metrics."""


class VariableImportanceMetricsDict(TypedDict):
    log_odds_metrics: NotRequired[list[LogOddsMetricDict]]
