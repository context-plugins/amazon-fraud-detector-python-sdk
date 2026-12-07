from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Entity(SdkBaseModel):
    entity_type: str = Field(alias="entityType")
    """The entity type."""

    entity_id: str = Field(alias="entityId")
    """The entity ID. If you do not know the entityId, you can pass unknown, which is areserved string literal."""


class EntityDict(TypedDict):
    entity_type: str
    entity_id: str
