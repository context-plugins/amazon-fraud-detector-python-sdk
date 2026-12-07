from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetBatchPredictionJobsRequest(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The batch prediction job for which to get the details."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of objects to return for the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token from the previous request."""


class GetBatchPredictionJobsRequestDict(TypedDict):
    job_id: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
