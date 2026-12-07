from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDetectorVersion(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_DETECTOR_VERSION = "AWSHawksNestServiceFacade.DeleteDetectorVersion"

    __str__ = str.__str__


XAmzTargetDeleteDetectorVersionOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDetectorVersion | str, open_enum_validator(XAmzTargetDeleteDetectorVersion)
]
