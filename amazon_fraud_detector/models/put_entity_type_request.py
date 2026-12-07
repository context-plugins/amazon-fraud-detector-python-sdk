from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class PutEntityTypeRequest(SdkBaseModel):
    name: str
    """The name of the entity type."""

    description: Optional[str] = UNSET
    """The description."""

    tags: Optional[list[TagModel]] = UNSET
    """A collection of key and value pairs."""


class PutEntityTypeRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
