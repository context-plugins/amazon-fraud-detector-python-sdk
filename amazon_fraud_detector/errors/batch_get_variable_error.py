from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchGetVariableErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchGetVariableError:
    def map(self, status_code: int, content: bytes) -> BatchGetVariableErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_get_variable_error_mapper: Final[ErrorMapper[BatchGetVariableErrorBody]] = _BatchGetVariableError()
