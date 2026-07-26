# RCR-006 / ADR-0011 - Invalid Request Receipt Decision Package

| Field | Value |
|---|---|
| Status | Ready for independent review |
| Scope | Contract/Schema amendment decision only |
| Inputs | KREP Contract 1.1; receipt/request/response schemas 1.0; ADR-0009; ADR-0010; ET-048 preflight |

## Decision matrix

| Condition | Recommended receipt semantics |
|---|---|
| Missing/invalid selector ID | `failure` / `KREP_INVALID_REQUEST`; no selector copied/invented; fingerprint if canonicalizable; stable missing/invalid finding for `selector.knowledge_id`. |
| Missing/invalid timestamp | Same; no raw timestamp or substitute; stable finding for `validation_timestamp`; optional runtime observation remains distinct. |
| Non-canonicalizable top-level input | Same; fingerprint `null`; fingerprint-unavailable finding. |

## Boundary and risks

The complete supplied JSON object/array is JCS canonicalized then UTF-8/SHA-256 hashed; no generated values, raw retention, paths, environment, selected data, manifest, validation evidence, diagnostics, or fallback representation participates. Canonical bytes are not retained.

| Risk | Mitigation |
|---|---|
| Fabricated selector/timestamp | Separate branch has neither field; Contract forbids repair. |
| Payload disclosure | No raw-value property; bounded findings only. |
| Cross-runtime hash drift | RFC 8785 JCS + UTF-8 + SHA-256; no preprocessing. |
| Observation-time confusion | Separate name/ownership; never substitutes caller input. |
| Runtime bypass | ET-047-B then IR-042-C mandatory; ET-048 remains Blocked. |

## Recommendation

Approve RCR-006 and ADR-0011 only to permit ET-047-B after ADR acceptance. No historical evidence is reconstructed; ET-048 must not resume until ET-047-B and IR-042-C independently complete.

## Existing requirement consistency

This decision changes no requirement text. It is constrained by, and must remain consistent with, every authorized requirement from `REQ-12101` through `REQ-12109`, together with ADR-0009, ADR-0010, and KREP Contract 1.1. It resolves only receipt representability for invalid request input.
