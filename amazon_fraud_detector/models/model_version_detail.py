from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.model_type import ModelTypeOrStr
from .enums.training_data_source_model_version_detail import TrainingDataSourceModelVersionDetailOrStr
from .external_events_detail import ExternalEventsDetail, ExternalEventsDetailDict
from .ingested_events_detail import IngestedEventsDetail, IngestedEventsDetailDict
from .training_data_schema import TrainingDataSchema, TrainingDataSchemaDict
from .training_result import TrainingResult, TrainingResultDict
from .training_result_v2 import TrainingResultV2, TrainingResultV2Dict


class ModelVersionDetail(SdkBaseModel):
    model_id: Optional[str] = Field(default=UNSET, alias="modelId")
    """The model ID."""

    model_type: Optional[ModelTypeOrStr] = Field(default=UNSET, alias="modelType")
    """The model type."""

    model_version_number: Optional[str] = Field(default=UNSET, alias="modelVersionNumber")
    """The model version number."""

    status: Optional[str] = UNSET
    """The status of the model version."""

    training_data_source: Optional[TrainingDataSourceModelVersionDetailOrStr] = Field(
        default=UNSET, alias="trainingDataSource"
    )
    """The model version training data source."""

    training_data_schema: Optional[TrainingDataSchema] = Field(default=UNSET, alias="trainingDataSchema")
    external_events_detail: Optional[ExternalEventsDetail] = Field(default=UNSET, alias="externalEventsDetail")
    ingested_events_detail: Optional[IngestedEventsDetail] = Field(default=UNSET, alias="ingestedEventsDetail")
    training_result: Optional[TrainingResult] = Field(default=UNSET, alias="trainingResult")
    last_updated_time: Optional[str] = Field(default=UNSET, alias="lastUpdatedTime")
    """The timestamp when the model was last updated."""

    created_time: Optional[str] = Field(default=UNSET, alias="createdTime")
    """The timestamp when the model was created."""

    arn: Optional[str] = UNSET
    """The model version ARN."""

    training_result_v2: Optional[TrainingResultV2] = Field(default=UNSET, alias="trainingResultV2")


class ModelVersionDetailDict(TypedDict):
    model_id: NotRequired[str]
    model_type: NotRequired[ModelTypeOrStr]
    model_version_number: NotRequired[str]
    status: NotRequired[str]
    training_data_source: NotRequired[TrainingDataSourceModelVersionDetailOrStr]
    training_data_schema: NotRequired[TrainingDataSchemaDict]
    external_events_detail: NotRequired[ExternalEventsDetailDict]
    ingested_events_detail: NotRequired[IngestedEventsDetailDict]
    training_result: NotRequired[TrainingResultDict]
    last_updated_time: NotRequired[str]
    created_time: NotRequired[str]
    arn: NotRequired[str]
    training_result_v2: NotRequired[TrainingResultV2Dict]
