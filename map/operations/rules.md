<!-- Generated file — do not edit; regenerated with the SDK. -->

# Rules — operations

Accessor: `client.rules` · Source: `amazon_fraud_detector/apis/rules.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.rules.create_rule

- **Route**: `POST /#CreateRule`
- **Auth**: `sigv4`
- **Signature**: `def create_rule(x_amz_target: XAmzTargetAmazonFraudDetectorRulesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateRuleErrorBody]`
- **Error**: `CreateRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonFraudDetectorRulesApiOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_amazon_fraud_detector_rules_api.py` |
| `CreateRuleErrorBody` | `amazon_fraud_detector/errors/create_rule_error.py` |

### client.rules.delete_rule

- **Route**: `POST /#DeleteRule`
- **Auth**: `sigv4`
- **Signature**: `def delete_rule(x_amz_target: XAmzTargetDeleteRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRuleErrorBody]`
- **Error**: `DeleteRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteRuleOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_delete_rule.py` |
| `DeleteRuleErrorBody` | `amazon_fraud_detector/errors/delete_rule_error.py` |

### client.rules.get_rules

- **Route**: `POST /#GetRules`
- **Auth**: `sigv4`
- **Signature**: `def get_rules(x_amz_target: XAmzTargetGetRulesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRulesErrorBody]`
- **Error**: `GetRulesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRulesOrStr` | `amazon_fraud_detector/models/enums/x_amz_target_get_rules.py` |
| `GetRulesErrorBody` | `amazon_fraud_detector/errors/get_rules_error.py` |

