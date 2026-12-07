from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status(str, Enum):
    """The status of the batch import job."""

    IN_PROGRESS_INITIALIZING = "IN_PROGRESS_INITIALIZING"
    IN_PROGRESS = "IN_PROGRESS"
    CANCEL_IN_PROGRESS = "CANCEL_IN_PROGRESS"
    CANCELED = "CANCELED"
    COMPLETE = "COMPLETE"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusOrStr: TypeAlias = Annotated[Status | str, open_enum_validator(Status)]
