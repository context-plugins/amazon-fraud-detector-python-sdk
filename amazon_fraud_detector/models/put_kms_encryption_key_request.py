from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutKmsEncryptionKeyRequest(SdkBaseModel):
    kms_encryption_key_arn: str = Field(alias="kmsEncryptionKeyArn")
    """The KMS encryption key ARN. The KMS key must be single-Region key. Amazon Fraud Detector does not support
    multi-Region KMS key."""


class PutKmsEncryptionKeyRequestDict(TypedDict):
    kms_encryption_key_arn: str
