from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDetectorVersionMetadata(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_DETECTOR_VERSION_METADATA = "AWSHawksNestServiceFacade.UpdateDetectorVersionMetadata"

    __str__ = str.__str__


XAmzTargetUpdateDetectorVersionMetadataOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDetectorVersionMetadata | str, open_enum_validator(XAmzTargetUpdateDetectorVersionMetadata)
]
