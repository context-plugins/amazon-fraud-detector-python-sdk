from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .model_version_detail import ModelVersionDetail, ModelVersionDetailDict


class DescribeModelVersionsResult(SdkBaseModel):
    model_version_details: Optional[list[ModelVersionDetail]] = Field(default=UNSET, alias="modelVersionDetails")
    """The model version details."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token."""


class DescribeModelVersionsResultDict(TypedDict):
    model_version_details: NotRequired[list[ModelVersionDetailDict]]
    next_token: NotRequired[str]
