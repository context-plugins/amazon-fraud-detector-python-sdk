from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeModelVersions(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_DESCRIBE_MODEL_VERSIONS = "AWSHawksNestServiceFacade.DescribeModelVersions"

    __str__ = str.__str__


XAmzTargetDescribeModelVersionsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeModelVersions | str, open_enum_validator(XAmzTargetDescribeModelVersions)
]
