from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EntityType(SdkBaseModel):
    name: Optional[str] = UNSET
    """The entity type name."""

    description: Optional[str] = UNSET
    """The entity type description."""

    last_updated_time: Optional[str] = Field(default=UNSET, alias="lastUpdatedTime")
    """Timestamp of when the entity type was last updated."""

    created_time: Optional[str] = Field(default=UNSET, alias="createdTime")
    """Timestamp of when the entity type was created."""

    arn: Optional[str] = UNSET
    """The entity type ARN."""


class EntityTypeDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    last_updated_time: NotRequired[str]
    created_time: NotRequired[str]
    arn: NotRequired[str]
