from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_validation_message import FieldValidationMessage, FieldValidationMessageDict
from .file_validation_message import FileValidationMessage, FileValidationMessageDict


class DataValidationMetrics(SdkBaseModel):
    file_level_messages: Optional[list[FileValidationMessage]] = Field(default=UNSET, alias="fileLevelMessages")
    """The file-specific model training data validation messages."""

    field_level_messages: Optional[list[FieldValidationMessage]] = Field(default=UNSET, alias="fieldLevelMessages")
    """The field-specific model training validation messages."""


class DataValidationMetricsDict(TypedDict):
    file_level_messages: NotRequired[list[FileValidationMessageDict]]
    field_level_messages: NotRequired[list[FieldValidationMessageDict]]
