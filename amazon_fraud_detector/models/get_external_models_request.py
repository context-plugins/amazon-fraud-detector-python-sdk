from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetExternalModelsRequest(SdkBaseModel):
    model_endpoint: Optional[str] = Field(default=UNSET, alias="modelEndpoint")
    """The Amazon SageMaker model endpoint."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next page token for the request."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of objects to return for the request."""


class GetExternalModelsRequestDict(TypedDict):
    model_endpoint: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
