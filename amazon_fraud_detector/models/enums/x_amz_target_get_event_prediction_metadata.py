from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetEventPredictionMetadata(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_GET_EVENT_PREDICTION_METADATA = "AWSHawksNestServiceFacade.GetEventPredictionMetadata"

    __str__ = str.__str__


XAmzTargetGetEventPredictionMetadataOrStr: TypeAlias = Annotated[
    XAmzTargetGetEventPredictionMetadata | str, open_enum_validator(XAmzTargetGetEventPredictionMetadata)
]
