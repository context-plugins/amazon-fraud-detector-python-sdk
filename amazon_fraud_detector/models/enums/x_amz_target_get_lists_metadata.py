from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetListsMetadata(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_GET_LISTS_METADATA = "AWSHawksNestServiceFacade.GetListsMetadata"

    __str__ = str.__str__


XAmzTargetGetListsMetadataOrStr: TypeAlias = Annotated[
    XAmzTargetGetListsMetadata | str, open_enum_validator(XAmzTargetGetListsMetadata)
]
