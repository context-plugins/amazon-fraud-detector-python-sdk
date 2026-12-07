from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AggregatedLogOddsMetric(SdkBaseModel):
    variable_names: list[str] = Field(alias="variableNames")
    """The names of all the variables."""

    aggregated_variables_importance: float = Field(alias="aggregatedVariablesImportance")
    """The relative importance of the variables in the list to the other event variable."""


class AggregatedLogOddsMetricDict(TypedDict):
    variable_names: list[str]
    aggregated_variables_importance: float
