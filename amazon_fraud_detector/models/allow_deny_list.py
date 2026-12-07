from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AllowDenyList(SdkBaseModel):
    name: str
    """The name of the list."""

    description: Optional[str] = UNSET
    """The description of the list."""

    variable_type: Optional[str] = Field(default=UNSET, alias="variableType")
    """The variable type of the list."""

    created_time: Optional[str] = Field(default=UNSET, alias="createdTime")
    """The time the list was created."""

    updated_time: Optional[str] = Field(default=UNSET, alias="updatedTime")
    """The time the list was last updated."""

    arn: Optional[str] = UNSET
    """The ARN of the list."""


class AllowDenyListDict(TypedDict):
    name: str
    description: NotRequired[str]
    variable_type: NotRequired[str]
    created_time: NotRequired[str]
    updated_time: NotRequired[str]
    arn: NotRequired[str]
