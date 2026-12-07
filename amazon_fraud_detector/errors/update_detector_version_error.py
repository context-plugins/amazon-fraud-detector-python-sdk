from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateDetectorVersionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateDetectorVersionError:
    def map(self, status_code: int, content: bytes) -> UpdateDetectorVersionErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_detector_version_error_mapper: Final[ErrorMapper[UpdateDetectorVersionErrorBody]] = _UpdateDetectorVersionError()
