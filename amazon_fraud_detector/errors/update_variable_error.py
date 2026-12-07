from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateVariableErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateVariableError:
    def map(self, status_code: int, content: bytes) -> UpdateVariableErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_variable_error_mapper: Final[ErrorMapper[UpdateVariableErrorBody]] = _UpdateVariableError()
