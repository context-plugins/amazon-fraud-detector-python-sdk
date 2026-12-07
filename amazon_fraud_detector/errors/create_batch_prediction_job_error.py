from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateBatchPredictionJobErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateBatchPredictionJobError:
    def map(self, status_code: int, content: bytes) -> CreateBatchPredictionJobErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_batch_prediction_job_error_mapper: Final[
    ErrorMapper[CreateBatchPredictionJobErrorBody]
] = _CreateBatchPredictionJobError()
