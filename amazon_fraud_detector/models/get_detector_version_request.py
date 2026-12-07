from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetDetectorVersionRequest(SdkBaseModel):
    detector_id: str = Field(alias="detectorId")
    """The detector ID."""

    detector_version_id: str = Field(alias="detectorVersionId")
    """The detector version ID."""


class GetDetectorVersionRequestDict(TypedDict):
    detector_id: str
    detector_version_id: str
