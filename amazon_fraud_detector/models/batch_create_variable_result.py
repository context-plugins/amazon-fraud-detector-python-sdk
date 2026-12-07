from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_create_variable_error import BatchCreateVariableError, BatchCreateVariableErrorDict


class BatchCreateVariableResult(SdkBaseModel):
    errors: Optional[list[BatchCreateVariableError]] = UNSET
    """Provides the errors for the BatchCreateVariable request."""


class BatchCreateVariableResultDict(TypedDict):
    errors: NotRequired[list[BatchCreateVariableErrorDict]]
