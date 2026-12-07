from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entity_type import EntityType, EntityTypeDict


class GetEntityTypesResult(SdkBaseModel):
    entity_types: Optional[list[EntityType]] = Field(default=UNSET, alias="entityTypes")
    """An array of entity types."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next page token."""


class GetEntityTypesResultDict(TypedDict):
    entity_types: NotRequired[list[EntityTypeDict]]
    next_token: NotRequired[str]
