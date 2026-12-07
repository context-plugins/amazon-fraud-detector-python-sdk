from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteModel(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_MODEL = "AWSHawksNestServiceFacade.DeleteModel"

    __str__ = str.__str__


XAmzTargetDeleteModelOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteModel | str, open_enum_validator(XAmzTargetDeleteModel)
]
