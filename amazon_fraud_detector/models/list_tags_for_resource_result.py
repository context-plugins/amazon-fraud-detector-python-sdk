from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ListTagsForResourceResult(SdkBaseModel):
    tags: Optional[list[TagModel]] = UNSET
    """A collection of key and value pairs."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token for subsequent requests."""


class ListTagsForResourceResultDict(TypedDict):
    tags: NotRequired[list[TagModelDict]]
    next_token: NotRequired[str]
