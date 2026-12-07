from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EvaluatedExternalModel(SdkBaseModel):
    model_endpoint: Optional[str] = Field(default=UNSET, alias="modelEndpoint")
    """The endpoint of the external (Amazon Sagemaker) model."""

    use_event_variables: Optional[bool] = Field(default=UNSET, alias="useEventVariables")
    """Indicates whether event variables were used to generate predictions."""

    input_variables: Optional[dict[str, str]] = Field(default=UNSET, alias="inputVariables")
    """Input variables use for generating predictions."""

    output_variables: Optional[dict[str, str]] = Field(default=UNSET, alias="outputVariables")
    """Output variables."""


class EvaluatedExternalModelDict(TypedDict):
    model_endpoint: NotRequired[str]
    use_event_variables: NotRequired[bool]
    input_variables: NotRequired[dict[str, str]]
    output_variables: NotRequired[dict[str, str]]
