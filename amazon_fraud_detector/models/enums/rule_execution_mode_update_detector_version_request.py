from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleExecutionModeUpdateDetectorVersionRequest(str, Enum):
    """The rule execution mode to add to the detector. If you specify FIRST_MATCHED, Amazon Fraud Detector evaluates
    rules sequentially, first to last, stopping at the first matched rule. Amazon Fraud dectector then provides the
    outcomes for that single rule. If you specifiy ALL_MATCHED, Amazon Fraud Detector evaluates all rules and returns
    the outcomes for all matched rules. You can define and edit the rule mode at the detector version level, when it is
    in draft status. The default behavior is FIRST_MATCHED."""

    ALL_MATCHED = "ALL_MATCHED"
    FIRST_MATCHED = "FIRST_MATCHED"

    __str__ = str.__str__


RuleExecutionModeUpdateDetectorVersionRequestOrStr: TypeAlias = Annotated[
    RuleExecutionModeUpdateDetectorVersionRequest | str,
    open_enum_validator(RuleExecutionModeUpdateDetectorVersionRequest),
]
