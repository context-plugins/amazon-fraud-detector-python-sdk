from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteBatchImportJobRequest(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The ID of the batch import job to delete."""


class DeleteBatchImportJobRequestDict(TypedDict):
    job_id: str
