from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutExternalModelErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutExternalModelError:
    def map(self, status_code: int, content: bytes) -> PutExternalModelErrorBody:
        match status_code:
            case 400 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_external_model_error_mapper: Final[ErrorMapper[PutExternalModelErrorBody]] = _PutExternalModelError()
