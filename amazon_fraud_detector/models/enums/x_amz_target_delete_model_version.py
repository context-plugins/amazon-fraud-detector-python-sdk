from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteModelVersion(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_MODEL_VERSION = "AWSHawksNestServiceFacade.DeleteModelVersion"

    __str__ = str.__str__


XAmzTargetDeleteModelVersionOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteModelVersion | str, open_enum_validator(XAmzTargetDeleteModelVersion)
]
