from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDetectors(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_GET_DETECTORS = "AWSHawksNestServiceFacade.GetDetectors"

    __str__ = str.__str__


XAmzTargetGetDetectorsOrStr: TypeAlias = Annotated[
    XAmzTargetGetDetectors | str, open_enum_validator(XAmzTargetGetDetectors)
]
