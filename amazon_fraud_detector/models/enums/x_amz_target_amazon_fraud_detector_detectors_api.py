from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonFraudDetectorDetectorsApi(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_DETECTOR = "AWSHawksNestServiceFacade.DeleteDetector"

    __str__ = str.__str__


XAmzTargetAmazonFraudDetectorDetectorsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonFraudDetectorDetectorsApi | str, open_enum_validator(XAmzTargetAmazonFraudDetectorDetectorsApi)
]
