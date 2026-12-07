from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatModelOutputConfiguration(str, Enum):
    """The format of the model output configuration."""

    TEXT_CSV = "TEXT_CSV"
    APPLICATION_JSONLINES = "APPLICATION_JSONLINES"

    __str__ = str.__str__


FormatModelOutputConfigurationOrStr: TypeAlias = Annotated[
    FormatModelOutputConfiguration | str, open_enum_validator(FormatModelOutputConfiguration)
]
