from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateDetectorVersionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateDetectorVersionError:
    def map(self, status_code: int, content: bytes) -> CreateDetectorVersionErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_detector_version_error_mapper: Final[ErrorMapper[CreateDetectorVersionErrorBody]] = _CreateDetectorVersionError()
