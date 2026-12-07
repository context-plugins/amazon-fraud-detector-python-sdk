from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetEvent(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_GET_EVENT = "AWSHawksNestServiceFacade.GetEvent"

    __str__ = str.__str__


XAmzTargetGetEventOrStr: TypeAlias = Annotated[XAmzTargetGetEvent | str, open_enum_validator(XAmzTargetGetEvent)]
