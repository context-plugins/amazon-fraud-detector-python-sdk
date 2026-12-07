from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.update_mode import UpdateModeOrStr


class UpdateListRequest(SdkBaseModel):
    name: str
    """The name of the list to update."""

    elements: Optional[list[str]] = UNSET
    """One or more list elements to add or replace. If you are providing the elements, make sure to specify the
    updateMode to use. If you are deleting all elements from the list, use REPLACE for the updateMode and provide an
    empty list (0 elements)."""

    description: Optional[str] = UNSET
    """The new description."""

    update_mode: Optional[UpdateModeOrStr] = Field(default=UNSET, alias="updateMode")
    """The update mode (type). Use APPEND if you are adding elements to the list. Use REPLACE if you replacing existing
    elements in the list. Use REMOVE if you are removing elements from the list."""

    variable_type: Optional[str] = Field(default=UNSET, alias="variableType")
    """The variable type you want to assign to the list. You cannot update a variable type of a list that already has a
    variable type assigned to it. You can assign a variable type to a list only if the list does not already have a
    variable type."""


class UpdateListRequestDict(TypedDict):
    name: str
    elements: NotRequired[list[str]]
    description: NotRequired[str]
    update_mode: NotRequired[UpdateModeOrStr]
    variable_type: NotRequired[str]
