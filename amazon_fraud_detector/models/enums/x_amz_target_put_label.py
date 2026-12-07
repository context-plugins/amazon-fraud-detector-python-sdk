from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutLabel(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_PUT_LABEL = "AWSHawksNestServiceFacade.PutLabel"

    __str__ = str.__str__


XAmzTargetPutLabelOrStr: TypeAlias = Annotated[XAmzTargetPutLabel | str, open_enum_validator(XAmzTargetPutLabel)]
