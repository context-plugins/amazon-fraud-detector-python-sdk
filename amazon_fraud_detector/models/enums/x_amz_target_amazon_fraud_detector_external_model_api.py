from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonFraudDetectorExternalModelApi(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_DELETE_EXTERNAL_MODEL = "AWSHawksNestServiceFacade.DeleteExternalModel"

    __str__ = str.__str__


XAmzTargetAmazonFraudDetectorExternalModelApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonFraudDetectorExternalModelApi | str,
    open_enum_validator(XAmzTargetAmazonFraudDetectorExternalModelApi),
]
