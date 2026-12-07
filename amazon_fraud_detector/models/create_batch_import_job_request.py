from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateBatchImportJobRequest(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The ID of the batch import job. The ID cannot be of a past job, unless the job exists in CREATE_FAILED state."""

    input_path: str = Field(alias="inputPath")
    """The URI that points to the Amazon S3 location of your data file."""

    output_path: str = Field(alias="outputPath")
    """The URI that points to the Amazon S3 location for storing your results."""

    event_type_name: str = Field(alias="eventTypeName")
    """The name of the event type."""

    iam_role_arn: str = Field(alias="iamRoleArn")
    """The ARN of the IAM role created for Amazon S3 bucket that holds your data file. The IAM role must have read
    permissions to your input S3 bucket and write permissions to your output S3 bucket. For more information about
    bucket permissions, see User policy examples in the Amazon S3 User Guide."""

    tags: Optional[list[TagModel]] = UNSET
    """A collection of key-value pairs associated with this request."""


class CreateBatchImportJobRequestDict(TypedDict):
    job_id: str
    input_path: str
    output_path: str
    event_type_name: str
    iam_role_arn: str
    tags: NotRequired[list[TagModelDict]]
