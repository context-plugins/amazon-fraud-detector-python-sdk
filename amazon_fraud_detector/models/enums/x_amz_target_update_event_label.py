from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateEventLabel(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_EVENT_LABEL = "AWSHawksNestServiceFacade.UpdateEventLabel"

    __str__ = str.__str__


XAmzTargetUpdateEventLabelOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateEventLabel | str, open_enum_validator(XAmzTargetUpdateEventLabel)
]
