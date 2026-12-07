from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModelType(str, Enum):
    """The model type."""

    ONLINE_FRAUD_INSIGHTS = "ONLINE_FRAUD_INSIGHTS"
    TRANSACTION_FRAUD_INSIGHTS = "TRANSACTION_FRAUD_INSIGHTS"
    ACCOUNT_TAKEOVER_INSIGHTS = "ACCOUNT_TAKEOVER_INSIGHTS"

    __str__ = str.__str__


ModelTypeOrStr: TypeAlias = Annotated[ModelType | str, open_enum_validator(ModelType)]
