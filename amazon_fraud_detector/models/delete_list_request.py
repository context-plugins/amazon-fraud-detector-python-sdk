from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteListRequest(SdkBaseModel):
    name: str
    """The name of the list to delete."""


class DeleteListRequestDict(TypedDict):
    name: str
