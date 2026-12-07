from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .uncertainty_range import UncertaintyRange, UncertaintyRangeDict


class OfiModelPerformance(SdkBaseModel):
    auc: Optional[float] = UNSET
    """The area under the curve (auc). This summarizes the total positive rate (tpr) and false positive rate (FPR)
    across all possible model score thresholds."""

    uncertainty_range: Optional[UncertaintyRange] = Field(default=UNSET, alias="uncertaintyRange")


class OfiModelPerformanceDict(TypedDict):
    auc: NotRequired[float]
    uncertainty_range: NotRequired[UncertaintyRangeDict]
