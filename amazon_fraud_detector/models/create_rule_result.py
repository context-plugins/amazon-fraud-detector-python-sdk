from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rule import Rule, RuleDict


class CreateRuleResult(SdkBaseModel):
    rule: Optional[Rule] = UNSET


class CreateRuleResultDict(TypedDict):
    rule: NotRequired[RuleDict]
