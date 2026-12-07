from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.model_type import ModelTypeOrStr
from .external_events_detail import ExternalEventsDetail, ExternalEventsDetailDict
from .ingested_events_detail import IngestedEventsDetail, IngestedEventsDetailDict
from .tag_model import TagModel, TagModelDict


class UpdateModelVersionRequest(SdkBaseModel):
    model_id: str = Field(alias="modelId")
    """The model ID."""

    model_type: ModelTypeOrStr = Field(alias="modelType")
    """The model type."""

    major_version_number: str = Field(alias="majorVersionNumber")
    """The major version number."""

    external_events_detail: Optional[ExternalEventsDetail] = Field(default=UNSET, alias="externalEventsDetail")
    ingested_events_detail: Optional[IngestedEventsDetail] = Field(default=UNSET, alias="ingestedEventsDetail")
    tags: Optional[list[TagModel]] = UNSET
    """A collection of key and value pairs."""


class UpdateModelVersionRequestDict(TypedDict):
    model_id: str
    model_type: ModelTypeOrStr
    major_version_number: str
    external_events_detail: NotRequired[ExternalEventsDetailDict]
    ingested_events_detail: NotRequired[IngestedEventsDetailDict]
    tags: NotRequired[list[TagModelDict]]
