from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataSource(str, Enum):
    """The data source of the variable."""

    EVENT = "EVENT"
    MODEL_SCORE = "MODEL_SCORE"
    EXTERNAL_MODEL_SCORE = "EXTERNAL_MODEL_SCORE"

    __str__ = str.__str__


DataSourceOrStr: TypeAlias = Annotated[DataSource | str, open_enum_validator(DataSource)]
