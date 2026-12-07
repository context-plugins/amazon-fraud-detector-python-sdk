from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventIngestion(str, Enum):
    """If Enabled, Amazon Fraud Detector stores event data when you generate a prediction and uses that data to update
    calculated variables in near real-time. Amazon Fraud Detector uses this data, known as INGESTED_EVENTS, to train
    your model and improve fraud predictions."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


EventIngestionOrStr: TypeAlias = Annotated[EventIngestion | str, open_enum_validator(EventIngestion)]
