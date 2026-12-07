from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutExternalModel(str, Enum):
    AWS_HAWKS_NEST_SERVICE_FACADE_PUT_EXTERNAL_MODEL = "AWSHawksNestServiceFacade.PutExternalModel"

    __str__ = str.__str__


XAmzTargetPutExternalModelOrStr: TypeAlias = Annotated[
    XAmzTargetPutExternalModel | str, open_enum_validator(XAmzTargetPutExternalModel)
]
