from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .detector_version_summary import DetectorVersionSummary, DetectorVersionSummaryDict


class DescribeDetectorResult(SdkBaseModel):
    detector_id: Optional[str] = Field(default=UNSET, alias="detectorId")
    """The detector ID."""

    detector_version_summaries: Optional[list[DetectorVersionSummary]] = Field(
        default=UNSET, alias="detectorVersionSummaries"
    )
    """The status and description for each detector version."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token to be used for subsequent requests."""

    arn: Optional[str] = UNSET
    """The detector ARN."""


class DescribeDetectorResultDict(TypedDict):
    detector_id: NotRequired[str]
    detector_version_summaries: NotRequired[list[DetectorVersionSummaryDict]]
    next_token: NotRequired[str]
    arn: NotRequired[str]
