from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetBatchPredictionJobs(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_GET_BATCH_PREDICTION_JOBS = "AWSHawksNestServiceFacade.GetBatchPredictionJobs"

    __str__ = str.__str__


XAmzTargetGetBatchPredictionJobsOrStr: TypeAlias = Annotated[
    XAmzTargetGetBatchPredictionJobs | str, open_enum_validator(XAmzTargetGetBatchPredictionJobs)
]
