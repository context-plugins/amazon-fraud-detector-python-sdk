from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateListErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateListError:
    def map(self, status_code: int, content: bytes) -> CreateListErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_list_error_mapper: Final[ErrorMapper[CreateListErrorBody]] = _CreateListError()
