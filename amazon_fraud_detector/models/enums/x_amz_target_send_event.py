from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSendEvent(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_SEND_EVENT = "AWSHawksNestServiceFacade.SendEvent"

    __str__ = str.__str__


XAmzTargetSendEventOrStr: TypeAlias = Annotated[XAmzTargetSendEvent | str, open_enum_validator(XAmzTargetSendEvent)]
