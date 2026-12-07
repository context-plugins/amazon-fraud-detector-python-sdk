from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonFraudDetectorRulesApi(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_RULE = "AWSHawksNestServiceFacade.CreateRule"

    __str__ = str.__str__


XAmzTargetAmazonFraudDetectorRulesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonFraudDetectorRulesApi | str, open_enum_validator(XAmzTargetAmazonFraudDetectorRulesApi)
]
