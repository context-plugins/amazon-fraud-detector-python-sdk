from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTarget(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_CANCEL_BATCH_IMPORT_JOB = "AWSHawksNestServiceFacade.CancelBatchImportJob"

    __str__ = str.__str__


XAmzTargetOrStr: TypeAlias = Annotated[XAmzTarget | str, open_enum_validator(XAmzTarget)]
