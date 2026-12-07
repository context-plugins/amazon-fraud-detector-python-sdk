from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonFraudDetectorEntityTypeApi(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_ENTITY_TYPE = "AWSHawksNestServiceFacade.DeleteEntityType"

    __str__ = str.__str__


XAmzTargetAmazonFraudDetectorEntityTypeApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonFraudDetectorEntityTypeApi | str, open_enum_validator(XAmzTargetAmazonFraudDetectorEntityTypeApi)
]
