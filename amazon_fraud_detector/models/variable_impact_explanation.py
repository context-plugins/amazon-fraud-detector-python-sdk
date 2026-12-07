from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VariableImpactExplanation(SdkBaseModel):
    event_variable_name: Optional[str] = Field(default=UNSET, alias="eventVariableName")
    """The event variable name."""

    relative_impact: Optional[str] = Field(default=UNSET, alias="relativeImpact")
    """The event variable's relative impact in terms of magnitude on the prediction scores. The relative impact values
    consist of a numerical rating (0-5, 5 being the highest) and direction (increased/decreased) impact of the fraud
    risk."""

    log_odds_impact: Optional[float] = Field(default=UNSET, alias="logOddsImpact")
    """The raw, uninterpreted value represented as log-odds of the fraud. These values are usually between -10 to +10,
    but range from - infinity to + infinity. A positive value indicates that the variable drove the risk score up. A
    negative value indicates that the variable drove the risk score down."""


class VariableImpactExplanationDict(TypedDict):
    event_variable_name: NotRequired[str]
    relative_impact: NotRequired[str]
    log_odds_impact: NotRequired[float]
