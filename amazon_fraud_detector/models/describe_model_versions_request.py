from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.model_type import ModelTypeOrStr


class DescribeModelVersionsRequest(SdkBaseModel):
    model_id: Optional[str] = Field(default=UNSET, alias="modelId")
    """The model ID."""

    model_version_number: Optional[str] = Field(default=UNSET, alias="modelVersionNumber")
    """The model version number."""

    model_type: Optional[ModelTypeOrStr] = Field(default=UNSET, alias="modelType")
    """The model type."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token from the previous results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return."""


class DescribeModelVersionsRequestDict(TypedDict):
    model_id: NotRequired[str]
    model_version_number: NotRequired[str]
    model_type: NotRequired[ModelTypeOrStr]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
