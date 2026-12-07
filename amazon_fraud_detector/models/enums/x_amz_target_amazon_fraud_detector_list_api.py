from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonFraudDetectorListApi(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_LIST = "AWSHawksNestServiceFacade.CreateList"

    __str__ = str.__str__


XAmzTargetAmazonFraudDetectorListApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonFraudDetectorListApi | str, open_enum_validator(XAmzTargetAmazonFraudDetectorListApi)
]
