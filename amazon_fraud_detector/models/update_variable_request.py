from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateVariableRequest(SdkBaseModel):
    name: str
    """The name of the variable."""

    default_value: Optional[str] = Field(default=UNSET, alias="defaultValue")
    """The new default value of the variable."""

    description: Optional[str] = UNSET
    """The new description."""

    variable_type: Optional[str] = Field(default=UNSET, alias="variableType")
    """The variable type. For more information see Variable types."""


class UpdateVariableRequestDict(TypedDict):
    name: str
    default_value: NotRequired[str]
    description: NotRequired[str]
    variable_type: NotRequired[str]
