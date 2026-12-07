from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Rule(SdkBaseModel):
    detector_id: str = Field(alias="detectorId")
    """The detector for which the rule is associated."""

    rule_id: str = Field(alias="ruleId")
    """The rule ID."""

    rule_version: str = Field(alias="ruleVersion")
    """The rule version."""


class RuleDict(TypedDict):
    detector_id: str
    rule_id: str
    rule_version: str
