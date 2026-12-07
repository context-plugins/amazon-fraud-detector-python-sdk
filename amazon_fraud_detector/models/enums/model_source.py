from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModelSource(str, Enum):
    """The source of the model."""

    SAGEMAKER = "SAGEMAKER"

    __str__ = str.__str__


ModelSourceOrStr: TypeAlias = Annotated[ModelSource | str, open_enum_validator(ModelSource)]
