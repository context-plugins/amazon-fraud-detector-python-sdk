from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutOutcome(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_PUT_OUTCOME = "AWSHawksNestServiceFacade.PutOutcome"

    __str__ = str.__str__


XAmzTargetPutOutcomeOrStr: TypeAlias = Annotated[XAmzTargetPutOutcome | str, open_enum_validator(XAmzTargetPutOutcome)]
