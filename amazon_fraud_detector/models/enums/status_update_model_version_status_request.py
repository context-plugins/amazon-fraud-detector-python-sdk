from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateModelVersionStatusRequest(str, Enum):
    """The model version status."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    TRAINING_CANCELLED = "TRAINING_CANCELLED"

    __str__ = str.__str__


StatusUpdateModelVersionStatusRequestOrStr: TypeAlias = Annotated[
    StatusUpdateModelVersionStatusRequest | str, open_enum_validator(StatusUpdateModelVersionStatusRequest)
]
