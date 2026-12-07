from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .label_schema import LabelSchema, LabelSchemaDict


class TrainingDataSchema(SdkBaseModel):
    model_variables: list[str] = Field(alias="modelVariables")
    """The training data schema variables."""

    label_schema: Optional[LabelSchema] = Field(default=UNSET, alias="labelSchema")


class TrainingDataSchemaDict(TypedDict):
    model_variables: list[str]
    label_schema: NotRequired[LabelSchemaDict]
