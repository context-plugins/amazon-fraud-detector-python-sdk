from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RuleResult(SdkBaseModel):
    rule_id: Optional[str] = Field(default=UNSET, alias="ruleId")
    """The rule ID that was matched, based on the rule execution mode."""

    outcomes: Optional[list[str]] = UNSET
    """The outcomes of the matched rule, based on the rule execution mode."""


class RuleResultDict(TypedDict):
    rule_id: NotRequired[str]
    outcomes: NotRequired[list[str]]
