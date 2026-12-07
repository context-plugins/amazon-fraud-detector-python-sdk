from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_prediction import BatchPrediction, BatchPredictionDict


class GetBatchPredictionJobsResult(SdkBaseModel):
    batch_predictions: Optional[list[BatchPrediction]] = Field(default=UNSET, alias="batchPredictions")
    """An array containing the details of each batch prediction job."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token for the subsequent request."""


class GetBatchPredictionJobsResultDict(TypedDict):
    batch_predictions: NotRequired[list[BatchPredictionDict]]
    next_token: NotRequired[str]
