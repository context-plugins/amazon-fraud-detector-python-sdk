from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListEventPredictionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListEventPredictionsError:
    def map(self, status_code: int, content: bytes) -> ListEventPredictionsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_event_predictions_error_mapper: Final[ErrorMapper[ListEventPredictionsErrorBody]] = _ListEventPredictionsError()
