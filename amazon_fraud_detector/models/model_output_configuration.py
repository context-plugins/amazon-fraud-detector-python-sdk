from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.format_model_output_configuration import FormatModelOutputConfigurationOrStr


class ModelOutputConfiguration(SdkBaseModel):
    format: FormatModelOutputConfigurationOrStr
    """The format of the model output configuration."""

    json_key_to_variable_map: Optional[dict[str, str]] = Field(default=UNSET, alias="jsonKeyToVariableMap")
    """A map of JSON keys in response from SageMaker to the Amazon Fraud Detector variables."""

    csv_index_to_variable_map: Optional[dict[str, str]] = Field(default=UNSET, alias="csvIndexToVariableMap")
    """A map of CSV index values in the SageMaker response to the Amazon Fraud Detector variables."""


class ModelOutputConfigurationDict(TypedDict):
    format: FormatModelOutputConfigurationOrStr
    json_key_to_variable_map: NotRequired[dict[str, str]]
    csv_index_to_variable_map: NotRequired[dict[str, str]]
