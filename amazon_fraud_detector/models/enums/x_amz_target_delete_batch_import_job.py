from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteBatchImportJob(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_BATCH_IMPORT_JOB = "AWSHawksNestServiceFacade.DeleteBatchImportJob"

    __str__ = str.__str__


XAmzTargetDeleteBatchImportJobOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteBatchImportJob | str, open_enum_validator(XAmzTargetDeleteBatchImportJob)
]
