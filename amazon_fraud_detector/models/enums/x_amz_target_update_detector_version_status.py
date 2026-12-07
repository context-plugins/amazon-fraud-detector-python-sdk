from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDetectorVersionStatus(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_DETECTOR_VERSION_STATUS = "AWSHawksNestServiceFacade.UpdateDetectorVersionStatus"

    __str__ = str.__str__


XAmzTargetUpdateDetectorVersionStatusOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDetectorVersionStatus | str, open_enum_validator(XAmzTargetUpdateDetectorVersionStatus)
]
