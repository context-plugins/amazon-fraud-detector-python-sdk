from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrainingDataSource(str, Enum):
    """The training data source location in Amazon S3."""

    EXTERNAL_EVENTS = "EXTERNAL_EVENTS"
    INGESTED_EVENTS = "INGESTED_EVENTS"

    __str__ = str.__str__


TrainingDataSourceOrStr: TypeAlias = Annotated[TrainingDataSource | str, open_enum_validator(TrainingDataSource)]
