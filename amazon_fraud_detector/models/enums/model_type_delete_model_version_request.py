from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModelTypeDeleteModelVersionRequest(str, Enum):
    """The model type of the model version to delete."""

    ONLINE_FRAUD_INSIGHTS = "ONLINE_FRAUD_INSIGHTS"
    TRANSACTION_FRAUD_INSIGHTS = "TRANSACTION_FRAUD_INSIGHTS"
    ACCOUNT_TAKEOVER_INSIGHTS = "ACCOUNT_TAKEOVER_INSIGHTS"

    __str__ = str.__str__


ModelTypeDeleteModelVersionRequestOrStr: TypeAlias = Annotated[
    ModelTypeDeleteModelVersionRequest | str, open_enum_validator(ModelTypeDeleteModelVersionRequest)
]
