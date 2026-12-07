from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteEntityTypeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteEntityTypeError:
    def map(self, status_code: int, content: bytes) -> DeleteEntityTypeErrorBody:
        match status_code:
            case 400 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_entity_type_error_mapper: Final[ErrorMapper[DeleteEntityTypeErrorBody]] = _DeleteEntityTypeError()
