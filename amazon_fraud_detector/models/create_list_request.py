from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateListRequest(SdkBaseModel):
    name: str
    """The name of the list."""

    elements: Optional[list[str]] = UNSET
    """The names of the elements, if providing. You can also create an empty list and add elements later using the
    UpdateList API."""

    variable_type: Optional[str] = Field(default=UNSET, alias="variableType")
    """The variable type of the list. You can only assign the variable type with String data type. For more information,
    see Variable types."""

    description: Optional[str] = UNSET
    """The description of the list."""

    tags: Optional[list[TagModel]] = UNSET
    """A collection of the key and value pairs."""


class CreateListRequestDict(TypedDict):
    name: str
    elements: NotRequired[list[str]]
    variable_type: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
