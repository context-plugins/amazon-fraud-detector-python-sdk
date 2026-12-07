from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetBatchImportJobsRequest(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The ID of the batch import job to get."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of objects to return for request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token from the previous request."""


class GetBatchImportJobsRequestDict(TypedDict):
    job_id: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
