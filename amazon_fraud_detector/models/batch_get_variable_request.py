from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetVariableRequest(SdkBaseModel):
    names: list[str]
    """The list of variable names to get."""


class BatchGetVariableRequestDict(TypedDict):
    names: list[str]
