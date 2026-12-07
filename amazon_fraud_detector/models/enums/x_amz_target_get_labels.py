from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetLabels(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_GET_LABELS = "AWSHawksNestServiceFacade.GetLabels"

    __str__ = str.__str__


XAmzTargetGetLabelsOrStr: TypeAlias = Annotated[XAmzTargetGetLabels | str, open_enum_validator(XAmzTargetGetLabels)]
