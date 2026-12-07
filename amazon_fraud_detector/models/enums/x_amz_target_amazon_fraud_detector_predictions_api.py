from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonFraudDetectorPredictionsApi(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_GET_EVENT_PREDICTION = "AWSHawksNestServiceFacade.GetEventPrediction"

    __str__ = str.__str__


XAmzTargetAmazonFraudDetectorPredictionsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonFraudDetectorPredictionsApi | str, open_enum_validator(XAmzTargetAmazonFraudDetectorPredictionsApi)
]
