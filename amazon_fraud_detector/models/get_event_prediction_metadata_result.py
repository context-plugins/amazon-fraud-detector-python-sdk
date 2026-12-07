from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rule_execution_mode_amazon_fraud_detector_operations_api import (
    RuleExecutionModeAmazonFraudDetectorOperationsApiOrStr,
)
from .evaluated_external_model import EvaluatedExternalModel, EvaluatedExternalModelDict
from .evaluated_model_version import EvaluatedModelVersion, EvaluatedModelVersionDict
from .evaluated_rule import EvaluatedRule, EvaluatedRuleDict
from .event_variable_summary import EventVariableSummary, EventVariableSummaryDict


class GetEventPredictionMetadataResult(SdkBaseModel):
    event_id: Optional[str] = Field(default=UNSET, alias="eventId")
    """The event ID."""

    event_type_name: Optional[str] = Field(default=UNSET, alias="eventTypeName")
    """The event type associated with the detector specified for this prediction."""

    entity_id: Optional[str] = Field(default=UNSET, alias="entityId")
    """The entity ID."""

    entity_type: Optional[str] = Field(default=UNSET, alias="entityType")
    """The entity type."""

    event_timestamp: Optional[str] = Field(default=UNSET, alias="eventTimestamp")
    """The timestamp for when the prediction was generated for the associated event ID."""

    detector_id: Optional[str] = Field(default=UNSET, alias="detectorId")
    """The detector ID."""

    detector_version_id: Optional[str] = Field(default=UNSET, alias="detectorVersionId")
    """The detector version ID."""

    detector_version_status: Optional[str] = Field(default=UNSET, alias="detectorVersionStatus")
    """The status of the detector version."""

    event_variables: Optional[list[EventVariableSummary]] = Field(default=UNSET, alias="eventVariables")
    """A list of event variables that influenced the prediction scores."""

    rules: Optional[list[EvaluatedRule]] = UNSET
    """List of rules associated with the detector version that were used for evaluating variable values."""

    rule_execution_mode: Optional[RuleExecutionModeAmazonFraudDetectorOperationsApiOrStr] = Field(
        default=UNSET, alias="ruleExecutionMode"
    )
    """The execution mode of the rule used for evaluating variable values."""

    outcomes: Optional[list[str]] = UNSET
    """The outcomes of the matched rule, based on the rule execution mode."""

    evaluated_model_versions: Optional[list[EvaluatedModelVersion]] = Field(
        default=UNSET, alias="evaluatedModelVersions"
    )
    """Model versions that were evaluated for generating predictions."""

    evaluated_external_models: Optional[list[EvaluatedExternalModel]] = Field(
        default=UNSET, alias="evaluatedExternalModels"
    )
    """External (Amazon SageMaker) models that were evaluated for generating predictions."""

    prediction_timestamp: Optional[str] = Field(default=UNSET, alias="predictionTimestamp")
    """The timestamp that defines when the prediction was generated."""


class GetEventPredictionMetadataResultDict(TypedDict):
    event_id: NotRequired[str]
    event_type_name: NotRequired[str]
    entity_id: NotRequired[str]
    entity_type: NotRequired[str]
    event_timestamp: NotRequired[str]
    detector_id: NotRequired[str]
    detector_version_id: NotRequired[str]
    detector_version_status: NotRequired[str]
    event_variables: NotRequired[list[EventVariableSummaryDict]]
    rules: NotRequired[list[EvaluatedRuleDict]]
    rule_execution_mode: NotRequired[RuleExecutionModeAmazonFraudDetectorOperationsApiOrStr]
    outcomes: NotRequired[list[str]]
    evaluated_model_versions: NotRequired[list[EvaluatedModelVersionDict]]
    evaluated_external_models: NotRequired[list[EvaluatedExternalModelDict]]
    prediction_timestamp: NotRequired[str]
