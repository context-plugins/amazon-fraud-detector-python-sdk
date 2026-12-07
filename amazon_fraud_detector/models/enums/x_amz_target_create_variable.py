from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateVariable(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_VARIABLE = "AWSHawksNestServiceFacade.CreateVariable"

    __str__ = str.__str__


XAmzTargetCreateVariableOrStr: TypeAlias = Annotated[
    XAmzTargetCreateVariable | str, open_enum_validator(XAmzTargetCreateVariable)
]
