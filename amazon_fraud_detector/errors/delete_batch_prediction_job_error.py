from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteBatchPredictionJobErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteBatchPredictionJobError:
    def map(self, status_code: int, content: bytes) -> DeleteBatchPredictionJobErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_batch_prediction_job_error_mapper: Final[
    ErrorMapper[DeleteBatchPredictionJobErrorBody]
] = _DeleteBatchPredictionJobError()
