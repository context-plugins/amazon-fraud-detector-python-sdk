from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.language import LanguageOrStr


class RuleDetail(SdkBaseModel):
    rule_id: Optional[str] = Field(default=UNSET, alias="ruleId")
    """The rule ID."""

    description: Optional[str] = UNSET
    """The rule description."""

    detector_id: Optional[str] = Field(default=UNSET, alias="detectorId")
    """The detector for which the rule is associated."""

    rule_version: Optional[str] = Field(default=UNSET, alias="ruleVersion")
    """The rule version."""

    expression: Optional[str] = UNSET
    """The rule expression."""

    language: Optional[LanguageOrStr] = UNSET
    """The rule language."""

    outcomes: Optional[list[str]] = UNSET
    """The rule outcomes."""

    last_updated_time: Optional[str] = Field(default=UNSET, alias="lastUpdatedTime")
    """Timestamp of the last time the rule was updated."""

    created_time: Optional[str] = Field(default=UNSET, alias="createdTime")
    """The timestamp of when the rule was created."""

    arn: Optional[str] = UNSET
    """The rule ARN."""


class RuleDetailDict(TypedDict):
    rule_id: NotRequired[str]
    description: NotRequired[str]
    detector_id: NotRequired[str]
    rule_version: NotRequired[str]
    expression: NotRequired[str]
    language: NotRequired[LanguageOrStr]
    outcomes: NotRequired[list[str]]
    last_updated_time: NotRequired[str]
    created_time: NotRequired[str]
    arn: NotRequired[str]
