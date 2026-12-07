from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteBatchPredictionJob(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_BATCH_PREDICTION_JOB = "AWSHawksNestServiceFacade.DeleteBatchPredictionJob"

    __str__ = str.__str__


XAmzTargetDeleteBatchPredictionJobOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteBatchPredictionJob | str, open_enum_validator(XAmzTargetDeleteBatchPredictionJob)
]
