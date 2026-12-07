from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetOutcomesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetOutcomesError:
    def map(self, status_code: int, content: bytes) -> GetOutcomesErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_outcomes_error_mapper: Final[ErrorMapper[GetOutcomesErrorBody]] = _GetOutcomesError()
