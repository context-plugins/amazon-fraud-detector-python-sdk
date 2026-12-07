from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr


class BatchImport(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The ID of the batch import job."""

    status: Optional[StatusOrStr] = UNSET
    """The status of the batch import job."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """The reason batch import job failed."""

    start_time: Optional[str] = Field(default=UNSET, alias="startTime")
    """Timestamp of when the batch import job started."""

    completion_time: Optional[str] = Field(default=UNSET, alias="completionTime")
    """Timestamp of when batch import job completed."""

    input_path: Optional[str] = Field(default=UNSET, alias="inputPath")
    """The Amazon S3 location of your data file for batch import."""

    output_path: Optional[str] = Field(default=UNSET, alias="outputPath")
    """The Amazon S3 location of your output file."""

    event_type_name: Optional[str] = Field(default=UNSET, alias="eventTypeName")
    """The name of the event type."""

    iam_role_arn: Optional[str] = Field(default=UNSET, alias="iamRoleArn")
    """The ARN of the IAM role to use for this job request."""

    arn: Optional[str] = UNSET
    """The ARN of the batch import job."""

    processed_records_count: Optional[int] = Field(default=UNSET, alias="processedRecordsCount")
    """The number of records processed by batch import job."""

    failed_records_count: Optional[int] = Field(default=UNSET, alias="failedRecordsCount")
    """The number of records that failed to import."""

    total_records_count: Optional[int] = Field(default=UNSET, alias="totalRecordsCount")
    """The total number of records in the batch import job."""


class BatchImportDict(TypedDict):
    job_id: NotRequired[str]
    status: NotRequired[StatusOrStr]
    failure_reason: NotRequired[str]
    start_time: NotRequired[str]
    completion_time: NotRequired[str]
    input_path: NotRequired[str]
    output_path: NotRequired[str]
    event_type_name: NotRequired[str]
    iam_role_arn: NotRequired[str]
    arn: NotRequired[str]
    processed_records_count: NotRequired[int]
    failed_records_count: NotRequired[int]
    total_records_count: NotRequired[int]
