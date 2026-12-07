from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetKmsEncryptionKey(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_GET_KMS_ENCRYPTION_KEY = "AWSHawksNestServiceFacade.GetKMSEncryptionKey"

    __str__ = str.__str__


XAmzTargetGetKmsEncryptionKeyOrStr: TypeAlias = Annotated[
    XAmzTargetGetKmsEncryptionKey | str, open_enum_validator(XAmzTargetGetKmsEncryptionKey)
]
