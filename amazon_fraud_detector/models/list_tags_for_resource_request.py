from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTagsForResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceARN")
    """The ARN that specifies the resource whose tags you want to list."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token from the previous results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of objects to return for the request."""


class ListTagsForResourceRequestDict(TypedDict):
    resource_arn: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
