from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .detector import Detector, DetectorDict


class GetDetectorsResult(SdkBaseModel):
    detectors: Optional[list[Detector]] = UNSET
    """The detectors."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next page token."""


class GetDetectorsResultDict(TypedDict):
    detectors: NotRequired[list[DetectorDict]]
    next_token: NotRequired[str]
