from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteEventsByEventType(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_EVENTS_BY_EVENT_TYPE = "AWSHawksNestServiceFacade.DeleteEventsByEventType"

    __str__ = str.__str__


XAmzTargetDeleteEventsByEventTypeOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteEventsByEventType | str, open_enum_validator(XAmzTargetDeleteEventsByEventType)
]
