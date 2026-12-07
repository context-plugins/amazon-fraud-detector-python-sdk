from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutEntityType(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_PUT_ENTITY_TYPE = "AWSHawksNestServiceFacade.PutEntityType"

    __str__ = str.__str__


XAmzTargetPutEntityTypeOrStr: TypeAlias = Annotated[
    XAmzTargetPutEntityType | str, open_enum_validator(XAmzTargetPutEntityType)
]
