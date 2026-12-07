from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldValidationMessage(SdkBaseModel):
    field_name: Optional[str] = Field(default=UNSET, alias="fieldName")
    """The field name."""

    identifier: Optional[str] = UNSET
    """The message ID."""

    title: Optional[str] = UNSET
    """The message title."""

    content: Optional[str] = UNSET
    """The message content."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The message type."""


class FieldValidationMessageDict(TypedDict):
    field_name: NotRequired[str]
    identifier: NotRequired[str]
    title: NotRequired[str]
    content: NotRequired[str]
    type_: NotRequired[str]
