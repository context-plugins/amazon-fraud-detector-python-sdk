from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonFraudDetectorLabelsApi(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_LABEL = "AWSHawksNestServiceFacade.DeleteLabel"

    __str__ = str.__str__


XAmzTargetAmazonFraudDetectorLabelsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonFraudDetectorLabelsApi | str, open_enum_validator(XAmzTargetAmazonFraudDetectorLabelsApi)
]
