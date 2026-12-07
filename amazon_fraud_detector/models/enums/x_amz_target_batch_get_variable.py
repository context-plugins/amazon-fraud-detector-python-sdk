from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchGetVariable(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_BATCH_GET_VARIABLE = "AWSHawksNestServiceFacade.BatchGetVariable"

    __str__ = str.__str__


XAmzTargetBatchGetVariableOrStr: TypeAlias = Annotated[
    XAmzTargetBatchGetVariable | str, open_enum_validator(XAmzTargetBatchGetVariable)
]
