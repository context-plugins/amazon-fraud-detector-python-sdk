from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateRuleRequest(SdkBaseModel):
    rule_id: str = Field(alias="ruleId")
    """The rule ID."""

    detector_id: str = Field(alias="detectorId")
    """The detector ID for the rule's parent detector."""

    description: Optional[str] = UNSET
    """The rule description."""

    expression: str
    """The rule expression."""

    language: Literal["DETECTORPL"] = "DETECTORPL"
    """The language of the rule."""

    outcomes: list[str]
    """The outcome or outcomes returned when the rule expression matches."""

    tags: Optional[list[TagModel]] = UNSET
    """A collection of key and value pairs."""


class CreateRuleRequestDict(TypedDict):
    rule_id: str
    detector_id: str
    description: NotRequired[str]
    expression: str
    language: Literal["DETECTORPL"]
    outcomes: list[str]
    tags: NotRequired[list[TagModelDict]]
