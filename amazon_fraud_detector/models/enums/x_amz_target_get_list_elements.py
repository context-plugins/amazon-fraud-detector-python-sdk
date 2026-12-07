from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetListElements(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_GET_LIST_ELEMENTS = "AWSHawksNestServiceFacade.GetListElements"

    __str__ = str.__str__


XAmzTargetGetListElementsOrStr: TypeAlias = Annotated[
    XAmzTargetGetListElements | str, open_enum_validator(XAmzTargetGetListElements)
]
