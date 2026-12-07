from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rule import Rule, RuleDict


class UpdateRuleMetadataRequest(SdkBaseModel):
    rule: Rule
    description: str
    """The rule description."""


class UpdateRuleMetadataRequestDict(TypedDict):
    rule: RuleDict
    description: str
