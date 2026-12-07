from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_amazon_fraud_detector_operations_api import StatusAmazonFraudDetectorOperationsApiOrStr


class UpdateDetectorVersionStatusRequest(SdkBaseModel):
    detector_id: str = Field(alias="detectorId")
    """The detector ID."""

    detector_version_id: str = Field(alias="detectorVersionId")
    """The detector version ID."""

    status: StatusAmazonFraudDetectorOperationsApiOrStr
    """The new status. The only supported values are ACTIVE and INACTIVE"""


class UpdateDetectorVersionStatusRequestDict(TypedDict):
    detector_id: str
    detector_version_id: str
    status: StatusAmazonFraudDetectorOperationsApiOrStr
