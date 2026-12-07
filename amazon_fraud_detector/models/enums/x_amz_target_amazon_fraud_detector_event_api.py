from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonFraudDetectorEventApi(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_EVENT = "AWSHawksNestServiceFacade.DeleteEvent"

    __str__ = str.__str__


XAmzTargetAmazonFraudDetectorEventApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonFraudDetectorEventApi | str, open_enum_validator(XAmzTargetAmazonFraudDetectorEventApi)
]
