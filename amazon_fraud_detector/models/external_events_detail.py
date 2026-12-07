from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExternalEventsDetail(SdkBaseModel):
    data_location: str = Field(alias="dataLocation")
    """The Amazon S3 bucket location for the data."""

    data_access_role_arn: str = Field(alias="dataAccessRoleArn")
    """The ARN of the role that provides Amazon Fraud Detector access to the data location."""


class ExternalEventsDetailDict(TypedDict):
    data_location: str
    data_access_role_arn: str
