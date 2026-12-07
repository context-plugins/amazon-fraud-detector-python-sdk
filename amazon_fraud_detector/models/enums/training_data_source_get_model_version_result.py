from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrainingDataSourceGetModelVersionResult(str, Enum):
    """The training data source."""

    EXTERNAL_EVENTS = "EXTERNAL_EVENTS"
    INGESTED_EVENTS = "INGESTED_EVENTS"

    __str__ = str.__str__


TrainingDataSourceGetModelVersionResultOrStr: TypeAlias = Annotated[
    TrainingDataSourceGetModelVersionResult | str, open_enum_validator(TrainingDataSourceGetModelVersionResult)
]
