from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateDetectorVersionMetadataErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateDetectorVersionMetadataError:
    def map(self, status_code: int, content: bytes) -> UpdateDetectorVersionMetadataErrorBody:
        match status_code:
            case 400 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_detector_version_metadata_error_mapper: Final[
    ErrorMapper[UpdateDetectorVersionMetadataErrorBody]
] = _UpdateDetectorVersionMetadataError()
