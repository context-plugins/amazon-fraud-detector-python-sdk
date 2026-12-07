from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataSourceCreateVariableRequest(str, Enum):
    """The source of the data."""

    EVENT = "EVENT"
    MODEL_SCORE = "MODEL_SCORE"
    EXTERNAL_MODEL_SCORE = "EXTERNAL_MODEL_SCORE"

    __str__ = str.__str__


DataSourceCreateVariableRequestOrStr: TypeAlias = Annotated[
    DataSourceCreateVariableRequest | str, open_enum_validator(DataSourceCreateVariableRequest)
]
