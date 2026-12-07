from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDetectorVersion(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_GET_DETECTOR_VERSION = "AWSHawksNestServiceFacade.GetDetectorVersion"

    __str__ = str.__str__


XAmzTargetGetDetectorVersionOrStr: TypeAlias = Annotated[
    XAmzTargetGetDetectorVersion | str, open_enum_validator(XAmzTargetGetDetectorVersion)
]
