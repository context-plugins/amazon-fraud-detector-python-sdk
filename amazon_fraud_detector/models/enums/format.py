from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Format(str, Enum):
    """The format of the model input configuration. The format differs depending on if it is passed through to SageMaker
    or constructed by Amazon Fraud Detector."""

    TEXT_CSV = "TEXT_CSV"
    APPLICATION_JSON = "APPLICATION_JSON"

    __str__ = str.__str__


FormatOrStr: TypeAlias = Annotated[Format | str, open_enum_validator(Format)]
