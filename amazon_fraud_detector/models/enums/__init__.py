from .data_source import DataSource, DataSourceOrStr
from .data_source_create_variable_request import DataSourceCreateVariableRequest, DataSourceCreateVariableRequestOrStr
from .data_type import DataType, DataTypeOrStr
from .data_type_create_variable_request import DataTypeCreateVariableRequest, DataTypeCreateVariableRequestOrStr
from .event_ingestion import EventIngestion, EventIngestionOrStr
from .event_ingestion_put_event_type_request import (
    EventIngestionPutEventTypeRequest,
    EventIngestionPutEventTypeRequestOrStr,
)
from .events_deletion_status import EventsDeletionStatus, EventsDeletionStatusOrStr
from .format import Format, FormatOrStr
from .format_model_output_configuration import FormatModelOutputConfiguration, FormatModelOutputConfigurationOrStr
from .language import Language, LanguageOrStr
from .model_endpoint_status import ModelEndpointStatus, ModelEndpointStatusOrStr
from .model_endpoint_status_put_external_model_request import (
    ModelEndpointStatusPutExternalModelRequest,
    ModelEndpointStatusPutExternalModelRequestOrStr,
)
from .model_source import ModelSource, ModelSourceOrStr
from .model_type import ModelType, ModelTypeOrStr
from .model_type_delete_model_request import ModelTypeDeleteModelRequest, ModelTypeDeleteModelRequestOrStr
from .model_type_delete_model_version_request import (
    ModelTypeDeleteModelVersionRequest,
    ModelTypeDeleteModelVersionRequestOrStr,
)
from .rule_execution_mode import RuleExecutionMode, RuleExecutionModeOrStr
from .rule_execution_mode_amazon_fraud_detector_operations_api import (
    RuleExecutionModeAmazonFraudDetectorOperationsApi,
    RuleExecutionModeAmazonFraudDetectorOperationsApiOrStr,
)
from .rule_execution_mode_get_detector_version_result import (
    RuleExecutionModeGetDetectorVersionResult,
    RuleExecutionModeGetDetectorVersionResultOrStr,
)
from .rule_execution_mode_update_detector_version_request import (
    RuleExecutionModeUpdateDetectorVersionRequest,
    RuleExecutionModeUpdateDetectorVersionRequestOrStr,
)
from .status import Status, StatusOrStr
from .status_amazon_fraud_detector_batch_prediction_job_api import (
    StatusAmazonFraudDetectorBatchPredictionJobApi,
    StatusAmazonFraudDetectorBatchPredictionJobApiOrStr,
)
from .status_amazon_fraud_detector_detector_version_api import (
    StatusAmazonFraudDetectorDetectorVersionApi,
    StatusAmazonFraudDetectorDetectorVersionApiOrStr,
)
from .status_amazon_fraud_detector_detectors_api import (
    StatusAmazonFraudDetectorDetectorsApi,
    StatusAmazonFraudDetectorDetectorsApiOrStr,
)
from .status_amazon_fraud_detector_operations_api import (
    StatusAmazonFraudDetectorOperationsApi,
    StatusAmazonFraudDetectorOperationsApiOrStr,
)
from .status_update_model_version_status_request import (
    StatusUpdateModelVersionStatusRequest,
    StatusUpdateModelVersionStatusRequestOrStr,
)
from .training_data_source import TrainingDataSource, TrainingDataSourceOrStr
from .training_data_source_get_model_version_result import (
    TrainingDataSourceGetModelVersionResult,
    TrainingDataSourceGetModelVersionResultOrStr,
)
from .training_data_source_model_version_detail import (
    TrainingDataSourceModelVersionDetail,
    TrainingDataSourceModelVersionDetailOrStr,
)
from .unlabeled_events_treatment import UnlabeledEventsTreatment, UnlabeledEventsTreatmentOrStr
from .update_mode import UpdateMode, UpdateModeOrStr
from .x_amz_target import XAmzTarget, XAmzTargetOrStr
from .x_amz_target_amazon_fraud_detector_batch_prediction_job_api import (
    XAmzTargetAmazonFraudDetectorBatchPredictionJobApi,
    XAmzTargetAmazonFraudDetectorBatchPredictionJobApiOrStr,
)
from .x_amz_target_amazon_fraud_detector_detector_version_api import (
    XAmzTargetAmazonFraudDetectorDetectorVersionApi,
    XAmzTargetAmazonFraudDetectorDetectorVersionApiOrStr,
)
from .x_amz_target_amazon_fraud_detector_detectors_api import (
    XAmzTargetAmazonFraudDetectorDetectorsApi,
    XAmzTargetAmazonFraudDetectorDetectorsApiOrStr,
)
from .x_amz_target_amazon_fraud_detector_entity_type_api import (
    XAmzTargetAmazonFraudDetectorEntityTypeApi,
    XAmzTargetAmazonFraudDetectorEntityTypeApiOrStr,
)
from .x_amz_target_amazon_fraud_detector_event_api import (
    XAmzTargetAmazonFraudDetectorEventApi,
    XAmzTargetAmazonFraudDetectorEventApiOrStr,
)
from .x_amz_target_amazon_fraud_detector_event_types_api import (
    XAmzTargetAmazonFraudDetectorEventTypesApi,
    XAmzTargetAmazonFraudDetectorEventTypesApiOrStr,
)
from .x_amz_target_amazon_fraud_detector_external_model_api import (
    XAmzTargetAmazonFraudDetectorExternalModelApi,
    XAmzTargetAmazonFraudDetectorExternalModelApiOrStr,
)
from .x_amz_target_amazon_fraud_detector_labels_api import (
    XAmzTargetAmazonFraudDetectorLabelsApi,
    XAmzTargetAmazonFraudDetectorLabelsApiOrStr,
)
from .x_amz_target_amazon_fraud_detector_list_api import (
    XAmzTargetAmazonFraudDetectorListApi,
    XAmzTargetAmazonFraudDetectorListApiOrStr,
)
from .x_amz_target_amazon_fraud_detector_model_version_api import (
    XAmzTargetAmazonFraudDetectorModelVersionApi,
    XAmzTargetAmazonFraudDetectorModelVersionApiOrStr,
)
from .x_amz_target_amazon_fraud_detector_models_api import (
    XAmzTargetAmazonFraudDetectorModelsApi,
    XAmzTargetAmazonFraudDetectorModelsApiOrStr,
)
from .x_amz_target_amazon_fraud_detector_operations_api import (
    XAmzTargetAmazonFraudDetectorOperationsApi,
    XAmzTargetAmazonFraudDetectorOperationsApiOrStr,
)
from .x_amz_target_amazon_fraud_detector_outcome_api import (
    XAmzTargetAmazonFraudDetectorOutcomeApi,
    XAmzTargetAmazonFraudDetectorOutcomeApiOrStr,
)
from .x_amz_target_amazon_fraud_detector_predictions_api import (
    XAmzTargetAmazonFraudDetectorPredictionsApi,
    XAmzTargetAmazonFraudDetectorPredictionsApiOrStr,
)
from .x_amz_target_amazon_fraud_detector_rules_api import (
    XAmzTargetAmazonFraudDetectorRulesApi,
    XAmzTargetAmazonFraudDetectorRulesApiOrStr,
)
from .x_amz_target_amazon_fraud_detector_tags_api import (
    XAmzTargetAmazonFraudDetectorTagsApi,
    XAmzTargetAmazonFraudDetectorTagsApiOrStr,
)
from .x_amz_target_amazon_fraud_detector_variable_api import (
    XAmzTargetAmazonFraudDetectorVariableApi,
    XAmzTargetAmazonFraudDetectorVariableApiOrStr,
)
from .x_amz_target_batch_get_variable import XAmzTargetBatchGetVariable, XAmzTargetBatchGetVariableOrStr
from .x_amz_target_create_batch_import_job import XAmzTargetCreateBatchImportJob, XAmzTargetCreateBatchImportJobOrStr
from .x_amz_target_create_batch_prediction_job import (
    XAmzTargetCreateBatchPredictionJob,
    XAmzTargetCreateBatchPredictionJobOrStr,
)
from .x_amz_target_create_variable import XAmzTargetCreateVariable, XAmzTargetCreateVariableOrStr
from .x_amz_target_delete_batch_import_job import XAmzTargetDeleteBatchImportJob, XAmzTargetDeleteBatchImportJobOrStr
from .x_amz_target_delete_batch_prediction_job import (
    XAmzTargetDeleteBatchPredictionJob,
    XAmzTargetDeleteBatchPredictionJobOrStr,
)
from .x_amz_target_delete_detector_version import XAmzTargetDeleteDetectorVersion, XAmzTargetDeleteDetectorVersionOrStr
from .x_amz_target_delete_events_by_event_type import (
    XAmzTargetDeleteEventsByEventType,
    XAmzTargetDeleteEventsByEventTypeOrStr,
)
from .x_amz_target_delete_list import XAmzTargetDeleteList, XAmzTargetDeleteListOrStr
from .x_amz_target_delete_model import XAmzTargetDeleteModel, XAmzTargetDeleteModelOrStr
from .x_amz_target_delete_model_version import XAmzTargetDeleteModelVersion, XAmzTargetDeleteModelVersionOrStr
from .x_amz_target_delete_rule import XAmzTargetDeleteRule, XAmzTargetDeleteRuleOrStr
from .x_amz_target_delete_variable import XAmzTargetDeleteVariable, XAmzTargetDeleteVariableOrStr
from .x_amz_target_describe_detector import XAmzTargetDescribeDetector, XAmzTargetDescribeDetectorOrStr
from .x_amz_target_describe_model_versions import XAmzTargetDescribeModelVersions, XAmzTargetDescribeModelVersionsOrStr
from .x_amz_target_get_batch_import_jobs import XAmzTargetGetBatchImportJobs, XAmzTargetGetBatchImportJobsOrStr
from .x_amz_target_get_batch_prediction_jobs import (
    XAmzTargetGetBatchPredictionJobs,
    XAmzTargetGetBatchPredictionJobsOrStr,
)
from .x_amz_target_get_detector_version import XAmzTargetGetDetectorVersion, XAmzTargetGetDetectorVersionOrStr
from .x_amz_target_get_detectors import XAmzTargetGetDetectors, XAmzTargetGetDetectorsOrStr
from .x_amz_target_get_entity_types import XAmzTargetGetEntityTypes, XAmzTargetGetEntityTypesOrStr
from .x_amz_target_get_event import XAmzTargetGetEvent, XAmzTargetGetEventOrStr
from .x_amz_target_get_event_prediction_metadata import (
    XAmzTargetGetEventPredictionMetadata,
    XAmzTargetGetEventPredictionMetadataOrStr,
)
from .x_amz_target_get_event_types import XAmzTargetGetEventTypes, XAmzTargetGetEventTypesOrStr
from .x_amz_target_get_external_models import XAmzTargetGetExternalModels, XAmzTargetGetExternalModelsOrStr
from .x_amz_target_get_kms_encryption_key import XAmzTargetGetKmsEncryptionKey, XAmzTargetGetKmsEncryptionKeyOrStr
from .x_amz_target_get_labels import XAmzTargetGetLabels, XAmzTargetGetLabelsOrStr
from .x_amz_target_get_list_elements import XAmzTargetGetListElements, XAmzTargetGetListElementsOrStr
from .x_amz_target_get_lists_metadata import XAmzTargetGetListsMetadata, XAmzTargetGetListsMetadataOrStr
from .x_amz_target_get_model_version import XAmzTargetGetModelVersion, XAmzTargetGetModelVersionOrStr
from .x_amz_target_get_models import XAmzTargetGetModels, XAmzTargetGetModelsOrStr
from .x_amz_target_get_outcomes import XAmzTargetGetOutcomes, XAmzTargetGetOutcomesOrStr
from .x_amz_target_get_rules import XAmzTargetGetRules, XAmzTargetGetRulesOrStr
from .x_amz_target_get_variables import XAmzTargetGetVariables, XAmzTargetGetVariablesOrStr
from .x_amz_target_list_event_predictions import XAmzTargetListEventPredictions, XAmzTargetListEventPredictionsOrStr
from .x_amz_target_put_detector import XAmzTargetPutDetector, XAmzTargetPutDetectorOrStr
from .x_amz_target_put_entity_type import XAmzTargetPutEntityType, XAmzTargetPutEntityTypeOrStr
from .x_amz_target_put_event_type import XAmzTargetPutEventType, XAmzTargetPutEventTypeOrStr
from .x_amz_target_put_external_model import XAmzTargetPutExternalModel, XAmzTargetPutExternalModelOrStr
from .x_amz_target_put_kms_encryption_key import XAmzTargetPutKmsEncryptionKey, XAmzTargetPutKmsEncryptionKeyOrStr
from .x_amz_target_put_label import XAmzTargetPutLabel, XAmzTargetPutLabelOrStr
from .x_amz_target_put_outcome import XAmzTargetPutOutcome, XAmzTargetPutOutcomeOrStr
from .x_amz_target_send_event import XAmzTargetSendEvent, XAmzTargetSendEventOrStr
from .x_amz_target_tag_resource import XAmzTargetTagResource, XAmzTargetTagResourceOrStr
from .x_amz_target_untag_resource import XAmzTargetUntagResource, XAmzTargetUntagResourceOrStr
from .x_amz_target_update_detector_version import XAmzTargetUpdateDetectorVersion, XAmzTargetUpdateDetectorVersionOrStr
from .x_amz_target_update_detector_version_metadata import (
    XAmzTargetUpdateDetectorVersionMetadata,
    XAmzTargetUpdateDetectorVersionMetadataOrStr,
)
from .x_amz_target_update_detector_version_status import (
    XAmzTargetUpdateDetectorVersionStatus,
    XAmzTargetUpdateDetectorVersionStatusOrStr,
)
from .x_amz_target_update_event_label import XAmzTargetUpdateEventLabel, XAmzTargetUpdateEventLabelOrStr
from .x_amz_target_update_list import XAmzTargetUpdateList, XAmzTargetUpdateListOrStr
from .x_amz_target_update_model import XAmzTargetUpdateModel, XAmzTargetUpdateModelOrStr
from .x_amz_target_update_model_version import XAmzTargetUpdateModelVersion, XAmzTargetUpdateModelVersionOrStr
from .x_amz_target_update_model_version_status import (
    XAmzTargetUpdateModelVersionStatus,
    XAmzTargetUpdateModelVersionStatusOrStr,
)
from .x_amz_target_update_rule_metadata import XAmzTargetUpdateRuleMetadata, XAmzTargetUpdateRuleMetadataOrStr
from .x_amz_target_update_rule_version import XAmzTargetUpdateRuleVersion, XAmzTargetUpdateRuleVersionOrStr
from .x_amz_target_update_variable import XAmzTargetUpdateVariable, XAmzTargetUpdateVariableOrStr

