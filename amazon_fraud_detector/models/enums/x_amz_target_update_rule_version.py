from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateRuleVersion(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_UPDATE_RULE_VERSION = "AWSHawksNestServiceFacade.UpdateRuleVersion"

    __str__ = str.__str__


XAmzTargetUpdateRuleVersionOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateRuleVersion | str, open_enum_validator(XAmzTargetUpdateRuleVersion)
]
