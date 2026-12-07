from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetDeleteEventsByEventTypeStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetDeleteEventsByEventTypeStatusError:
    def map(self, status_code: int, content: bytes) -> GetDeleteEventsByEventTypeStatusErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_delete_events_by_event_type_status_error_mapper: Final[
    ErrorMapper[GetDeleteEventsByEventTypeStatusErrorBody]
] = _GetDeleteEventsByEventTypeStatusError()
