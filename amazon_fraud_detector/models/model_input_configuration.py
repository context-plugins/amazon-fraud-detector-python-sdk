from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.format import FormatOrStr


class ModelInputConfiguration(SdkBaseModel):
    event_type_name: Optional[str] = Field(default=UNSET, alias="eventTypeName")
    """The event type name."""

    format: Optional[FormatOrStr] = UNSET
    """The format of the model input configuration. The format differs depending on if it is passed through to SageMaker
    or constructed by Amazon Fraud Detector."""

    use_event_variables: bool = Field(alias="useEventVariables")
    """The event variables."""

    json_input_template: Optional[str] = Field(default=UNSET, alias="jsonInputTemplate")
    """Template for constructing the JSON input-data sent to SageMaker. At event-evaluation, the placeholders for
    variable names in the template will be replaced with the variable values before being sent to SageMaker."""

    csv_input_template: Optional[str] = Field(default=UNSET, alias="csvInputTemplate")
    """Template for constructing the CSV input-data sent to SageMaker. At event-evaluation, the placeholders for
    variable-names in the template will be replaced with the variable values before being sent to SageMaker."""


class ModelInputConfigurationDict(TypedDict):
    event_type_name: NotRequired[str]
    format: NotRequired[FormatOrStr]
    use_event_variables: bool
    json_input_template: NotRequired[str]
    csv_input_template: NotRequired[str]
