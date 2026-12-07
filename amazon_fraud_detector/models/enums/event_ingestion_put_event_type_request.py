from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventIngestionPutEventTypeRequest(str, Enum):
    """Specifies if ingestion is enabled or disabled."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


EventIngestionPutEventTypeRequestOrStr: TypeAlias = Annotated[
    EventIngestionPutEventTypeRequest | str, open_enum_validator(EventIngestionPutEventTypeRequest)
]
