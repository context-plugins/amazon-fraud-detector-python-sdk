from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonFraudDetectorDetectorVersionApi(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_DETECTOR_VERSION = "AWSHawksNestServiceFacade.CreateDetectorVersion"

    __str__ = str.__str__


XAmzTargetAmazonFraudDetectorDetectorVersionApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonFraudDetectorDetectorVersionApi | str,
    open_enum_validator(XAmzTargetAmazonFraudDetectorDetectorVersionApi),
]
