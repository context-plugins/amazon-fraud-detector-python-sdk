from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetRulesRequest(SdkBaseModel):
    rule_id: Optional[str] = Field(default=UNSET, alias="ruleId")
    """The rule ID."""

    detector_id: str = Field(alias="detectorId")
    """The detector ID."""

    rule_version: Optional[str] = Field(default=UNSET, alias="ruleVersion")
    """The rule version."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next page token."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of rules to return for the request."""


class GetRulesRequestDict(TypedDict):
    rule_id: NotRequired[str]
    detector_id: str
    rule_version: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
