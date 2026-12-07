from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonFraudDetectorVariableApi(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_BATCH_CREATE_VARIABLE = "AWSHawksNestServiceFacade.BatchCreateVariable"

    __str__ = str.__str__


XAmzTargetAmazonFraudDetectorVariableApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonFraudDetectorVariableApi | str, open_enum_validator(XAmzTargetAmazonFraudDetectorVariableApi)
]
