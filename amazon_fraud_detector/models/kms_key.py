from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KmsKey(SdkBaseModel):
    kms_encryption_key_arn: Optional[str] = Field(default=UNSET, alias="kmsEncryptionKeyArn")
    """The encryption key ARN."""


class KmsKeyDict(TypedDict):
    kms_encryption_key_arn: NotRequired[str]
