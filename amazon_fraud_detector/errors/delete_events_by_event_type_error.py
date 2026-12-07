from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteEventsByEventTypeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteEventsByEventTypeError:
    def map(self, status_code: int, content: bytes) -> DeleteEventsByEventTypeErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_events_by_event_type_error_mapper: Final[
    ErrorMapper[DeleteEventsByEventTypeErrorBody]
] = _DeleteEventsByEventTypeError()
