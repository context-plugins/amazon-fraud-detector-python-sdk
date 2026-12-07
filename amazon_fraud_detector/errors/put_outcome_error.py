from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutOutcomeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutOutcomeError:
    def map(self, status_code: int, content: bytes) -> PutOutcomeErrorBody:
        match status_code:
            case 400 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_outcome_error_mapper: Final[ErrorMapper[PutOutcomeErrorBody]] = _PutOutcomeError()
