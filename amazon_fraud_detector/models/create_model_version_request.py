from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.model_type import ModelTypeOrStr
from .enums.training_data_source import TrainingDataSourceOrStr
from .external_events_detail import ExternalEventsDetail, ExternalEventsDetailDict
from .ingested_events_detail import IngestedEventsDetail, IngestedEventsDetailDict
from .tag_model import TagModel, TagModelDict
from .training_data_schema import TrainingDataSchema, TrainingDataSchemaDict


class CreateModelVersionRequest(SdkBaseModel):
    model_id: str = Field(alias="modelId")
    """The model ID."""

    model_type: ModelTypeOrStr = Field(alias="modelType")
    """The model type."""

    training_data_source: TrainingDataSourceOrStr = Field(alias="trainingDataSource")
    """The training data source location in Amazon S3."""

    training_data_schema: TrainingDataSchema = Field(alias="trainingDataSchema")
    external_events_detail: Optional[ExternalEventsDetail] = Field(default=UNSET, alias="externalEventsDetail")
    ingested_events_detail: Optional[IngestedEventsDetail] = Field(default=UNSET, alias="ingestedEventsDetail")
    tags: Optional[list[TagModel]] = UNSET
    """A collection of key and value pairs."""


class CreateModelVersionRequestDict(TypedDict):
    model_id: str
    model_type: ModelTypeOrStr
    training_data_source: TrainingDataSourceOrStr
    training_data_schema: TrainingDataSchemaDict
    external_events_detail: NotRequired[ExternalEventsDetailDict]
    ingested_events_detail: NotRequired[IngestedEventsDetailDict]
    tags: NotRequired[list[TagModelDict]]