__all__ = [
    "DataSource",
    "DataSourceCreateVariableRequest",
    "DataSourceCreateVariableRequestOrStr",
    "DataSourceOrStr",
    "DataType",
    "DataTypeCreateVariableRequest",
    "DataTypeCreateVariableRequestOrStr",
    "DataTypeOrStr",
    "EventIngestion",
    "EventIngestionOrStr",
    "EventIngestionPutEventTypeRequest",
    "EventIngestionPutEventTypeRequestOrStr",
    "EventsDeletionStatus",
    "EventsDeletionStatusOrStr",
    "Format",
    "FormatModelOutputConfiguration",
    "FormatModelOutputConfigurationOrStr",
    "FormatOrStr",
    "Language",
    "LanguageOrStr",
    "ModelEndpointStatus",
    "ModelEndpointStatusOrStr",
    "ModelEndpointStatusPutExternalModelRequest",
    "ModelEndpointStatusPutExternalModelRequestOrStr",
    "ModelSource",
    "ModelSourceOrStr",
    "ModelType",
    "ModelTypeDeleteModelRequest",
    "ModelTypeDeleteModelRequestOrStr",
    "ModelTypeDeleteModelVersionRequest",
    "ModelTypeDeleteModelVersionRequestOrStr",
    "ModelTypeOrStr",
    "RuleExecutionMode",
    "RuleExecutionModeAmazonFraudDetectorOperationsApi",
    "RuleExecutionModeAmazonFraudDetectorOperationsApiOrStr",
    "RuleExecutionModeGetDetectorVersionResult",
    "RuleExecutionModeGetDetectorVersionResultOrStr",
    "RuleExecutionModeOrStr",
    "RuleExecutionModeUpdateDetectorVersionRequest",
    "RuleExecutionModeUpdateDetectorVersionRequestOrStr",
    "Status",
    "StatusAmazonFraudDetectorBatchPredictionJobApi",
    "StatusAmazonFraudDetectorBatchPredictionJobApiOrStr",
    "StatusAmazonFraudDetectorDetectorVersionApi",
    "StatusAmazonFraudDetectorDetectorVersionApiOrStr",
    "StatusAmazonFraudDetectorDetectorsApi",
    "StatusAmazonFraudDetectorDetectorsApiOrStr",
    "StatusAmazonFraudDetectorOperationsApi",
    "StatusAmazonFraudDetectorOperationsApiOrStr",
    "StatusOrStr",
    "StatusUpdateModelVersionStatusRequest",
    "StatusUpdateModelVersionStatusRequestOrStr",
    "TrainingDataSource",
    "TrainingDataSourceGetModelVersionResult",
    "TrainingDataSourceGetModelVersionResultOrStr",
    "TrainingDataSourceModelVersionDetail",
    "TrainingDataSourceModelVersionDetailOrStr",
    "TrainingDataSourceOrStr",
    "UnlabeledEventsTreatment",
    "UnlabeledEventsTreatmentOrStr",
    "UpdateMode",
    "UpdateModeOrStr",
    "XAmzTarget",
    "XAmzTargetAmazonFraudDetectorBatchPredictionJobApi",
    "XAmzTargetAmazonFraudDetectorBatchPredictionJobApiOrStr",
    "XAmzTargetAmazonFraudDetectorDetectorVersionApi",
    "XAmzTargetAmazonFraudDetectorDetectorVersionApiOrStr",
    "XAmzTargetAmazonFraudDetectorDetectorsApi",
    "XAmzTargetAmazonFraudDetectorDetectorsApiOrStr",
    "XAmzTargetAmazonFraudDetectorEntityTypeApi",
    "XAmzTargetAmazonFraudDetectorEntityTypeApiOrStr",
    "XAmzTargetAmazonFraudDetectorEventApi",
    "XAmzTargetAmazonFraudDetectorEventApiOrStr",
    "XAmzTargetAmazonFraudDetectorEventTypesApi",
    "XAmzTargetAmazonFraudDetectorEventTypesApiOrStr",
    "XAmzTargetAmazonFraudDetectorExternalModelApi",
    "XAmzTargetAmazonFraudDetectorExternalModelApiOrStr",
    "XAmzTargetAmazonFraudDetectorLabelsApi",
    "XAmzTargetAmazonFraudDetectorLabelsApiOrStr",
    "XAmzTargetAmazonFraudDetectorListApi",
    "XAmzTargetAmazonFraudDetectorListApiOrStr",
    "XAmzTargetAmazonFraudDetectorModelVersionApi",
    "XAmzTargetAmazonFraudDetectorModelVersionApiOrStr",
    "XAmzTargetAmazonFraudDetectorModelsApi",
    "XAmzTargetAmazonFraudDetectorModelsApiOrStr",
    "XAmzTargetAmazonFraudDetectorOperationsApi",
    "XAmzTargetAmazonFraudDetectorOperationsApiOrStr",
    "XAmzTargetAmazonFraudDetectorOutcomeApi",
    "XAmzTargetAmazonFraudDetectorOutcomeApiOrStr",
    "XAmzTargetAmazonFraudDetectorPredictionsApi",
    "XAmzTargetAmazonFraudDetectorPredictionsApiOrStr",
    "XAmzTargetAmazonFraudDetectorRulesApi",
    "XAmzTargetAmazonFraudDetectorRulesApiOrStr",
    "XAmzTargetAmazonFraudDetectorTagsApi",
    "XAmzTargetAmazonFraudDetectorTagsApiOrStr",
    "XAmzTargetAmazonFraudDetectorVariableApi",
    "XAmzTargetAmazonFraudDetectorVariableApiOrStr",
    "XAmzTargetBatchGetVariable",
    "XAmzTargetBatchGetVariableOrStr",
    "XAmzTargetCreateBatchImportJob",
    "XAmzTargetCreateBatchImportJobOrStr",
    "XAmzTargetCreateBatchPredictionJob",
    "XAmzTargetCreateBatchPredictionJobOrStr",
    "XAmzTargetCreateVariable",
    "XAmzTargetCreateVariableOrStr",
    "XAmzTargetDeleteBatchImportJob",
    "XAmzTargetDeleteBatchImportJobOrStr",
    "XAmzTargetDeleteBatchPredictionJob",
    "XAmzTargetDeleteBatchPredictionJobOrStr",
    "XAmzTargetDeleteDetectorVersion",
    "XAmzTargetDeleteDetectorVersionOrStr",
    "XAmzTargetDeleteEventsByEventType",
    "XAmzTargetDeleteEventsByEventTypeOrStr",
    "XAmzTargetDeleteList",
    "XAmzTargetDeleteListOrStr",
    "XAmzTargetDeleteModel",
    "XAmzTargetDeleteModelOrStr",
    "XAmzTargetDeleteModelVersion",
    "XAmzTargetDeleteModelVersionOrStr",
    "XAmzTargetDeleteRule",
    "XAmzTargetDeleteRuleOrStr",
    "XAmzTargetDeleteVariable",
    "XAmzTargetDeleteVariableOrStr",
    "XAmzTargetDescribeDetector",
    "XAmzTargetDescribeDetectorOrStr",
    "XAmzTargetDescribeModelVersions",
    "XAmzTargetDescribeModelVersionsOrStr",
    "XAmzTargetGetBatchImportJobs",
    "XAmzTargetGetBatchImportJobsOrStr",
    "XAmzTargetGetBatchPredictionJobs",
    "XAmzTargetGetBatchPredictionJobsOrStr",
    "XAmzTargetGetDetectorVersion",
    "XAmzTargetGetDetectorVersionOrStr",
    "XAmzTargetGetDetectors",
    "XAmzTargetGetDetectorsOrStr",
    "XAmzTargetGetEntityTypes",
    "XAmzTargetGetEntityTypesOrStr",
    "XAmzTargetGetEvent",
    "XAmzTargetGetEventOrStr",
    "XAmzTargetGetEventPredictionMetadata",
    "XAmzTargetGetEventPredictionMetadataOrStr",
    "XAmzTargetGetEventTypes",
    "XAmzTargetGetEventTypesOrStr",
    "XAmzTargetGetExternalModels",
    "XAmzTargetGetExternalModelsOrStr",
    "XAmzTargetGetKmsEncryptionKey",
    "XAmzTargetGetKmsEncryptionKeyOrStr",
    "XAmzTargetGetLabels",
    "XAmzTargetGetLabelsOrStr",
    "XAmzTargetGetListElements",
    "XAmzTargetGetListElementsOrStr",
    "XAmzTargetGetListsMetadata",
    "XAmzTargetGetListsMetadataOrStr",
    "XAmzTargetGetModelVersion",
    "XAmzTargetGetModelVersionOrStr",
    "XAmzTargetGetModels",
    "XAmzTargetGetModelsOrStr",
    "XAmzTargetGetOutcomes",
    "XAmzTargetGetOutcomesOrStr",
    "XAmzTargetGetRules",
    "XAmzTargetGetRulesOrStr",
    "XAmzTargetGetVariables",
    "XAmzTargetGetVariablesOrStr",
    "XAmzTargetListEventPredictions",
    "XAmzTargetListEventPredictionsOrStr",
    "XAmzTargetOrStr",
    "XAmzTargetPutDetector",
    "XAmzTargetPutDetectorOrStr",
    "XAmzTargetPutEntityType",
    "XAmzTargetPutEntityTypeOrStr",
    "XAmzTargetPutEventType",
    "XAmzTargetPutEventTypeOrStr",
    "XAmzTargetPutExternalModel",
    "XAmzTargetPutExternalModelOrStr",
    "XAmzTargetPutKmsEncryptionKey",
    "XAmzTargetPutKmsEncryptionKeyOrStr",
    "XAmzTargetPutLabel",
    "XAmzTargetPutLabelOrStr",
    "XAmzTargetPutOutcome",
    "XAmzTargetPutOutcomeOrStr",
    "XAmzTargetSendEvent",
    "XAmzTargetSendEventOrStr",
    "XAmzTargetTagResource",
    "XAmzTargetTagResourceOrStr",
    "XAmzTargetUntagResource",
    "XAmzTargetUntagResourceOrStr",
    "XAmzTargetUpdateDetectorVersion",
    "XAmzTargetUpdateDetectorVersionMetadata",
    "XAmzTargetUpdateDetectorVersionMetadataOrStr",
    "XAmzTargetUpdateDetectorVersionOrStr",
    "XAmzTargetUpdateDetectorVersionStatus",
    "XAmzTargetUpdateDetectorVersionStatusOrStr",
    "XAmzTargetUpdateEventLabel",
    "XAmzTargetUpdateEventLabelOrStr",
    "XAmzTargetUpdateList",
    "XAmzTargetUpdateListOrStr",
    "XAmzTargetUpdateModel",
    "XAmzTargetUpdateModelOrStr",
    "XAmzTargetUpdateModelVersion",
    "XAmzTargetUpdateModelVersionOrStr",
    "XAmzTargetUpdateModelVersionStatus",
    "XAmzTargetUpdateModelVersionStatusOrStr",
    "XAmzTargetUpdateRuleMetadata",
    "XAmzTargetUpdateRuleMetadataOrStr",
    "XAmzTargetUpdateRuleVersion",
    "XAmzTargetUpdateRuleVersionOrStr",
    "XAmzTargetUpdateVariable",
    "XAmzTargetUpdateVariableOrStr",
]
