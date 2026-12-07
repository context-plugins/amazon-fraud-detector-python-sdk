from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rule import Rule, RuleDict
from .tag_model import TagModel, TagModelDict


class UpdateRuleVersionRequest(SdkBaseModel):
    rule: Rule
    description: Optional[str] = UNSET
    """The description."""

    expression: str
    """The rule expression."""

    language: Literal["DETECTORPL"] = "DETECTORPL"
    """The language."""

    outcomes: list[str]
    """The outcomes."""

    tags: Optional[list[TagModel]] = UNSET
    """The tags to assign to the rule version."""


class UpdateRuleVersionRequestDict(TypedDict):
    rule: RuleDict
    description: NotRequired[str]
    expression: str
    language: Literal["DETECTORPL"]
    outcomes: list[str]
    tags: NotRequired[list[TagModelDict]]
