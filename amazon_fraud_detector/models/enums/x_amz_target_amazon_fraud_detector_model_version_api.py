from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonFraudDetectorModelVersionApi(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_MODEL_VERSION = "AWSHawksNestServiceFacade.CreateModelVersion"

    __str__ = str.__str__


XAmzTargetAmazonFraudDetectorModelVersionApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonFraudDetectorModelVersionApi | str,
    open_enum_validator(XAmzTargetAmazonFraudDetectorModelVersionApi),
]
