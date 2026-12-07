from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_fraud_detector_batch_prediction_job_api import (
    StatusAmazonFraudDetectorBatchPredictionJobApiOrStr,
)


class BatchPrediction(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The job ID for the batch prediction."""

    status: Optional[StatusAmazonFraudDetectorBatchPredictionJobApiOrStr] = UNSET
    """The batch prediction status."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """The reason a batch prediction job failed."""

    start_time: Optional[str] = Field(default=UNSET, alias="startTime")
    """Timestamp of when the batch prediction job started."""

    completion_time: Optional[str] = Field(default=UNSET, alias="completionTime")
    """Timestamp of when the batch prediction job completed."""

    last_heartbeat_time: Optional[str] = Field(default=UNSET, alias="lastHeartbeatTime")
    """Timestamp of most recent heartbeat indicating the batch prediction job was making progress."""

    input_path: Optional[str] = Field(default=UNSET, alias="inputPath")
    """The Amazon S3 location of your training file."""

    output_path: Optional[str] = Field(default=UNSET, alias="outputPath")
    """The Amazon S3 location of your output file."""

    event_type_name: Optional[str] = Field(default=UNSET, alias="eventTypeName")
    """The name of the event type."""

    detector_name: Optional[str] = Field(default=UNSET, alias="detectorName")
    """The name of the detector."""

    detector_version: Optional[str] = Field(default=UNSET, alias="detectorVersion")
    """The detector version."""

    iam_role_arn: Optional[str] = Field(default=UNSET, alias="iamRoleArn")
    """The ARN of the IAM role to use for this job request."""

    arn: Optional[str] = UNSET
    """The ARN of batch prediction job."""

    processed_records_count: Optional[int] = Field(default=UNSET, alias="processedRecordsCount")
    """The number of records processed by the batch prediction job."""

    total_records_count: Optional[int] = Field(default=UNSET, alias="totalRecordsCount")
    """The total number of records in the batch prediction job."""


class BatchPredictionDict(TypedDict):
    job_id: NotRequired[str]
    status: NotRequired[StatusAmazonFraudDetectorBatchPredictionJobApiOrStr]
    failure_reason: NotRequired[str]
    start_time: NotRequired[str]
    completion_time: NotRequired[str]
    last_heartbeat_time: NotRequired[str]
    input_path: NotRequired[str]
    output_path: NotRequired[str]
    event_type_name: NotRequired[str]
    detector_name: NotRequired[str]
    detector_version: NotRequired[str]
    iam_role_arn: NotRequired[str]
    arn: NotRequired[str]
    processed_records_count: NotRequired[int]
    total_records_count: NotRequired[int]
