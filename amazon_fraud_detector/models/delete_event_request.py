from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteEventRequest(SdkBaseModel):
    event_id: str = Field(alias="eventId")
    """The ID of the event to delete."""

    event_type_name: str = Field(alias="eventTypeName")
    """The name of the event type."""

    delete_audit_history: Optional[bool] = Field(default=UNSET, alias="deleteAuditHistory")
    """Specifies whether or not to delete any predictions associated with the event. If set to True,"""


class DeleteEventRequestDict(TypedDict):
    event_id: str
    event_type_name: str
    delete_audit_history: NotRequired[bool]
