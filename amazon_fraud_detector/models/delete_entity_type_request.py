from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteEntityTypeRequest(SdkBaseModel):
    name: str
    """The name of the entity type to delete."""


class DeleteEntityTypeRequestDict(TypedDict):
    name: str
