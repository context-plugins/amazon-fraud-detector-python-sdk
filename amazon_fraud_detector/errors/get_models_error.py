from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetModelsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetModelsError:
    def map(self, status_code: int, content: bytes) -> GetModelsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_models_error_mapper: Final[ErrorMapper[GetModelsErrorBody]] = _GetModelsError()
