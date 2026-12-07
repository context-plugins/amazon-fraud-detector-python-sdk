from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDetectorVersion(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_DETECTOR_VERSION = "AWSHawksNestServiceFacade.UpdateDetectorVersion"

    __str__ = str.__str__


XAmzTargetUpdateDetectorVersionOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDetectorVersion | str, open_enum_validator(XAmzTargetUpdateDetectorVersion)
]
