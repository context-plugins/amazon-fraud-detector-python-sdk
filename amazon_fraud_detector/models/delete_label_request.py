from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteLabelRequest(SdkBaseModel):
    name: str
    """The name of the label to delete."""


class DeleteLabelRequestDict(TypedDict):
    name: str
