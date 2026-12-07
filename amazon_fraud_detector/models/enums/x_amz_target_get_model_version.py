from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetModelVersion(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_GET_MODEL_VERSION = "AWSHawksNestServiceFacade.GetModelVersion"

    __str__ = str.__str__


XAmzTargetGetModelVersionOrStr: TypeAlias = Annotated[
    XAmzTargetGetModelVersion | str, open_enum_validator(XAmzTargetGetModelVersion)
]
