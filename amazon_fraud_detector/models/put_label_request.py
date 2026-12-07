from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class PutLabelRequest(SdkBaseModel):
    name: str
    """The label name."""

    description: Optional[str] = UNSET
    """The label description."""

    tags: Optional[list[TagModel]] = UNSET
    """A collection of key and value pairs."""


class PutLabelRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
