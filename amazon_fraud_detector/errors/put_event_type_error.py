from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutEventTypeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutEventTypeError:
    def map(self, status_code: int, content: bytes) -> PutEventTypeErrorBody:
        match status_code:
            case 400 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_event_type_error_mapper: Final[ErrorMapper[PutEventTypeErrorBody]] = _PutEventTypeError()
