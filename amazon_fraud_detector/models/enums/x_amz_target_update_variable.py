from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateVariable(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_VARIABLE = "AWSHawksNestServiceFacade.UpdateVariable"

    __str__ = str.__str__


XAmzTargetUpdateVariableOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateVariable | str, open_enum_validator(XAmzTargetUpdateVariable)
]
