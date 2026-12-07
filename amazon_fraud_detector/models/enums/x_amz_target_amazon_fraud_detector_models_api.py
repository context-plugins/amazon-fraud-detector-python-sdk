from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonFraudDetectorModelsApi(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_CREATE_MODEL = "AWSHawksNestServiceFacade.CreateModel"

    __str__ = str.__str__


XAmzTargetAmazonFraudDetectorModelsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonFraudDetectorModelsApi | str, open_enum_validator(XAmzTargetAmazonFraudDetectorModelsApi)
]
