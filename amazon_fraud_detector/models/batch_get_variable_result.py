from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_get_variable_error import BatchGetVariableError, BatchGetVariableErrorDict
from .variable import Variable, VariableDict


class BatchGetVariableResult(SdkBaseModel):
    variables: Optional[list[Variable]] = UNSET
    """The returned variables."""

    errors: Optional[list[BatchGetVariableError]] = UNSET
    """The errors from the request."""


class BatchGetVariableResultDict(TypedDict):
    variables: NotRequired[list[VariableDict]]
    errors: NotRequired[list[BatchGetVariableErrorDict]]
