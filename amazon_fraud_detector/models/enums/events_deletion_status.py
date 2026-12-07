from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventsDeletionStatus(str, Enum):
    """The deletion status."""

    IN_PROGRESS_INITIALIZING = "IN_PROGRESS_INITIALIZING"
    IN_PROGRESS = "IN_PROGRESS"
    CANCEL_IN_PROGRESS = "CANCEL_IN_PROGRESS"
    CANCELED = "CANCELED"
    COMPLETE = "COMPLETE"
    FAILED = "FAILED"

    __str__ = str.__str__


EventsDeletionStatusOrStr: TypeAlias = Annotated[EventsDeletionStatus | str, open_enum_validator(EventsDeletionStatus)]
