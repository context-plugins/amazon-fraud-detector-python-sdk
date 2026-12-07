from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.batch_import_job import AsyncBatchImportJob
from .apis.batch_prediction_job import AsyncBatchPredictionJob
from .apis.detector_version import AsyncDetectorVersion
from .apis.detectors import AsyncDetectors
from .apis.entity_type_api import AsyncEntityTypeApi
from .apis.event_api import AsyncEventApi
from .apis.event_types import AsyncEventTypes
from .apis.external_model_api import AsyncExternalModelApi
from .apis.labels import AsyncLabels
from .apis.list_api import AsyncListApi
from .apis.model_version_api import AsyncModelVersionApi
from .apis.models_api import AsyncModelsApi
from .apis.operations import AsyncOperations
from .apis.outcome_api import AsyncOutcomeApi
from .apis.predictions import AsyncPredictions
from .apis.rules import AsyncRules
from .apis.tags import AsyncTags
from .apis.variable_api import AsyncVariableApi
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonFraudDetectorClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAmazonFraudDetectorClient(BaseAmazonFraudDetectorClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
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
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def batch_import_job(self) -> AsyncBatchImportJob:
        return AsyncBatchImportJob(self._raw_client, self._server, self._auth)

    @cached_property
    def batch_prediction_job(self) -> AsyncBatchPredictionJob:
        return AsyncBatchPredictionJob(self._raw_client, self._server, self._auth)

    @cached_property
    def detector_version(self) -> AsyncDetectorVersion:
        return AsyncDetectorVersion(self._raw_client, self._server, self._auth)

    @cached_property
    def detectors(self) -> AsyncDetectors:
        return AsyncDetectors(self._raw_client, self._server, self._auth)

    @cached_property
    def entity_type_api(self) -> AsyncEntityTypeApi:
        return AsyncEntityTypeApi(self._raw_client, self._server, self._auth)

    @cached_property
    def event_api(self) -> AsyncEventApi:
        return AsyncEventApi(self._raw_client, self._server, self._auth)

    @cached_property
    def event_types(self) -> AsyncEventTypes:
        return AsyncEventTypes(self._raw_client, self._server, self._auth)

    @cached_property
    def external_model_api(self) -> AsyncExternalModelApi:
        return AsyncExternalModelApi(self._raw_client, self._server, self._auth)

    @cached_property
    def labels(self) -> AsyncLabels:
        return AsyncLabels(self._raw_client, self._server, self._auth)

    @cached_property
    def list_api(self) -> AsyncListApi:
        return AsyncListApi(self._raw_client, self._server, self._auth)

    @cached_property
    def model_version_api(self) -> AsyncModelVersionApi:
        return AsyncModelVersionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def models_api(self) -> AsyncModelsApi:
        return AsyncModelsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def outcome_api(self) -> AsyncOutcomeApi:
        return AsyncOutcomeApi(self._raw_client, self._server, self._auth)

    @cached_property
    def predictions(self) -> AsyncPredictions:
        return AsyncPredictions(self._raw_client, self._server, self._auth)

    @cached_property
    def rules(self) -> AsyncRules:
        return AsyncRules(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    @cached_property
    def variable_api(self) -> AsyncVariableApi:
        return AsyncVariableApi(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonFraudDetectorClient
