from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .allow_deny_list import AllowDenyList, AllowDenyListDict


class GetListsMetadataResult(SdkBaseModel):
    lists: Optional[list[AllowDenyList]] = UNSET
    """The metadata of the specified list or all lists under the account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next page token."""


class GetListsMetadataResultDict(TypedDict):
    lists: NotRequired[list[AllowDenyListDict]]
    next_token: NotRequired[str]
