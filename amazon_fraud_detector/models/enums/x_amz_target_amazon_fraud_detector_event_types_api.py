from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonFraudDetectorEventTypesApi(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_EVENT_TYPE = "AWSHawksNestServiceFacade.DeleteEventType"

    __str__ = str.__str__


XAmzTargetAmazonFraudDetectorEventTypesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonFraudDetectorEventTypesApi | str, open_enum_validator(XAmzTargetAmazonFraudDetectorEventTypesApi)
]
