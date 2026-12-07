from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleExecutionModeAmazonFraudDetectorOperationsApi(str, Enum):
    """The execution mode of the rule used for evaluating variable values."""

    ALL_MATCHED = "ALL_MATCHED"
    FIRST_MATCHED = "FIRST_MATCHED"

    __str__ = str.__str__


RuleExecutionModeAmazonFraudDetectorOperationsApiOrStr: TypeAlias = Annotated[
    RuleExecutionModeAmazonFraudDetectorOperationsApi | str,
    open_enum_validator(RuleExecutionModeAmazonFraudDetectorOperationsApi),
]
