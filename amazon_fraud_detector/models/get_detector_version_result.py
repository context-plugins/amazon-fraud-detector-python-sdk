from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rule_execution_mode_get_detector_version_result import RuleExecutionModeGetDetectorVersionResultOrStr
from .enums.status_amazon_fraud_detector_detector_version_api import StatusAmazonFraudDetectorDetectorVersionApiOrStr
from .model_version import ModelVersion, ModelVersionDict
from .rule import Rule, RuleDict


class GetDetectorVersionResult(SdkBaseModel):
    detector_id: Optional[str] = Field(default=UNSET, alias="detectorId")
    """The detector ID."""

    detector_version_id: Optional[str] = Field(default=UNSET, alias="detectorVersionId")
    """The detector version ID."""

    description: Optional[str] = UNSET
    """The detector version description."""

    external_model_endpoints: Optional[list[str]] = Field(default=UNSET, alias="externalModelEndpoints")
    """The Amazon SageMaker model endpoints included in the detector version."""

    model_versions: Optional[list[ModelVersion]] = Field(default=UNSET, alias="modelVersions")
    """The model versions included in the detector version."""

    rules: Optional[list[Rule]] = UNSET
    """The rules included in the detector version."""

    status: Optional[StatusAmazonFraudDetectorDetectorVersionApiOrStr] = UNSET
    """The status of the detector version."""

    last_updated_time: Optional[str] = Field(default=UNSET, alias="lastUpdatedTime")
    """The timestamp when the detector version was last updated."""

    created_time: Optional[str] = Field(default=UNSET, alias="createdTime")
    """The timestamp when the detector version was created."""

    rule_execution_mode: Optional[RuleExecutionModeGetDetectorVersionResultOrStr] = Field(
        default=UNSET, alias="ruleExecutionMode"
    )
    """The execution mode of the rule in the dectector FIRST_MATCHED indicates that Amazon Fraud Detector evaluates
    rules sequentially, first to last, stopping at the first matched rule. Amazon Fraud dectector then provides the
    outcomes for that single rule. ALL_MATCHED indicates that Amazon Fraud Detector evaluates all rules and returns the
    outcomes for all matched rules. You can define and edit the rule mode at the detector version level, when it is in
    draft status."""

    arn: Optional[str] = UNSET
    """The detector version ARN."""


class GetDetectorVersionResultDict(TypedDict):
    detector_id: NotRequired[str]
    detector_version_id: NotRequired[str]
    description: NotRequired[str]
    external_model_endpoints: NotRequired[list[str]]
    model_versions: NotRequired[list[ModelVersionDict]]
    rules: NotRequired[list[RuleDict]]
    status: NotRequired[StatusAmazonFraudDetectorDetectorVersionApiOrStr]
    last_updated_time: NotRequired[str]
    created_time: NotRequired[str]
    rule_execution_mode: NotRequired[RuleExecutionModeGetDetectorVersionResultOrStr]
    arn: NotRequired[str]
