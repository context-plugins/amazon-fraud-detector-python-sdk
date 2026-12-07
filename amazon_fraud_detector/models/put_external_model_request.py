from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.model_endpoint_status_put_external_model_request import ModelEndpointStatusPutExternalModelRequestOrStr
from .model_input_configuration import ModelInputConfiguration, ModelInputConfigurationDict
from .model_output_configuration import ModelOutputConfiguration, ModelOutputConfigurationDict
from .tag_model import TagModel, TagModelDict


class PutExternalModelRequest(SdkBaseModel):
    model_endpoint: str = Field(alias="modelEndpoint")
    """The model endpoints name."""

    model_source: Literal["SAGEMAKER"] = Field(default="SAGEMAKER", alias="modelSource")
    """The source of the model."""

    invoke_model_endpoint_role_arn: str = Field(alias="invokeModelEndpointRoleArn")
    """The IAM role used to invoke the model endpoint."""

    input_configuration: ModelInputConfiguration = Field(alias="inputConfiguration")
    output_configuration: ModelOutputConfiguration = Field(alias="outputConfiguration")
    model_endpoint_status: ModelEndpointStatusPutExternalModelRequestOrStr = Field(alias="modelEndpointStatus")
    """The model endpoint’s status in Amazon Fraud Detector."""

    tags: Optional[list[TagModel]] = UNSET
    """A collection of key and value pairs."""


class PutExternalModelRequestDict(TypedDict):
    model_endpoint: str
    model_source: Literal["SAGEMAKER"]
    invoke_model_endpoint_role_arn: str
    input_configuration: ModelInputConfigurationDict
    output_configuration: ModelOutputConfigurationDict
    model_endpoint_status: ModelEndpointStatusPutExternalModelRequestOrStr
    tags: NotRequired[list[TagModelDict]]
