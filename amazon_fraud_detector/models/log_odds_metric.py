from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LogOddsMetric(SdkBaseModel):
    variable_name: str = Field(alias="variableName")
    """The name of the variable."""

    variable_type: str = Field(alias="variableType")
    """The type of variable."""

    variable_importance: float = Field(alias="variableImportance")
    """The relative importance of the variable. For more information, see Model variable importance."""


class LogOddsMetricDict(TypedDict):
    variable_name: str
    variable_type: str
    variable_importance: float
