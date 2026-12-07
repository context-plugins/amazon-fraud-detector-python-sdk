from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonFraudDetectorBatchPredictionJobApi(str, Enum):
    """The batch prediction status."""

    IN_PROGRESS_INITIALIZING = "IN_PROGRESS_INITIALIZING"
    IN_PROGRESS = "IN_PROGRESS"
    CANCEL_IN_PROGRESS = "CANCEL_IN_PROGRESS"
    CANCELED = "CANCELED"
    COMPLETE = "COMPLETE"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAmazonFraudDetectorBatchPredictionJobApiOrStr: TypeAlias = Annotated[
    StatusAmazonFraudDetectorBatchPredictionJobApi | str,
    open_enum_validator(StatusAmazonFraudDetectorBatchPredictionJobApi),
]
