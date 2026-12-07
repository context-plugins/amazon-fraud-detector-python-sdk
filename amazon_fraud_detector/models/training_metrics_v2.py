from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ati_training_metrics_value import AtiTrainingMetricsValue, AtiTrainingMetricsValueDict
from .ofi_training_metrics_value import OfiTrainingMetricsValue, OfiTrainingMetricsValueDict
from .tfi_training_metrics_value import TfiTrainingMetricsValue, TfiTrainingMetricsValueDict


class TrainingMetricsV2(SdkBaseModel):
    ofi: Optional[OfiTrainingMetricsValue] = UNSET
    tfi: Optional[TfiTrainingMetricsValue] = UNSET
    ati: Optional[AtiTrainingMetricsValue] = UNSET


class TrainingMetricsV2Dict(TypedDict):
    ofi: NotRequired[OfiTrainingMetricsValueDict]
    tfi: NotRequired[TfiTrainingMetricsValueDict]
    ati: NotRequired[AtiTrainingMetricsValueDict]
