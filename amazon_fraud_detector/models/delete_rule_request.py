from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rule import Rule, RuleDict


class DeleteRuleRequest(SdkBaseModel):
    rule: Rule


class DeleteRuleRequestDict(TypedDict):
    rule: RuleDict
