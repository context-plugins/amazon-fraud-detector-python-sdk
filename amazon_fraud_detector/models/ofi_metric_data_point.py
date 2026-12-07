from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OfiMetricDataPoint(SdkBaseModel):
    fpr: Optional[float] = UNSET
    """The false positive rate. This is the percentage of total legitimate events that are incorrectly predicted as
    fraud."""

    precision: Optional[float] = UNSET
    """The percentage of fraud events correctly predicted as fraudulent as compared to all events predicted as
    fraudulent."""

    tpr: Optional[float] = UNSET
    """The true positive rate. This is the percentage of total fraud the model detects. Also known as capture rate."""

    threshold: Optional[float] = UNSET
    """The model threshold that specifies an acceptable fraud capture rate. For example, a threshold of 500 means any
    model score 500 or above is labeled as fraud."""


class OfiMetricDataPointDict(TypedDict):
    fpr: NotRequired[float]
    precision: NotRequired[float]
    tpr: NotRequired[float]
    threshold: NotRequired[float]
