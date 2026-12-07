from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetKmsEncryptionKeyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetKmsEncryptionKeyError:
    def map(self, status_code: int, content: bytes) -> GetKmsEncryptionKeyErrorBody:
        match status_code:
            case 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_kms_encryption_key_error_mapper: Final[ErrorMapper[GetKmsEncryptionKeyErrorBody]] = _GetKmsEncryptionKeyError()
