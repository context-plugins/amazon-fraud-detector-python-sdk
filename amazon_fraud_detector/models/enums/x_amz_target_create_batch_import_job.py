from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateBatchImportJob(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_BATCH_IMPORT_JOB = "AWSHawksNestServiceFacade.CreateBatchImportJob"

    __str__ = str.__str__


XAmzTargetCreateBatchImportJobOrStr: TypeAlias = Annotated[
    XAmzTargetCreateBatchImportJob | str, open_enum_validator(XAmzTargetCreateBatchImportJob)
]
