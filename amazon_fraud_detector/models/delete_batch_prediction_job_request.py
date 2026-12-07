from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteBatchPredictionJobRequest(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The ID of the batch prediction job to delete."""


class DeleteBatchPredictionJobRequestDict(TypedDict):
    job_id: str
