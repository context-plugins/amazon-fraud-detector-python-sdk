from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteVariable(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_VARIABLE = "AWSHawksNestServiceFacade.DeleteVariable"

    __str__ = str.__str__


XAmzTargetDeleteVariableOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteVariable | str, open_enum_validator(XAmzTargetDeleteVariable)
]
