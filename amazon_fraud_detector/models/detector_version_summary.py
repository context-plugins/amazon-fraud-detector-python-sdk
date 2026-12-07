from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_fraud_detector_detectors_api import StatusAmazonFraudDetectorDetectorsApiOrStr


class DetectorVersionSummary(SdkBaseModel):
    detector_version_id: Optional[str] = Field(default=UNSET, alias="detectorVersionId")
    """The detector version ID."""

    status: Optional[StatusAmazonFraudDetectorDetectorsApiOrStr] = UNSET
    """The detector version status."""

    description: Optional[str] = UNSET
    """The detector version description."""

    last_updated_time: Optional[str] = Field(default=UNSET, alias="lastUpdatedTime")
    """Timestamp of when the detector version was last updated."""


class DetectorVersionSummaryDict(TypedDict):
    detector_version_id: NotRequired[str]
    status: NotRequired[StatusAmazonFraudDetectorDetectorsApiOrStr]
    description: NotRequired[str]
    last_updated_time: NotRequired[str]
