from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagModel(SdkBaseModel):
    key: str
    """A tag key."""

    value: str
    """A value assigned to a tag key."""


class TagModelDict(TypedDict):
    key: str
    value: str
