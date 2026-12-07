from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Label(SdkBaseModel):
    name: Optional[str] = UNSET
    """The label name."""

    description: Optional[str] = UNSET
    """The label description."""

    last_updated_time: Optional[str] = Field(default=UNSET, alias="lastUpdatedTime")
    """Timestamp of when the label was last updated."""

    created_time: Optional[str] = Field(default=UNSET, alias="createdTime")
    """Timestamp of when the event type was created."""

    arn: Optional[str] = UNSET
    """The label ARN."""


class LabelDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    last_updated_time: NotRequired[str]
    created_time: NotRequired[str]
    arn: NotRequired[str]
