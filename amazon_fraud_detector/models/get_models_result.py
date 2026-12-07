from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .model import Model, ModelDict


class GetModelsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next page token to be used in subsequent requests."""

    models: Optional[list[Model]] = UNSET
    """The array of models."""


class GetModelsResultDict(TypedDict):
    next_token: NotRequired[str]
    models: NotRequired[list[ModelDict]]
