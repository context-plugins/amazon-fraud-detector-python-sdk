from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SendEventErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SendEventError:
    def map(self, status_code: int, content: bytes) -> SendEventErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


send_event_error_mapper: Final[ErrorMapper[SendEventErrorBody]] = _SendEventError()
