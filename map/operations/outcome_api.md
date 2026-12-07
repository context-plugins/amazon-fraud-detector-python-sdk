<!-- Generated file — do not edit; regenerated with the SDK. -->

# OutcomeApi — operations

Accessor: `client.outcome_api` · Source: `amazon_fraud_detector/apis/outcome_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.outcome_api.delete_outcome

- **Route**: `POST /#DeleteOutcome`
- **Auth**: `sigv4`
- **Signature**: `def delete_outcome(x_amz_target: XAmzTargetAmazonFraudDetectorOutcomeApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteOutcomeErrorBody]`
- **Error**: `DeleteOutcomeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonFraudDetectorOutcomeApiOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_outcome_api.py` |
| `DeleteOutcomeErrorBody` | `amazon_fraud_detector/errors/delete_outcome_error.py` |

### client.outcome_api.get_outcomes

- **Route**: `POST /#GetOutcomes`
- **Auth**: `sigv4`
- **Signature**: `def get_outcomes(x_amz_target: XAmzTargetGetOutcomesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetOutcomesErrorBody]`
- **Error**: `GetOutcomesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetOutcomesOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_get_outcomes.py` |
| `GetOutcomesErrorBody` | `amazon_fraud_detector/errors/get_outcomes_error.py` |

### client.outcome_api.put_outcome

- **Route**: `POST /#PutOutcome`
- **Auth**: `sigv4`
- **Signature**: `def put_outcome(x_amz_target: XAmzTargetPutOutcomeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutOutcomeErrorBody]`
- **Error**: `PutOutcomeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutOutcomeOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_put_outcome.py` |
| `PutOutcomeErrorBody` | `amazon_fraud_detector/errors/put_outcome_error.py` |

