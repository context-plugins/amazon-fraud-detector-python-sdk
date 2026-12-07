from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetEventTypes(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_GET_EVENT_TYPES = "AWSHawksNestServiceFacade.GetEventTypes"

    __str__ = str.__str__


XAmzTargetGetEventTypesOrStr: TypeAlias = Annotated[
    XAmzTargetGetEventTypes | str, open_enum_validator(XAmzTargetGetEventTypes)
]
