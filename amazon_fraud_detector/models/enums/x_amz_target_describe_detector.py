from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDetector(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_DESCRIBE_DETECTOR = "AWSHawksNestServiceFacade.DescribeDetector"

    __str__ = str.__str__


XAmzTargetDescribeDetectorOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDetector | str, open_enum_validator(XAmzTargetDescribeDetector)
]
