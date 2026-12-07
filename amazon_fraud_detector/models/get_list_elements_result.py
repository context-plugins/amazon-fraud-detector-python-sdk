from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetListElementsResult(SdkBaseModel):
    elements: Optional[list[str]] = UNSET
    """The list elements."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next page token."""


class GetListElementsResultDict(TypedDict):
    elements: NotRequired[list[str]]
    next_token: NotRequired[str]
