from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateModel(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_MODEL = "AWSHawksNestServiceFacade.UpdateModel"

    __str__ = str.__str__


XAmzTargetUpdateModelOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateModel | str, open_enum_validator(XAmzTargetUpdateModel)
]
