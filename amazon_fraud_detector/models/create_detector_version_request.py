from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rule_execution_mode import RuleExecutionModeOrStr
from .model_version import ModelVersion, ModelVersionDict
from .rule import Rule, RuleDict
from .tag_model import TagModel, TagModelDict


class CreateDetectorVersionRequest(SdkBaseModel):
    detector_id: str = Field(alias="detectorId")
    """The ID of the detector under which you want to create a new version."""

    description: Optional[str] = UNSET
    """The description of the detector version."""

    external_model_endpoints: Optional[list[str]] = Field(default=UNSET, alias="externalModelEndpoints")
    """The Amazon Sagemaker model endpoints to include in the detector version."""

    rules: list[Rule]
    """The rules to include in the detector version."""

    model_versions: Optional[list[ModelVersion]] = Field(default=UNSET, alias="modelVersions")
    """The model versions to include in the detector version."""

    rule_execution_mode: Optional[RuleExecutionModeOrStr] = Field(default=UNSET, alias="ruleExecutionMode")
    """The rule execution mode for the rules included in the detector version. You can define and edit the rule mode at
    the detector version level, when it is in draft status. If you specify FIRST_MATCHED, Amazon Fraud Detector
    evaluates rules sequentially, first to last, stopping at the first matched rule. Amazon Fraud dectector then
    provides the outcomes for that single rule. If you specifiy ALL_MATCHED, Amazon Fraud Detector evaluates all rules
    and returns the outcomes for all matched rules. The default behavior is FIRST_MATCHED."""

    tags: Optional[list[TagModel]] = UNSET
    """A collection of key and value pairs."""


class CreateDetectorVersionRequestDict(TypedDict):
    detector_id: str
    description: NotRequired[str]
    external_model_endpoints: NotRequired[list[str]]
    rules: list[RuleDict]
    model_versions: NotRequired[list[ModelVersionDict]]
    rule_execution_mode: NotRequired[RuleExecutionModeOrStr]
    tags: NotRequired[list[TagModelDict]]
