from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_fraud_detector_detector_version_api import StatusAmazonFraudDetectorDetectorVersionApiOrStr


class CreateDetectorVersionResult(SdkBaseModel):
    detector_id: Optional[str] = Field(default=UNSET, alias="detectorId")
    """The ID for the created version's parent detector."""

    detector_version_id: Optional[str] = Field(default=UNSET, alias="detectorVersionId")
    """The ID for the created detector."""

    status: Optional[StatusAmazonFraudDetectorDetectorVersionApiOrStr] = UNSET
    """The status of the detector version."""


class CreateDetectorVersionResultDict(TypedDict):
    detector_id: NotRequired[str]
    detector_version_id: NotRequired[str]
    status: NotRequired[StatusAmazonFraudDetectorDetectorVersionApiOrStr]
