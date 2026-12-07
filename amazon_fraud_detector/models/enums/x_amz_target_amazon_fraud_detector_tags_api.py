from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonFraudDetectorTagsApi(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_LIST_TAGS_FOR_RESOURCE = "AWSHawksNestServiceFacade.ListTagsForResource"

    __str__ = str.__str__


XAmzTargetAmazonFraudDetectorTagsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonFraudDetectorTagsApi | str, open_enum_validator(XAmzTargetAmazonFraudDetectorTagsApi)
]
