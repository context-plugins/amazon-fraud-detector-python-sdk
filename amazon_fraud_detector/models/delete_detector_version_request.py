from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDetectorVersionRequest(SdkBaseModel):
    detector_id: str = Field(alias="detectorId")
    """The ID of the parent detector for the detector version to delete."""

    detector_version_id: str = Field(alias="detectorVersionId")
    """The ID of the detector version to delete."""


class DeleteDetectorVersionRequestDict(TypedDict):
    detector_id: str
    detector_version_id: str
