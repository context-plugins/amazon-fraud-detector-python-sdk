from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateList(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_LIST = "AWSHawksNestServiceFacade.UpdateList"

    __str__ = str.__str__


XAmzTargetUpdateListOrStr: TypeAlias = Annotated[XAmzTargetUpdateList | str, open_enum_validator(XAmzTargetUpdateList)]
