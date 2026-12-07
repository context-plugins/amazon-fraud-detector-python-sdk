from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .external_model_summary import ExternalModelSummary, ExternalModelSummaryDict


class ExternalModelOutputs(SdkBaseModel):
    external_model: Optional[ExternalModelSummary] = Field(default=UNSET, alias="externalModel")
    outputs: Optional[dict[str, str]] = UNSET
    """The fraud prediction scores from Amazon SageMaker model."""


class ExternalModelOutputsDict(TypedDict):
    external_model: NotRequired[ExternalModelSummaryDict]
    outputs: NotRequired[dict[str, str]]
