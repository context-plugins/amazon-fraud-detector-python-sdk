from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetExternalModelsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetExternalModelsError:
    def map(self, status_code: int, content: bytes) -> GetExternalModelsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_external_models_error_mapper: Final[ErrorMapper[GetExternalModelsErrorBody]] = _GetExternalModelsError()
