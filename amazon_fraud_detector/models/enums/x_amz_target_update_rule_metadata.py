from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateRuleMetadata(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_RULE_METADATA = "AWSHawksNestServiceFacade.UpdateRuleMetadata"

    __str__ = str.__str__


XAmzTargetUpdateRuleMetadataOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateRuleMetadata | str, open_enum_validator(XAmzTargetUpdateRuleMetadata)
]
