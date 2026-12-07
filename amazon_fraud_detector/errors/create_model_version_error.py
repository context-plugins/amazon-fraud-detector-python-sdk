from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateModelVersionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateModelVersionError:
    def map(self, status_code: int, content: bytes) -> CreateModelVersionErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_model_version_error_mapper: Final[ErrorMapper[CreateModelVersionErrorBody]] = _CreateModelVersionError()
