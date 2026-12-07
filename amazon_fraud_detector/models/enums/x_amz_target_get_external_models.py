from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetExternalModels(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_GET_EXTERNAL_MODELS = "AWSHawksNestServiceFacade.GetExternalModels"

    __str__ = str.__str__


XAmzTargetGetExternalModelsOrStr: TypeAlias = Annotated[
    XAmzTargetGetExternalModels | str, open_enum_validator(XAmzTargetGetExternalModels)
]
