from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .variable import Variable, VariableDict


class GetVariablesResult(SdkBaseModel):
    variables: Optional[list[Variable]] = UNSET
    """The names of the variables returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next page token to be used in subsequent requests."""


class GetVariablesResultDict(TypedDict):
    variables: NotRequired[list[VariableDict]]
    next_token: NotRequired[str]
