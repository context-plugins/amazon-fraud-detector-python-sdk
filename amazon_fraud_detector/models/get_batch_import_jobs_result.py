from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_import import BatchImport, BatchImportDict


class GetBatchImportJobsResult(SdkBaseModel):
    batch_imports: Optional[list[BatchImport]] = Field(default=UNSET, alias="batchImports")
    """An array containing the details of each batch import job."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token for the subsequent resquest."""


class GetBatchImportJobsResultDict(TypedDict):
    batch_imports: NotRequired[list[BatchImportDict]]
    next_token: NotRequired[str]
