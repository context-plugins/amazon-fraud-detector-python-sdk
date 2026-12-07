from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .label import Label, LabelDict


class GetLabelsResult(SdkBaseModel):
    labels: Optional[list[Label]] = UNSET
    """An array of labels."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next page token."""


class GetLabelsResultDict(TypedDict):
    labels: NotRequired[list[LabelDict]]
    next_token: NotRequired[str]
