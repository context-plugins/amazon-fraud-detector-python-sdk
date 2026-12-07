from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteEventTypeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteEventTypeError:
    def map(self, status_code: int, content: bytes) -> DeleteEventTypeErrorBody:
        match status_code:
            case 400 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_event_type_error_mapper: Final[ErrorMapper[DeleteEventTypeErrorBody]] = _DeleteEventTypeError()
