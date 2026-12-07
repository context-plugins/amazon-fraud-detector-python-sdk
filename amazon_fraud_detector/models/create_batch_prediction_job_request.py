from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateBatchPredictionJobRequest(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The ID of the batch prediction job."""

    input_path: str = Field(alias="inputPath")
    """The Amazon S3 location of your training file."""

    output_path: str = Field(alias="outputPath")
    """The Amazon S3 location of your output file."""

    event_type_name: str = Field(alias="eventTypeName")
    """The name of the event type."""

    detector_name: str = Field(alias="detectorName")
    """The name of the detector."""

    detector_version: Optional[str] = Field(default=UNSET, alias="detectorVersion")
    """The detector version."""

    iam_role_arn: str = Field(alias="iamRoleArn")
    """The ARN of the IAM role to use for this job request. The IAM Role must have read permissions to your input S3
    bucket and write permissions to your output S3 bucket. For more information about bucket permissions, see User
    policy examples in the Amazon S3 User Guide."""

    tags: Optional[list[TagModel]] = UNSET
    """A collection of key and value pairs."""


class CreateBatchPredictionJobRequestDict(TypedDict):
    job_id: str
    input_path: str
    output_path: str
    event_type_name: str
    detector_name: str
    detector_version: NotRequired[str]
    iam_role_arn: str
    tags: NotRequired[list[TagModelDict]]
