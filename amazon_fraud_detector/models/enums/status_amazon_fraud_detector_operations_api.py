from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonFraudDetectorOperationsApi(str, Enum):
    """The new status. The only supported values are ACTIVE and INACTIVE"""

    DRAFT = "DRAFT"
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusAmazonFraudDetectorOperationsApiOrStr: TypeAlias = Annotated[
    StatusAmazonFraudDetectorOperationsApi | str, open_enum_validator(StatusAmazonFraudDetectorOperationsApi)
]
