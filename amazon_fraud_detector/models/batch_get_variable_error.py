from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchGetVariableError(SdkBaseModel):
    name: Optional[str] = UNSET
    """The error name."""

    code: Optional[int] = UNSET
    """The error code."""

    message: Optional[str] = UNSET
    """The error message."""


class BatchGetVariableErrorDict(TypedDict):
    name: NotRequired[str]
    code: NotRequired[int]
    message: NotRequired[str]
