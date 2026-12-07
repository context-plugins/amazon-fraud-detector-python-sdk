from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeDetectorErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeDetectorError:
    def map(self, status_code: int, content: bytes) -> DescribeDetectorErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_detector_error_mapper: Final[ErrorMapper[DescribeDetectorErrorBody]] = _DescribeDetectorError()
