from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rule_execution_mode_update_detector_version_request import (
    RuleExecutionModeUpdateDetectorVersionRequestOrStr,
)
from .model_version import ModelVersion, ModelVersionDict
from .rule import Rule, RuleDict


class UpdateDetectorVersionRequest(SdkBaseModel):
    detector_id: str = Field(alias="detectorId")
    """The parent detector ID for the detector version you want to update."""

    detector_version_id: str = Field(alias="detectorVersionId")
    """The detector version ID."""

    external_model_endpoints: list[str] = Field(alias="externalModelEndpoints")
    """The Amazon SageMaker model endpoints to include in the detector version."""

    rules: list[Rule]
    """The rules to include in the detector version."""

    description: Optional[str] = UNSET
    """The detector version description."""

    model_versions: Optional[list[ModelVersion]] = Field(default=UNSET, alias="modelVersions")
    """The model versions to include in the detector version."""

    rule_execution_mode: Optional[RuleExecutionModeUpdateDetectorVersionRequestOrStr] = Field(
        default=UNSET, alias="ruleExecutionMode"
    )
    """The rule execution mode to add to the detector. If you specify FIRST_MATCHED, Amazon Fraud Detector evaluates
    rules sequentially, first to last, stopping at the first matched rule. Amazon Fraud dectector then provides the
    outcomes for that single rule. If you specifiy ALL_MATCHED, Amazon Fraud Detector evaluates all rules and returns
    the outcomes for all matched rules. You can define and edit the rule mode at the detector version level, when it is
    in draft status. The default behavior is FIRST_MATCHED."""


class UpdateDetectorVersionRequestDict(TypedDict):
    detector_id: str
    detector_version_id: str
    external_model_endpoints: list[str]
    rules: list[RuleDict]
    description: NotRequired[str]
    model_versions: NotRequired[list[ModelVersionDict]]
    rule_execution_mode: NotRequired[RuleExecutionModeUpdateDetectorVersionRequestOrStr]
