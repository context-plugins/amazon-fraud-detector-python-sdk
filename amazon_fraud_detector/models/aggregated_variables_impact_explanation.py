from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AggregatedVariablesImpactExplanation(SdkBaseModel):
    event_variable_names: Optional[list[str]] = Field(default=UNSET, alias="eventVariableNames")
    """The names of all the event variables that were used to derive the aggregated variables."""

    relative_impact: Optional[str] = Field(default=UNSET, alias="relativeImpact")
    """The relative impact of the aggregated variables in terms of magnitude on the prediction scores."""

    log_odds_impact: Optional[float] = Field(default=UNSET, alias="logOddsImpact")
    """The raw, uninterpreted value represented as log-odds of the fraud. These values are usually between -10 to +10,
    but range from -infinity to +infinity. A positive value indicates that the variables drove the risk score up. A
    negative value indicates that the variables drove the risk score down."""


class AggregatedVariablesImpactExplanationDict(TypedDict):
    event_variable_names: NotRequired[list[str]]
    relative_impact: NotRequired[str]
    log_odds_impact: NotRequired[float]
