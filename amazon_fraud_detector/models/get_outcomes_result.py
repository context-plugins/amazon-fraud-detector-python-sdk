from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .outcome import Outcome, OutcomeDict


class GetOutcomesResult(SdkBaseModel):
    outcomes: Optional[list[Outcome]] = UNSET
    """The outcomes."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next page token for subsequent requests."""


class GetOutcomesResultDict(TypedDict):
    outcomes: NotRequired[list[OutcomeDict]]
    next_token: NotRequired[str]
