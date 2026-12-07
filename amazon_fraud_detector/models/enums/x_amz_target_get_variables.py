from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetVariables(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_GET_VARIABLES = "AWSHawksNestServiceFacade.GetVariables"

    __str__ = str.__str__


XAmzTargetGetVariablesOrStr: TypeAlias = Annotated[
    XAmzTargetGetVariables | str, open_enum_validator(XAmzTargetGetVariables)
]
