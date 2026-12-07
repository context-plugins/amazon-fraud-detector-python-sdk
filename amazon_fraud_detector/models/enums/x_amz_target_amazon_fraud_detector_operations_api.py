from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonFraudDetectorOperationsApi(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_GET_DELETE_EVENTS_BY_EVENT_TYPE_STATUS = "AWSHawksNestServiceFacade.GetDeleteEventsByEventTypeStatus"

    __str__ = str.__str__


XAmzTargetAmazonFraudDetectorOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonFraudDetectorOperationsApi | str, open_enum_validator(XAmzTargetAmazonFraudDetectorOperationsApi)
]
