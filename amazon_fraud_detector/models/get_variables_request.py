from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetVariablesRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the variable."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next page token of the get variable request."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The max size per page determined for the get variable request."""


class GetVariablesRequestDict(TypedDict):
    name: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
