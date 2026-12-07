from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonFraudDetectorDetectorsApi(str, Enum):
    """The detector version status."""

    DRAFT = "DRAFT"
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusAmazonFraudDetectorDetectorsApiOrStr: TypeAlias = Annotated[
    StatusAmazonFraudDetectorDetectorsApi | str, open_enum_validator(StatusAmazonFraudDetectorDetectorsApi)
]
