from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutDetector(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_PUT_DETECTOR = "AWSHawksNestServiceFacade.PutDetector"

    __str__ = str.__str__


XAmzTargetPutDetectorOrStr: TypeAlias = Annotated[
    XAmzTargetPutDetector | str, open_enum_validator(XAmzTargetPutDetector)
]
