from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CancelBatchImportJobErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CancelBatchImportJobError:
    def map(self, status_code: int, content: bytes) -> CancelBatchImportJobErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


cancel_batch_import_job_error_mapper: Final[ErrorMapper[CancelBatchImportJobErrorBody]] = _CancelBatchImportJobError()
