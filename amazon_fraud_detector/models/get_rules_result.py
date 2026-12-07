from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rule_detail import RuleDetail, RuleDetailDict


class GetRulesResult(SdkBaseModel):
    rule_details: Optional[list[RuleDetail]] = Field(default=UNSET, alias="ruleDetails")
    """The details of the requested rule."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next page token to be used in subsequent requests."""


class GetRulesResultDict(TypedDict):
    rule_details: NotRequired[list[RuleDetailDict]]
    next_token: NotRequired[str]
