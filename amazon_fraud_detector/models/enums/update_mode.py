from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpdateMode(str, Enum):
    """The update mode (type). Use APPEND if you are adding elements to the list. Use REPLACE if you replacing existing
    elements in the list. Use REMOVE if you are removing elements from the list."""

    REPLACE = "REPLACE"
    APPEND = "APPEND"
    REMOVE = "REMOVE"

    __str__ = str.__str__


UpdateModeOrStr: TypeAlias = Annotated[UpdateMode | str, open_enum_validator(UpdateMode)]
