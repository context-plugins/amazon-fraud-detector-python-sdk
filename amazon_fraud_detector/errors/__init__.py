from .batch_create_variable_error import BatchCreateVariableErrorBody, batch_create_variable_error_mapper
from .batch_get_variable_error import BatchGetVariableErrorBody, batch_get_variable_error_mapper
from .cancel_batch_import_job_error import CancelBatchImportJobErrorBody, cancel_batch_import_job_error_mapper
from .cancel_batch_prediction_job_error import (
    CancelBatchPredictionJobErrorBody,
    cancel_batch_prediction_job_error_mapper,
)
from .create_batch_import_job_error import CreateBatchImportJobErrorBody, create_batch_import_job_error_mapper
from .create_batch_prediction_job_error import (
    CreateBatchPredictionJobErrorBody,
    create_batch_prediction_job_error_mapper,
)
from .create_detector_version_error import CreateDetectorVersionErrorBody, create_detector_version_error_mapper
from .create_list_error import CreateListErrorBody, create_list_error_mapper
from .create_model_error import CreateModelErrorBody, create_model_error_mapper
from .create_model_version_error import CreateModelVersionErrorBody, create_model_version_error_mapper
from .create_rule_error import CreateRuleErrorBody, create_rule_error_mapper
from .create_variable_error import CreateVariableErrorBody, create_variable_error_mapper
from .delete_batch_import_job_error import DeleteBatchImportJobErrorBody, delete_batch_import_job_error_mapper
from .delete_batch_prediction_job_error import (
    DeleteBatchPredictionJobErrorBody,
    delete_batch_prediction_job_error_mapper,
)
from .delete_detector_error import DeleteDetectorErrorBody, delete_detector_error_mapper
from .delete_detector_version_error import DeleteDetectorVersionErrorBody, delete_detector_version_error_mapper
from .delete_entity_type_error import DeleteEntityTypeErrorBody, delete_entity_type_error_mapper
from .delete_event_error import DeleteEventErrorBody, delete_event_error_mapper
from .delete_event_type_error import DeleteEventTypeErrorBody, delete_event_type_error_mapper
from .delete_events_by_event_type_error import (
    DeleteEventsByEventTypeErrorBody,
    delete_events_by_event_type_error_mapper,
)
from .delete_external_model_error import DeleteExternalModelErrorBody, delete_external_model_error_mapper
from .delete_label_error import DeleteLabelErrorBody, delete_label_error_mapper
from .delete_list_error import DeleteListErrorBody, delete_list_error_mapper
from .delete_model_error import DeleteModelErrorBody, delete_model_error_mapper
from .delete_model_version_error import DeleteModelVersionErrorBody, delete_model_version_error_mapper
from .delete_outcome_error import DeleteOutcomeErrorBody, delete_outcome_error_mapper
from .delete_rule_error import DeleteRuleErrorBody, delete_rule_error_mapper
from .delete_variable_error import DeleteVariableErrorBody, delete_variable_error_mapper
from .describe_detector_error import DescribeDetectorErrorBody, describe_detector_error_mapper
from .describe_model_versions_error import DescribeModelVersionsErrorBody, describe_model_versions_error_mapper
from .get_batch_import_jobs_error import GetBatchImportJobsErrorBody, get_batch_import_jobs_error_mapper
from .get_batch_prediction_jobs_error import GetBatchPredictionJobsErrorBody, get_batch_prediction_jobs_error_mapper
from .get_delete_events_by_event_type_status_error import (
    GetDeleteEventsByEventTypeStatusErrorBody,
    get_delete_events_by_event_type_status_error_mapper,
)
from .get_detector_version_error import GetDetectorVersionErrorBody, get_detector_version_error_mapper
from .get_detectors_error import GetDetectorsErrorBody, get_detectors_error_mapper
from .get_entity_types_error import GetEntityTypesErrorBody, get_entity_types_error_mapper
from .get_event_error import GetEventErrorBody, get_event_error_mapper
from .get_event_prediction_error import GetEventPredictionErrorBody, get_event_prediction_error_mapper
from .get_event_prediction_metadata_error import (
    GetEventPredictionMetadataErrorBody,
    get_event_prediction_metadata_error_mapper,
)
from .get_event_types_error import GetEventTypesErrorBody, get_event_types_error_mapper
from .get_external_models_error import GetExternalModelsErrorBody, get_external_models_error_mapper
from .get_kms_encryption_key_error import GetKmsEncryptionKeyErrorBody, get_kms_encryption_key_error_mapper
from .get_labels_error import GetLabelsErrorBody, get_labels_error_mapper
from .get_list_elements_error import GetListElementsErrorBody, get_list_elements_error_mapper
from .get_lists_metadata_error import GetListsMetadataErrorBody, get_lists_metadata_error_mapper
from .get_model_version_error import GetModelVersionErrorBody, get_model_version_error_mapper
from .get_models_error import GetModelsErrorBody, get_models_error_mapper
from .get_outcomes_error import GetOutcomesErrorBody, get_outcomes_error_mapper
from .get_rules_error import GetRulesErrorBody, get_rules_error_mapper
from .get_variables_error import GetVariablesErrorBody, get_variables_error_mapper
from .list_event_predictions_error import ListEventPredictionsErrorBody, list_event_predictions_error_mapper
from .list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from .put_detector_error import PutDetectorErrorBody, put_detector_error_mapper
from .put_entity_type_error import PutEntityTypeErrorBody, put_entity_type_error_mapper
from .put_event_type_error import PutEventTypeErrorBody, put_event_type_error_mapper
from .put_external_model_error import PutExternalModelErrorBody, put_external_model_error_mapper
from .put_kms_encryption_key_error import PutKmsEncryptionKeyErrorBody, put_kms_encryption_key_error_mapper
from .put_label_error import PutLabelErrorBody, put_label_error_mapper
from .put_outcome_error import PutOutcomeErrorBody, put_outcome_error_mapper
from .send_event_error import SendEventErrorBody, send_event_error_mapper
from .tag_resource2_error import TagResource2ErrorBody, tag_resource2_error_mapper
from .tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from .untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from .update_detector_version_error import UpdateDetectorVersionErrorBody, update_detector_version_error_mapper
from .update_detector_version_metadata_error import (
    UpdateDetectorVersionMetadataErrorBody,
    update_detector_version_metadata_error_mapper,
)
from .update_detector_version_status_error import (
    UpdateDetectorVersionStatusErrorBody,
    update_detector_version_status_error_mapper,
)
from .update_event_label_error import UpdateEventLabelErrorBody, update_event_label_error_mapper
from .update_list_error import UpdateListErrorBody, update_list_error_mapper
from .update_model_error import UpdateModelErrorBody, update_model_error_mapper
from .update_model_version_error import UpdateModelVersionErrorBody, update_model_version_error_mapper
from .update_model_version_status_error import (
    UpdateModelVersionStatusErrorBody,
    update_model_version_status_error_mapper,
)
from .update_rule_metadata_error import UpdateRuleMetadataErrorBody, update_rule_metadata_error_mapper
from .update_rule_version_error import UpdateRuleVersionErrorBody, update_rule_version_error_mapper
from .update_variable_error import UpdateVariableErrorBody, update_variable_error_mapper

