from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.batch_import_job import BatchImportJob
from .apis.batch_prediction_job import BatchPredictionJob
from .apis.detector_version import DetectorVersion
from .apis.detectors import Detectors
from .apis.entity_type_api import EntityTypeApi
from .apis.event_api import EventApi
from .apis.event_types import EventTypes
from .apis.external_model_api import ExternalModelApi
from .apis.labels import Labels
from .apis.list_api import ListApi
from .apis.model_version_api import ModelVersionApi
from .apis.models_api import ModelsApi
from .apis.operations import Operations
from .apis.outcome_api import OutcomeApi
from .apis.predictions import Predictions
from .apis.rules import Rules
from .apis.tags import Tags
from .apis.variable_api import VariableApi
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonFraudDetectorClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonFraudDetectorClient(BaseAmazonFraudDetectorClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonFraudDetectorClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_FRAUD_DETECTOR_SIGV4", "").strip() or None
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def batch_import_job(self) -> BatchImportJob:
        return BatchImportJob(self._raw_client, self._server, self._auth)

    @cached_property
    def batch_prediction_job(self) -> BatchPredictionJob:
        return BatchPredictionJob(self._raw_client, self._server, self._auth)

    @cached_property
    def detector_version(self) -> DetectorVersion:
        return DetectorVersion(self._raw_client, self._server, self._auth)

    @cached_property
    def detectors(self) -> Detectors:
        return Detectors(self._raw_client, self._server, self._auth)

    @cached_property
    def entity_type_api(self) -> EntityTypeApi:
        return EntityTypeApi(self._raw_client, self._server, self._auth)

    @cached_property
    def event_api(self) -> EventApi:
        return EventApi(self._raw_client, self._server, self._auth)

    @cached_property
    def event_types(self) -> EventTypes:
        return EventTypes(self._raw_client, self._server, self._auth)

    @cached_property
    def external_model_api(self) -> ExternalModelApi:
        return ExternalModelApi(self._raw_client, self._server, self._auth)

    @cached_property
    def labels(self) -> Labels:
        return Labels(self._raw_client, self._server, self._auth)

    @cached_property
    def list_api(self) -> ListApi:
        return ListApi(self._raw_client, self._server, self._auth)

    @cached_property
    def model_version_api(self) -> ModelVersionApi:
        return ModelVersionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def models_api(self) -> ModelsApi:
        return ModelsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def outcome_api(self) -> OutcomeApi:
        return OutcomeApi(self._raw_client, self._server, self._auth)

    @cached_property
    def predictions(self) -> Predictions:
        return Predictions(self._raw_client, self._server, self._auth)

    @cached_property
    def rules(self) -> Rules:
        return Rules(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    @cached_property
    def variable_api(self) -> VariableApi:
        return VariableApi(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonFraudDetectorClient
