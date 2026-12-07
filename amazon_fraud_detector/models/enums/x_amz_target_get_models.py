from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetModels(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_GET_MODELS = "AWSHawksNestServiceFacade.GetModels"

    __str__ = str.__str__


XAmzTargetGetModelsOrStr: TypeAlias = Annotated[XAmzTargetGetModels | str, open_enum_validator(XAmzTargetGetModels)]
