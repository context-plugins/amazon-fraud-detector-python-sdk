from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDetectorRequest(SdkBaseModel):
    detector_id: str = Field(alias="detectorId")
    """The ID of the detector to delete."""


class DeleteDetectorRequestDict(TypedDict):
    detector_id: str
