from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateModelVersion(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_MODEL_VERSION = "AWSHawksNestServiceFacade.UpdateModelVersion"

    __str__ = str.__str__


XAmzTargetUpdateModelVersionOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateModelVersion | str, open_enum_validator(XAmzTargetUpdateModelVersion)
]
