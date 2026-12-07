from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListEventPredictions(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_LIST_EVENT_PREDICTIONS = "AWSHawksNestServiceFacade.ListEventPredictions"

    __str__ = str.__str__


XAmzTargetListEventPredictionsOrStr: TypeAlias = Annotated[
    XAmzTargetListEventPredictions | str, open_enum_validator(XAmzTargetListEventPredictions)
]
