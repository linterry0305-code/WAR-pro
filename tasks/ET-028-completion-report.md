# ET-028 Completion Report - Aggregation Provenance Transfer

| Field | Value |
|---|---|
| Task | ET-028 |
| Status | Closed - IR-023 approved |
| Governing decision | RCR-003 approved 2026-07-22 |
| Review package | IR-023 |
| Evidence baseline | commit 0abc46f |
| Architecture impact | Low and contained |
| Scope | Research-only provenance transfer under REQ-12001 through REQ-12008 |

## Outcome

ET-028 implemented the approved reference-only transfer of five Aggregation provenance facts into a separate Research Record aggregation_provenance object. No Aggregation Contract, v1.0 path, dependency closure, CI, lockfile, wheelhouse, analysis, inference, ranking, recommendation, scoring, conflict-resolution, trust-decision, storage, or network capability was added.

This report records the IR-023 reviewer decision after independent review. The decision was issued by Architecture / Implementation Review, not self-declared by the implementer.

## Delivered evidence

| Stage | Evidence |
|---|---|
| S1 | docs/et-028-s1-provenance-transfer-matrix.md |
| S2 | docs/et-028-s2-research-schema-boundary-record.md |
| S3 | docs/et-028-s3-research-builder-provenance-transfer-record.md |
| S4 | docs/et-028-s4-research-validator-provenance-record.md |
| S5 | docs/et-028-s5-compatibility-and-regression-record.md |
| S6 | This report, IR-023 package, AIA confirmation, and traceability update |

## Requirement evidence

- REQ-12001/12002: S1 field-level matrix and explicit five-field namespace.
- REQ-12003: separate aggregation_provenance object; no Research-local flag remapping.
- REQ-12004: missing, malformed, contradictory, and out-of-domain values fail closed.
- REQ-12005: ET-020 evidence and all eight REQ-11903 checks remain covered by regression.
- REQ-12006: schema owns structure; Python retains only transfer boundary and existing semantics.
- REQ-12007: canonical hash, deterministic findings, and record shape remain verified.
- REQ-12008: no Aggregation/v1.0/dependency/runtime boundary change.

## Verification

| Check | Result |
|---|---|
| Research focused tests | 65 passed |
| Full regression | 238 passed |
| pip check | No broken requirements found |
| JSON Schema metaschema | Draft 2020-12 check passed |
| git diff --check | Passed; only existing line-ending warnings |
| Forbidden paths | No Aggregation Contract, v1.0, dependency, CI, lockfile, or wheelhouse changes |
| Reviewer decision | Approve - Architecture / Implementation Review |

## Closure

| Field | Value |
|---|---|
| Decision | Approve |
| Decided by | Architecture / Implementation Review |
| Decision date | 2026-07-22 |
| Evidence baseline | commit 0abc46f |
| Reviewer verdicts | 13/13 Pass |
| Recommendation | None beyond the Decision Record |

## Revision history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-22 | S6 evidence submission for ET-028; reviewer decision intentionally left open. |
| 1.1.0 | 2026-07-22 | IR-023 approved unconditionally by Architecture / Implementation Review at commit 0abc46f; ET-028 closed. |
