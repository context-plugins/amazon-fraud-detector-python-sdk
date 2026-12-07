from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FileValidationMessage(SdkBaseModel):
    title: Optional[str] = UNSET
    """The message title."""

    content: Optional[str] = UNSET
    """The message content."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The message type."""


class FileValidationMessageDict(TypedDict):
    title: NotRequired[str]
    content: NotRequired[str]
    type_: NotRequired[str]
