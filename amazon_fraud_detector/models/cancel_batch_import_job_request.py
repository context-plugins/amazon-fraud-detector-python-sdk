from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CancelBatchImportJobRequest(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The ID of an in-progress batch import job to cancel. Amazon Fraud Detector will throw an error if the batch
    import job is in FAILED, CANCELED, or COMPLETED state."""


class CancelBatchImportJobRequestDict(TypedDict):
    job_id: str
