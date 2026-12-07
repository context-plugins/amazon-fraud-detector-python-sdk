from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.model_endpoint_status import ModelEndpointStatusOrStr
from .enums.model_source import ModelSourceOrStr
from .model_input_configuration import ModelInputConfiguration, ModelInputConfigurationDict
from .model_output_configuration import ModelOutputConfiguration, ModelOutputConfigurationDict


class ExternalModel(SdkBaseModel):
    model_endpoint: Optional[str] = Field(default=UNSET, alias="modelEndpoint")
    """The Amazon SageMaker model endpoints."""

    model_source: Optional[ModelSourceOrStr] = Field(default=UNSET, alias="modelSource")
    """The source of the model."""

    invoke_model_endpoint_role_arn: Optional[str] = Field(default=UNSET, alias="invokeModelEndpointRoleArn")
    """The role used to invoke the model."""

    input_configuration: Optional[ModelInputConfiguration] = Field(default=UNSET, alias="inputConfiguration")
    output_configuration: Optional[ModelOutputConfiguration] = Field(default=UNSET, alias="outputConfiguration")
    model_endpoint_status: Optional[ModelEndpointStatusOrStr] = Field(default=UNSET, alias="modelEndpointStatus")
    """The Amazon Fraud Detector status for the external model endpoint"""

    last_updated_time: Optional[str] = Field(default=UNSET, alias="lastUpdatedTime")
    """Timestamp of when the model was last updated."""

    created_time: Optional[str] = Field(default=UNSET, alias="createdTime")
    """Timestamp of when the model was last created."""

    arn: Optional[str] = UNSET
    """The model ARN."""


class ExternalModelDict(TypedDict):
    model_endpoint: NotRequired[str]
    model_source: NotRequired[ModelSourceOrStr]
    invoke_model_endpoint_role_arn: NotRequired[str]
    input_configuration: NotRequired[ModelInputConfigurationDict]
    output_configuration: NotRequired[ModelOutputConfigurationDict]
    model_endpoint_status: NotRequired[ModelEndpointStatusOrStr]
    last_updated_time: NotRequired[str]
    created_time: NotRequired[str]
    arn: NotRequired[str]
