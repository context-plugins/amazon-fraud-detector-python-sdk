from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AtiMetricDataPoint(SdkBaseModel):
    cr: Optional[float] = UNSET
    """The challenge rate. This indicates the percentage of login events that the model recommends to challenge such as
    one-time password, multi-factor authentication, and investigations."""

    adr: Optional[float] = UNSET
    """The anomaly discovery rate. This metric quantifies the percentage of anomalies that can be detected by the model
    at the selected score threshold. A lower score threshold increases the percentage of anomalies captured by the
    model, but would also require challenging a larger percentage of login events, leading to a higher customer
    friction."""

    threshold: Optional[float] = UNSET
    """The model's threshold that specifies an acceptable fraud capture rate. For example, a threshold of 500 means any
    model score 500 or above is labeled as fraud."""

    atodr: Optional[float] = UNSET
    """The account takeover discovery rate. This metric quantifies the percentage of account compromise events that can
    be detected by the model at the selected score threshold. This metric is only available if 50 or more entities with
    at-least one labeled account takeover event is present in the ingested dataset."""


class AtiMetricDataPointDict(TypedDict):
    cr: NotRequired[float]
    adr: NotRequired[float]
    threshold: NotRequired[float]
    atodr: NotRequired[float]
