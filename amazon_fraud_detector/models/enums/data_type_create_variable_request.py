from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataTypeCreateVariableRequest(str, Enum):
    """The data type of the variable."""

    STRING = "STRING"
    INTEGER = "INTEGER"
    FLOAT = "FLOAT"
    BOOLEAN = "BOOLEAN"
    DATETIME = "DATETIME"

    __str__ = str.__str__


DataTypeCreateVariableRequestOrStr: TypeAlias = Annotated[
    DataTypeCreateVariableRequest | str, open_enum_validator(DataTypeCreateVariableRequest)
]
