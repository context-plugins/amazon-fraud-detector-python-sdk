from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.unlabeled_events_treatment import UnlabeledEventsTreatmentOrStr


class LabelSchema(SdkBaseModel):
    label_mapper: Optional[dict[str, Any]] = Field(default=UNSET, alias="labelMapper")
    """The label mapper maps the Amazon Fraud Detector supported model classification labels (FRAUD, LEGIT) to the
    appropriate event type labels. For example, if "FRAUD" and "LEGIT" are Amazon Fraud Detector supported labels, this
    mapper could be: {"FRAUD" => ["0"], "LEGIT" => ["1"]} or {"FRAUD" => ["false"], "LEGIT" => ["true"]} or {"FRAUD" =>
    ["fraud", "abuse"], "LEGIT" => ["legit", "safe"]}. The value part of the mapper is a list, because you may have
    multiple label variants from your event type for a single Amazon Fraud Detector label."""

    unlabeled_events_treatment: Optional[UnlabeledEventsTreatmentOrStr] = Field(
        default=UNSET, alias="unlabeledEventsTreatment"
    )
    """The action to take for unlabeled events. Use IGNORE if you want the unlabeled events to be ignored. This is
    recommended when the majority of the events in the dataset are labeled. Use FRAUD if you want to categorize all
    unlabeled events as “Fraud”. This is recommended when most of the events in your dataset are fraudulent. Use LEGIT
    if you want to categorize all unlabeled events as “Legit”. This is recommended when most of the events in your
    dataset are legitimate. Use AUTO if you want Amazon Fraud Detector to decide how to use the unlabeled data. This is
    recommended when there is significant"""


class LabelSchemaDict(TypedDict):
    label_mapper: NotRequired[dict[str, Any]]
    unlabeled_events_treatment: NotRequired[UnlabeledEventsTreatmentOrStr]
