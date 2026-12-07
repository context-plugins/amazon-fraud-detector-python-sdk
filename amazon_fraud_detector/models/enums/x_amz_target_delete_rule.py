from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteRule(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_RULE = "AWSHawksNestServiceFacade.DeleteRule"

    __str__ = str.__str__


XAmzTargetDeleteRuleOrStr: TypeAlias = Annotated[XAmzTargetDeleteRule | str, open_enum_validator(XAmzTargetDeleteRule)]
