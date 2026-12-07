from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetBatchImportJobs(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_GET_BATCH_IMPORT_JOBS = "AWSHawksNestServiceFacade.GetBatchImportJobs"

    __str__ = str.__str__


XAmzTargetGetBatchImportJobsOrStr: TypeAlias = Annotated[
    XAmzTargetGetBatchImportJobs | str, open_enum_validator(XAmzTargetGetBatchImportJobs)
]
