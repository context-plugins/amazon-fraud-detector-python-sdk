from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UncertaintyRange(SdkBaseModel):
    lower_bound_value: float = Field(alias="lowerBoundValue")
    """The lower bound value of the area under curve (auc)."""

    upper_bound_value: float = Field(alias="upperBoundValue")
    """The upper bound value of the area under curve (auc)."""


class UncertaintyRangeDict(TypedDict):
    lower_bound_value: float
    upper_bound_value: float
