from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrainingDataSourceModelVersionDetail(str, Enum):
    """The model version training data source."""

    EXTERNAL_EVENTS = "EXTERNAL_EVENTS"
    INGESTED_EVENTS = "INGESTED_EVENTS"

    __str__ = str.__str__


TrainingDataSourceModelVersionDetailOrStr: TypeAlias = Annotated[
    TrainingDataSourceModelVersionDetail | str, open_enum_validator(TrainingDataSourceModelVersionDetail)
]
