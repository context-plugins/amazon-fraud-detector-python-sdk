from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchCreateVariableErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchCreateVariableError:
    def map(self, status_code: int, content: bytes) -> BatchCreateVariableErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_create_variable_error_mapper: Final[ErrorMapper[BatchCreateVariableErrorBody]] = _BatchCreateVariableError()
