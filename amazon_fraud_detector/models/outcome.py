from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Outcome(SdkBaseModel):
    name: Optional[str] = UNSET
    """The outcome name."""

    description: Optional[str] = UNSET
    """The outcome description."""

    last_updated_time: Optional[str] = Field(default=UNSET, alias="lastUpdatedTime")
    """The timestamp when the outcome was last updated."""

    created_time: Optional[str] = Field(default=UNSET, alias="createdTime")
    """The timestamp when the outcome was created."""

    arn: Optional[str] = UNSET
    """The outcome ARN."""


class OutcomeDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    last_updated_time: NotRequired[str]
    created_time: NotRequired[str]
    arn: NotRequired[str]
