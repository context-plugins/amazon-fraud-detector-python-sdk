from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModelEndpointDataBlob(SdkBaseModel):
    byte_buffer: Optional[str] = Field(default=UNSET, alias="byteBuffer")
    """The byte buffer of the Amazon SageMaker model endpoint input data blob."""

    content_type: Optional[str] = Field(default=UNSET, alias="contentType")
    """The content type of the Amazon SageMaker model endpoint input data blob."""


class ModelEndpointDataBlobDict(TypedDict):
    byte_buffer: NotRequired[str]
    content_type: NotRequired[str]
