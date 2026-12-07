from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonFraudDetectorBatchPredictionJobApi(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_CANCEL_BATCH_PREDICTION_JOB = "AWSHawksNestServiceFacade.CancelBatchPredictionJob"

    __str__ = str.__str__


XAmzTargetAmazonFraudDetectorBatchPredictionJobApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonFraudDetectorBatchPredictionJobApi | str,
    open_enum_validator(XAmzTargetAmazonFraudDetectorBatchPredictionJobApi),
]
