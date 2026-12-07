from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModelEndpointStatus(str, Enum):
    """The Amazon Fraud Detector status for the external model endpoint"""

    ASSOCIATED = "ASSOCIATED"
    DISSOCIATED = "DISSOCIATED"

    __str__ = str.__str__


ModelEndpointStatusOrStr: TypeAlias = Annotated[ModelEndpointStatus | str, open_enum_validator(ModelEndpointStatus)]
