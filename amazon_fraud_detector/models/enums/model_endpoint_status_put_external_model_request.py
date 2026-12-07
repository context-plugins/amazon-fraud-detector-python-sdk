from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModelEndpointStatusPutExternalModelRequest(str, Enum):
    """The model endpoint’s status in Amazon Fraud Detector."""

    ASSOCIATED = "ASSOCIATED"
    DISSOCIATED = "DISSOCIATED"

    __str__ = str.__str__


ModelEndpointStatusPutExternalModelRequestOrStr: TypeAlias = Annotated[
    ModelEndpointStatusPutExternalModelRequest | str, open_enum_validator(ModelEndpointStatusPutExternalModelRequest)
]
