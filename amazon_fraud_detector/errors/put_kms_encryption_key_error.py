from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutKmsEncryptionKeyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutKmsEncryptionKeyError:
    def map(self, status_code: int, content: bytes) -> PutKmsEncryptionKeyErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_kms_encryption_key_error_mapper: Final[ErrorMapper[PutKmsEncryptionKeyErrorBody]] = _PutKmsEncryptionKeyError()
