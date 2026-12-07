from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EvaluatedRule(SdkBaseModel):
    rule_id: Optional[str] = Field(default=UNSET, alias="ruleId")
    """The rule ID."""

    rule_version: Optional[str] = Field(default=UNSET, alias="ruleVersion")
    """The rule version."""

    expression: Optional[str] = UNSET
    """The rule expression."""

    expression_with_values: Optional[str] = Field(default=UNSET, alias="expressionWithValues")
    """The rule expression value."""

    outcomes: Optional[list[str]] = UNSET
    """The rule outcome."""

    evaluated: Optional[bool] = UNSET
    """Indicates whether the rule was evaluated."""

    matched: Optional[bool] = UNSET
    """Indicates whether the rule matched."""


class EvaluatedRuleDict(TypedDict):
    rule_id: NotRequired[str]
    rule_version: NotRequired[str]
    expression: NotRequired[str]
    expression_with_values: NotRequired[str]
    outcomes: NotRequired[list[str]]
    evaluated: NotRequired[bool]
    matched: NotRequired[bool]
