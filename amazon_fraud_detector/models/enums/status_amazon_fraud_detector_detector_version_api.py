from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonFraudDetectorDetectorVersionApi(str, Enum):
    """The status of the detector version."""

    DRAFT = "DRAFT"
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusAmazonFraudDetectorDetectorVersionApiOrStr: TypeAlias = Annotated[
    StatusAmazonFraudDetectorDetectorVersionApi | str, open_enum_validator(StatusAmazonFraudDetectorDetectorVersionApi)
]
