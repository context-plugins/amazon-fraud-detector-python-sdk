from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FilterCondition(SdkBaseModel):
    value: Optional[str] = UNSET
    """A statement containing a resource property and a value to specify filter condition."""


class FilterConditionDict(TypedDict):
    value: NotRequired[str]
