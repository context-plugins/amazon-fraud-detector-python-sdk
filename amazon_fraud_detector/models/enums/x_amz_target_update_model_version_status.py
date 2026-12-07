from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateModelVersionStatus(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_MODEL_VERSION_STATUS = "AWSHawksNestServiceFacade.UpdateModelVersionStatus"

    __str__ = str.__str__


XAmzTargetUpdateModelVersionStatusOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateModelVersionStatus | str, open_enum_validator(XAmzTargetUpdateModelVersionStatus)
]
