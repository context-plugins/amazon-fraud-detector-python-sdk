from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutKmsEncryptionKey(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_PUT_KMS_ENCRYPTION_KEY = "AWSHawksNestServiceFacade.PutKMSEncryptionKey"

    __str__ = str.__str__


XAmzTargetPutKmsEncryptionKeyOrStr: TypeAlias = Annotated[
    XAmzTargetPutKmsEncryptionKey | str, open_enum_validator(XAmzTargetPutKmsEncryptionKey)
]
