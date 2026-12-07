from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class PutOutcomeRequest(SdkBaseModel):
    name: str
    """The name of the outcome."""

    description: Optional[str] = UNSET
    """The outcome description."""

    tags: Optional[list[TagModel]] = UNSET
    """A collection of key and value pairs."""


class PutOutcomeRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
