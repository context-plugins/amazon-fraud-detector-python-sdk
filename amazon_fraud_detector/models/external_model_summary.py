from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.model_source import ModelSourceOrStr


class ExternalModelSummary(SdkBaseModel):
    model_endpoint: Optional[str] = Field(default=UNSET, alias="modelEndpoint")
    """The endpoint of the Amazon SageMaker model."""

    model_source: Optional[ModelSourceOrStr] = Field(default=UNSET, alias="modelSource")
    """The source of the model."""


class ExternalModelSummaryDict(TypedDict):
    model_endpoint: NotRequired[str]
    model_source: NotRequired[ModelSourceOrStr]
