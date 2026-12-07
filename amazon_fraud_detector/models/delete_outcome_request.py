from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteOutcomeRequest(SdkBaseModel):
    name: str
    """The name of the outcome to delete."""


class DeleteOutcomeRequestDict(TypedDict):
    name: str
