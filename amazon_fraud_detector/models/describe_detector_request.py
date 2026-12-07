from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeDetectorRequest(SdkBaseModel):
    detector_id: str = Field(alias="detectorId")
    """The detector ID."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token from the previous response."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return for the request."""


class DescribeDetectorRequestDict(TypedDict):
    detector_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