__all__ = [
    "BatchCreateVariableErrorBody",
    "BatchGetVariableErrorBody",
    "CancelBatchImportJobErrorBody",
    "CancelBatchPredictionJobErrorBody",
    "CreateBatchImportJobErrorBody",
    "CreateBatchPredictionJobErrorBody",
    "CreateDetectorVersionErrorBody",
    "CreateListErrorBody",
    "CreateModelErrorBody",
    "CreateModelVersionErrorBody",
    "CreateRuleErrorBody",
    "CreateVariableErrorBody",
    "DeleteBatchImportJobErrorBody",
    "DeleteBatchPredictionJobErrorBody",
    "DeleteDetectorErrorBody",
    "DeleteDetectorVersionErrorBody",
    "DeleteEntityTypeErrorBody",
    "DeleteEventErrorBody",
    "DeleteEventTypeErrorBody",
    "DeleteEventsByEventTypeErrorBody",
    "DeleteExternalModelErrorBody",
    "DeleteLabelErrorBody",
    "DeleteListErrorBody",
    "DeleteModelErrorBody",
    "DeleteModelVersionErrorBody",
    "DeleteOutcomeErrorBody",
    "DeleteRuleErrorBody",
    "DeleteVariableErrorBody",
    "DescribeDetectorErrorBody",
    "DescribeModelVersionsErrorBody",
    "GetBatchImportJobsErrorBody",
    "GetBatchPredictionJobsErrorBody",
    "GetDeleteEventsByEventTypeStatusErrorBody",
    "GetDetectorVersionErrorBody",
    "GetDetectorsErrorBody",
    "GetEntityTypesErrorBody",
    "GetEventErrorBody",
    "GetEventPredictionErrorBody",
    "GetEventPredictionMetadataErrorBody",
    "GetEventTypesErrorBody",
    "GetExternalModelsErrorBody",
    "GetKmsEncryptionKeyErrorBody",
    "GetLabelsErrorBody",
    "GetListElementsErrorBody",
    "GetListsMetadataErrorBody",
    "GetModelVersionErrorBody",
    "GetModelsErrorBody",
    "GetOutcomesErrorBody",
    "GetRulesErrorBody",
    "GetVariablesErrorBody",
    "ListEventPredictionsErrorBody",
    "ListTagsForResourceErrorBody",
    "PutDetectorErrorBody",
    "PutEntityTypeErrorBody",
    "PutEventTypeErrorBody",
    "PutExternalModelErrorBody",
    "PutKmsEncryptionKeyErrorBody",
    "PutLabelErrorBody",
    "PutOutcomeErrorBody",
    "SendEventErrorBody",
    "TagResource2ErrorBody",
    "TagResourceErrorBody",
    "UntagResourceErrorBody",
    "UpdateDetectorVersionErrorBody",
    "UpdateDetectorVersionMetadataErrorBody",
    "UpdateDetectorVersionStatusErrorBody",
    "UpdateEventLabelErrorBody",
    "UpdateListErrorBody",
    "UpdateModelErrorBody",
    "UpdateModelVersionErrorBody",
    "UpdateModelVersionStatusErrorBody",
    "UpdateRuleMetadataErrorBody",
    "UpdateRuleVersionErrorBody",
    "UpdateVariableErrorBody",
    "batch_create_variable_error_mapper",
    "batch_get_variable_error_mapper",
    "cancel_batch_import_job_error_mapper",
    "cancel_batch_prediction_job_error_mapper",
    "create_batch_import_job_error_mapper",
    "create_batch_prediction_job_error_mapper",
    "create_detector_version_error_mapper",
    "create_list_error_mapper",
    "create_model_error_mapper",
    "create_model_version_error_mapper",
    "create_rule_error_mapper",
    "create_variable_error_mapper",
    "delete_batch_import_job_error_mapper",
    "delete_batch_prediction_job_error_mapper",
    "delete_detector_error_mapper",
    "delete_detector_version_error_mapper",
    "delete_entity_type_error_mapper",
    "delete_event_error_mapper",
    "delete_event_type_error_mapper",
    "delete_events_by_event_type_error_mapper",
    "delete_external_model_error_mapper",
    "delete_label_error_mapper",
    "delete_list_error_mapper",
    "delete_model_error_mapper",
    "delete_model_version_error_mapper",
    "delete_outcome_error_mapper",
    "delete_rule_error_mapper",
    "delete_variable_error_mapper",
    "describe_detector_error_mapper",
    "describe_model_versions_error_mapper",
    "get_batch_import_jobs_error_mapper",
    "get_batch_prediction_jobs_error_mapper",
    "get_delete_events_by_event_type_status_error_mapper",
    "get_detector_version_error_mapper",
    "get_detectors_error_mapper",
    "get_entity_types_error_mapper",
    "get_event_error_mapper",
    "get_event_prediction_error_mapper",
    "get_event_prediction_metadata_error_mapper",
    "get_event_types_error_mapper",
    "get_external_models_error_mapper",
    "get_kms_encryption_key_error_mapper",
    "get_labels_error_mapper",
    "get_list_elements_error_mapper",
    "get_lists_metadata_error_mapper",
    "get_model_version_error_mapper",
    "get_models_error_mapper",
    "get_outcomes_error_mapper",
    "get_rules_error_mapper",
    "get_variables_error_mapper",
    "list_event_predictions_error_mapper",
    "list_tags_for_resource_error_mapper",
    "put_detector_error_mapper",
    "put_entity_type_error_mapper",
    "put_event_type_error_mapper",
    "put_external_model_error_mapper",
    "put_kms_encryption_key_error_mapper",
    "put_label_error_mapper",
    "put_outcome_error_mapper",
    "send_event_error_mapper",
    "tag_resource2_error_mapper",
    "tag_resource_error_mapper",
    "untag_resource_error_mapper",
    "update_detector_version_error_mapper",
    "update_detector_version_metadata_error_mapper",
    "update_detector_version_status_error_mapper",
    "update_event_label_error_mapper",
    "update_list_error_mapper",
    "update_model_error_mapper",
    "update_model_version_error_mapper",
    "update_model_version_status_error_mapper",
    "update_rule_metadata_error_mapper",
    "update_rule_version_error_mapper",
    "update_variable_error_mapper",
]
