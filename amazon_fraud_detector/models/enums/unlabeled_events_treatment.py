from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UnlabeledEventsTreatment(str, Enum):
    """The action to take for unlabeled events. Use IGNORE if you want the unlabeled events to be ignored. This is
    recommended when the majority of the events in the dataset are labeled. Use FRAUD if you want to categorize all
    unlabeled events as “Fraud”. This is recommended when most of the events in your dataset are fraudulent. Use LEGIT
    if you want to categorize all unlabeled events as “Legit”. This is recommended when most of the events in your
    dataset are legitimate. Use AUTO if you want Amazon Fraud Detector to decide how to use the unlabeled data. This is
    recommended when there is significant"""

    IGNORE = "IGNORE"
    FRAUD = "FRAUD"
    LEGIT = "LEGIT"
    AUTO = "AUTO"

    __str__ = str.__str__


UnlabeledEventsTreatmentOrStr: TypeAlias = Annotated[
    UnlabeledEventsTreatment | str, open_enum_validator(UnlabeledEventsTreatment)
]
