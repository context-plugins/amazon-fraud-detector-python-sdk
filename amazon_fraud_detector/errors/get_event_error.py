from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetEventErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetEventError:
    def map(self, status_code: int, content: bytes) -> GetEventErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_event_error_mapper: Final[ErrorMapper[GetEventErrorBody]] = _GetEventError()
