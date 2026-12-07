from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutEventType(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_PUT_EVENT_TYPE = "AWSHawksNestServiceFacade.PutEventType"

    __str__ = str.__str__


XAmzTargetPutEventTypeOrStr: TypeAlias = Annotated[
    XAmzTargetPutEventType | str, open_enum_validator(XAmzTargetPutEventType)
]
