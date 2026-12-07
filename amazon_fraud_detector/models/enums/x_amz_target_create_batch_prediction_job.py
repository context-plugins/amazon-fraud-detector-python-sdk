from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateBatchPredictionJob(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_BATCH_PREDICTION_JOB = "AWSHawksNestServiceFacade.CreateBatchPredictionJob"

    __str__ = str.__str__


XAmzTargetCreateBatchPredictionJobOrStr: TypeAlias = Annotated[
    XAmzTargetCreateBatchPredictionJob | str, open_enum_validator(XAmzTargetCreateBatchPredictionJob)
]
