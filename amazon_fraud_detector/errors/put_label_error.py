from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutLabelErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutLabelError:
    def map(self, status_code: int, content: bytes) -> PutLabelErrorBody:
        match status_code:
            case 400 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_label_error_mapper: Final[ErrorMapper[PutLabelErrorBody]] = _PutLabelError()
