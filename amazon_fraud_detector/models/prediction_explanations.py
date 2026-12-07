from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregated_variables_impact_explanation import (
    AggregatedVariablesImpactExplanation,
    AggregatedVariablesImpactExplanationDict,
)
from .variable_impact_explanation import VariableImpactExplanation, VariableImpactExplanationDict


class PredictionExplanations(SdkBaseModel):
    variable_impact_explanations: Optional[list[VariableImpactExplanation]] = Field(
        default=UNSET, alias="variableImpactExplanations"
    )
    """The details of the event variable's impact on the prediction score."""

    aggregated_variables_impact_explanations: Optional[list[AggregatedVariablesImpactExplanation]] = Field(
        default=UNSET, alias="aggregatedVariablesImpactExplanations"
    )
    """The details of the aggregated variables impact on the prediction score. Account Takeover Insights (ATI) model
    uses event variables from the login data you provide to continuously calculate a set of variables (aggregated
    variables) based on historical events. For example, your ATI model might calculate the number of times an user has
    logged in using the same IP address. In this case, event variables used to derive the aggregated variables are IP
    address and user."""


class PredictionExplanationsDict(TypedDict):
    variable_impact_explanations: NotRequired[list[VariableImpactExplanationDict]]
    aggregated_variables_impact_explanations: NotRequired[list[AggregatedVariablesImpactExplanationDict]]
