from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateVariableErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateVariableError:
    def map(self, status_code: int, content: bytes) -> CreateVariableErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_variable_error_mapper: Final[ErrorMapper[CreateVariableErrorBody]] = _CreateVariableError()
