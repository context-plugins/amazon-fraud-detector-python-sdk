from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceARN")
    """The ARN of the resource from which to remove the tag."""

    tag_keys: list[str] = Field(alias="tagKeys")
    """The resource ARN."""


class UntagResourceRequestDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
