from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonFraudDetectorOutcomeApi(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_OUTCOME = "AWSHawksNestServiceFacade.DeleteOutcome"

    __str__ = str.__str__


XAmzTargetAmazonFraudDetectorOutcomeApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonFraudDetectorOutcomeApi | str, open_enum_validator(XAmzTargetAmazonFraudDetectorOutcomeApi)
]
