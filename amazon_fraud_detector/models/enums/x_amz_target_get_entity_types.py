from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetEntityTypes(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_GET_ENTITY_TYPES = "AWSHawksNestServiceFacade.GetEntityTypes"

    __str__ = str.__str__


XAmzTargetGetEntityTypesOrStr: TypeAlias = Annotated[
    XAmzTargetGetEntityTypes | str, open_enum_validator(XAmzTargetGetEntityTypes)
]
