from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetOutcomesRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the outcome or outcomes to get."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next page token for the request."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of objects to return for the request."""


class GetOutcomesRequestDict(TypedDict):
    name: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
