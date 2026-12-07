from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .kms_key import KmsKey, KmsKeyDict


class GetKmsEncryptionKeyResult(SdkBaseModel):
    kms_key: Optional[KmsKey] = Field(default=UNSET, alias="kmsKey")


class GetKmsEncryptionKeyResultDict(TypedDict):
    kms_key: NotRequired[KmsKeyDict]
