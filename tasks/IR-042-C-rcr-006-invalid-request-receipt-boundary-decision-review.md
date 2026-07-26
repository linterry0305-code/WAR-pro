# IR-042-C - RCR-006 Invalid Request Receipt Boundary Decision Review

## Document metadata

| Field | Value |
|---|---|
| Status | Approved with authorization condition |
| Review type | Independent Architecture, Contract, Schema, Privacy, and Governance Review |
| Date | 2026-07-24 |
| Reviewed work | RCR-006 / ADR-0011 decision package and proposed ET-047-B work order |
| Baseline verified | `HEAD`, `main`, `origin/main`, and `v0.1.0^{}` resolve to `434cf37c06c7f8652a28f9cda9fa30b99646c365` |
| Branch / upstream | `main` / `origin/main` |
| Decision scope | Decision-package review only; no Contract, Schema, Runtime, test, dependency, or lifecycle-state change |

## Evidence reviewed

- `tasks/RCR-006-invalid-request-receipt-boundary.md`
- `adr/ADR-0011-invalid-request-failure-receipt-representation.md`
- `tasks/RCR-006-ADR-0011-invalid-request-receipt-decision-package.md`
- `tasks/ET-047-B-knowledge-repository-invalid-request-receipt-amendment-work-order.md`
- `adr/ADR-INDEX.md`
- `spec/governance/traceability-matrix.md`
- `docs/knowledge-repository-contract.md` (KREP Contract 1.1)
- `schemas/knowledge/knowledge_repository_{request,receipt,response}.schema.json`
- `tasks/ET-047-A-knowledge-repository-contract-schema-manifest-amendment-execution-record.md`
- `tasks/ET-048-knowledge-repository-implementation-preflight-record.md`

## Findings

1. **Separate invalid-request receipt branch: PASS.** The current universal-receipt rule conflicts with the hybrid receipt's mandatory valid selector and caller `validation_timestamp` when the request is itself invalid. A discriminated, versioned `KREP_INVALID_REQUEST` failure-receipt branch is the smallest amendment that preserves one receipt per terminal outcome without weakening the valid-request receipt contract.
2. **Selector boundary: PASS.** Missing or invalid selector material is neither copied, repaired, normalized, nor echoed. The failure receipt records only bounded, stable findings; it cannot turn untrusted request material into a valid selector.
3. **Timestamp ownership: PASS.** Missing or invalid caller `validation_timestamp` remains a finding. Optional `runtime_observed_at` is explicitly repository observation time and is not a caller timestamp substitute, repair, or normalization.
4. **Fingerprint rule: PASS.** The complete supplied top-level JSON object or array is the only fingerprint material. It is RFC 8785 JCS canonicalized, UTF-8 encoded, and SHA-256 hashed as lowercase hexadecimal, without omission, defaults, trimming, parsing, reformatting, case folding, or semantic normalization. If JCS is unavailable, the result is `null` with a stable unavailable finding; no fallback serialization is permitted.
5. **Privacy-safe findings: PASS.** Findings are limited to stable code, one-based ordinal, and bounded field token. They exclude raw payload, selector values, timestamps, paths, secrets, and environment data. Canonical bytes are not retained.
6. **Existing-baseline consistency: PASS.** The proposal preserves REQ-12101..12109, ADR-0009, ADR-0010, and KREP Contract 1.1's deterministic, fail-closed, exact-input, no-implicit-normalization, Single Source of Truth, and no-network boundaries. It narrows only the unrepresentable invalid-request receipt case; it does not alter valid-request selector, lifecycle, or effective-period semantics.
7. **ET-047-B scope: PASS.** The work order authorizes only Contract, receipt-schema, and response-schema amendment plus synthetic Contract/Schema evidence. It explicitly excludes Runtime, file I/O, implementation tests, integrations, API, dependencies, network behavior, and release actions.

## Authorization condition and known governance boundary

The live traceability row still records **IR-042-B pending**, and no standalone Repository-resident IR-042-B review record was found. `tasks/ET-047-A-knowledge-repository-contract-schema-manifest-amendment-execution-record.md` also states that its amendment still requires independent IR-042-B review.

This review does not reconstruct, backdate, or relabel that missing review evidence. The condition is therefore:

> Before ADR-0011 is formally accepted or ET-047-B is executed, the project must resolve the current ET-047-A / IR-042-B state through a new, independently recorded review or other transparent current-state decision. It must preserve the absence of a historical standalone IR-042-B artifact rather than fabricate one.

This is an authorization-sequence condition, not a defect in RCR-006 or ADR-0011's technical decision.

## Decision

**Approved with authorization condition.** RCR-006 and the ADR-0011 recommendation are approved as the correct and minimal Contract/Schema decision for invalid-request receipts.

ADR-0011 is **technically ready for acceptance**, subject to the authorization condition above. It remains **Proposed** in this review; no lifecycle state is changed.

ET-047-B is **not yet authorized for execution**. After the condition is resolved, ADR-0011 may be accepted through a separate explicit acceptance record, and ET-047-B may then be authorized under its existing prerequisites.

ET-048 remains **Blocked**. Nothing in this review authorizes Runtime implementation, changes the preflight gate, or permits a resume.

## Verification

| Check | Result |
|---|---|
| Baseline alignment | Pass - all four references resolve to `434cf37c06c7f8652a28f9cda9fa30b99646c365`. |
| `git diff --check` | Pass. |
| IR-042-C Markdown trailing whitespace | Pass. |
| Cross-reference and amendment traceability | Pass for the reviewed RCR-006, ADR-0011, ET-047-B, ADR index, GOV-001, KREP Contract 1.1, ET-047-A, and ET-048 preflight records. |
| Decision consistency with existing baseline | Pass, with the stated IR-042-B evidence boundary. |
| Contract / Schema / Runtime modification | None. |
| Regression | Not run - this is a Markdown-only review with no executable change. |

## Next step

Resolve the ET-047-A / IR-042-B current-state evidence condition without fabricating historical evidence. Only then perform the separate ADR-0011 acceptance decision and authorize ET-047-B. ET-048 remains Blocked until ET-047-B is complete, independently reviewed, and a new preflight evaluation explicitly authorizes a resume.
