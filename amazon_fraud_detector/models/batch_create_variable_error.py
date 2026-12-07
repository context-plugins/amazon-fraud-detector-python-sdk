from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchCreateVariableError(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name."""

    code: Optional[int] = UNSET
    """The error code."""

    message: Optional[str] = UNSET
    """The error message."""


class BatchCreateVariableErrorDict(TypedDict):
    name: NotRequired[str]
    code: NotRequired[int]
    message: NotRequired[str]
