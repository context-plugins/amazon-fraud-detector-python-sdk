from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteExternalModelRequest(SdkBaseModel):
    model_endpoint: str = Field(alias="modelEndpoint")
    """The endpoint of the Amazon Sagemaker model to delete."""


class DeleteExternalModelRequestDict(TypedDict):
    model_endpoint: str
