from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict
from .variable_entry import VariableEntry, VariableEntryDict


class BatchCreateVariableRequest(SdkBaseModel):
    variable_entries: list[VariableEntry] = Field(alias="variableEntries")
    """The list of variables for the batch create variable request."""

    tags: Optional[list[TagModel]] = UNSET
    """A collection of key and value pairs."""


class BatchCreateVariableRequestDict(TypedDict):
    variable_entries: list[VariableEntryDict]
    tags: NotRequired[list[TagModelDict]]
