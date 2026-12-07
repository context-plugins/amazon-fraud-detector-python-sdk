from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.model_type import ModelTypeOrStr
from .enums.training_data_source_get_model_version_result import TrainingDataSourceGetModelVersionResultOrStr
from .external_events_detail import ExternalEventsDetail, ExternalEventsDetailDict
from .ingested_events_detail import IngestedEventsDetail, IngestedEventsDetailDict
from .training_data_schema import TrainingDataSchema, TrainingDataSchemaDict


class GetModelVersionResult(SdkBaseModel):
    model_id: Optional[str] = Field(default=UNSET, alias="modelId")
    """The model ID."""

    model_type: Optional[ModelTypeOrStr] = Field(default=UNSET, alias="modelType")
    """The model type."""

    model_version_number: Optional[str] = Field(default=UNSET, alias="modelVersionNumber")
    """The model version number."""

    training_data_source: Optional[TrainingDataSourceGetModelVersionResultOrStr] = Field(
        default=UNSET, alias="trainingDataSource"
    )
    """The training data source."""

    training_data_schema: Optional[TrainingDataSchema] = Field(default=UNSET, alias="trainingDataSchema")
    external_events_detail: Optional[ExternalEventsDetail] = Field(default=UNSET, alias="externalEventsDetail")
    ingested_events_detail: Optional[IngestedEventsDetail] = Field(default=UNSET, alias="ingestedEventsDetail")
    status: Optional[str] = UNSET
    """The model version status. Possible values are: TRAINING_IN_PROGRESS TRAINING_COMPLETE ACTIVATE_REQUESTED
    ACTIVATE_IN_PROGRESS ACTIVE INACTIVATE_REQUESTED INACTIVATE_IN_PROGRESS INACTIVE ERROR"""

    arn: Optional[str] = UNSET
    """The model version ARN."""


class GetModelVersionResultDict(TypedDict):
    model_id: NotRequired[str]
    model_type: NotRequired[ModelTypeOrStr]
    model_version_number: NotRequired[str]
    training_data_source: NotRequired[TrainingDataSourceGetModelVersionResultOrStr]
    training_data_schema: NotRequired[TrainingDataSchemaDict]
    external_events_detail: NotRequired[ExternalEventsDetailDict]
    ingested_events_detail: NotRequired[IngestedEventsDetailDict]
    status: NotRequired[str]
    arn: NotRequired[str]
