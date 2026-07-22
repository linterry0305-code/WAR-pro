# ET-028 - Aggregation Provenance Transfer to Research Record

| Metadata | Value |
|---|---|
| Task | ET-028 |
| Status | **Closed - IR-023 approved** |
| Governing standard | EDS-001 |
| Governing decision | ADR-0008, accepted; RCR-003, approved 2026-07-22 |
| Related closed item | ET-025 / IR-020, Closed / Approved |
| Review | IR-023, Approved - closed by Architecture / Implementation Review |
| Architecture impact | Low and contained; see `ET-028-architecture-impact-assessment.md` |
| Requirements | REQ-12001 through REQ-12008 |

## Purpose

Implement the approved D5 requirement baseline: preserve selected Aggregation provenance facts in the Research Record as reference-only metadata. This task does not reopen ET-025 or change the Aggregation Contract.

## Authorization boundary

ET-028 is authorized by RCR-003 to implement only the Research provenance transfer boundary. The work must preserve existing Research and Aggregation contract meanings, fail closed on ambiguous transfer state, and remain free of analysis, inference, ranking, recommendation, scoring, conflict resolution, trust decisions, storage, network, or AI capability.

## Explicit prohibitions

ET-028 shall not modify the Aggregation Contract or validator, ET-024/IR-019, ET-027/IR-022, the v1.0 frozen path, data/evidence/presentation layers, dependency closure, CI, lockfile policy, or wheelhouse. It shall not implement any capability represented by a provenance flag.

## Planned stages

| Stage | Scope | Status |
|---|---|---|
| S1 | Field-level source/meaning/type/absence/compatibility transfer matrix; confirm exact Aggregation and Research fields | **COMPLETED 2026-07-22** |
| S2 | Research requirements/schema and validation-boundary implementation under REQ-12001..12008 | **COMPLETED 2026-07-22** |
| S3 | ResearchBuilder transfer implementation with explicit fail-closed handling | **COMPLETED 2026-07-22** |
| S4 | ResearchValidator, canonical hash, deterministic findings, and retained ET-020/REQ-11903 checks | **COMPLETED 2026-07-22** |
| S5 | Focused negative/positive tests, compatibility tests, and full regression | **COMPLETED 2026-07-22** |
| S6 | Completion Report, IR-023 evidence package, traceability update, and review submission | **COMPLETED 2026-07-22** |

Each stage requires its own evidence and must not silently expand the boundary. S4-S6 are not complete merely because an earlier stage passes.

## Definition of Done

- [x] S1 field-level transfer matrix completed; evidence docs/et-028-s1-provenance-transfer-matrix.md.
- [x] S2 Research schema declares aggregation_provenance with closed fields and exact constants; evidence docs/et-028-s2-research-schema-boundary-record.md.
- [x] S3 ResearchBuilder transfers all five approved Aggregation provenance fields with explicit fail-closed checks; evidence docs/et-028-s3-research-builder-provenance-transfer-record.md.
- [x] S4 ResearchValidator accepts valid transferred provenance, rejects tampered or missing provenance through schema findings, and preserves canonical hash, deterministic ordering, and existing semantic checks; evidence docs/et-028-s4-research-validator-provenance-record.md.
- [x] S5 focused positive/negative, compatibility, and full-regression tests pass; evidence docs/et-028-s5-compatibility-and-regression-record.md.
- [x] REQ-12001..12008 implemented without changing their meaning.
- [x] Missing, malformed, contradictory, and out-of-domain transfer values fail closed.
- [x] Existing ET-020 evidence semantics and REQ-11903 checks remain effective.
- [x] Canonical material, hash, deterministic findings, and public report shape are verified.
- [x] No Aggregation/v1.0/dependency/runtime boundary changes are present.
- [x] Focused tests and full regression pass.
- [x] IR-023 reviewer decision recorded by Architecture / Implementation Review; no self-approval.

## Rollback

Rollback is a single revert of ET-028 implementation and governance commits. No data migration is expected; persistent state and serialized historical records are not modified.

## Traceability

REQ-12001 through REQ-12008; RCR-003; ADR-0008; ET-025 / IR-020; EDS-001; EDS-VAL-001; EDS-RUNTIME-001; EDS-TRACE-001; EDS-LC-001; IR-023.

## Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-07-22 | Planned ET-028 after RCR-003 approval. No implementation started. |
| 0.2.0 | 2026-07-22 | Architecture Review completed; S1 authorized for execution. No S1 evidence or implementation produced yet. |
| 0.3.0 | 2026-07-22 | S1 completed as read-only field-level transfer matrix. Proposed aggregation_provenance namespace keeps Aggregation flags distinct from Research-layer flags; S2 remains not started. |
| 0.4.0 | 2026-07-22 | Architecture Review authorized S2. No schema or implementation change has started. |
| 0.5.0 | 2026-07-22 | S2 and S3 completed together: the Research schema now declares the closed aggregation_provenance object and ResearchBuilder transfers it with explicit fail-closed checks. S4 remains not started. |
| 0.6.0 | 2026-07-22 | S4 verified ResearchValidator acceptance/rejection, schema findings, canonical hash independence, deterministic ordering, and preservation of existing semantic checks. S5 remains not started. |
| 0.7.0 | 2026-07-22 | S5 completed focused compatibility coverage and full regression. Existing Builder shape, Aggregation validity, provenance separation, and non-mutation behavior remain verified. S6 remains not started. |
| 0.8.0 | 2026-07-22 | S6 evidence assembly completed: Completion Report, IR-023 evidence package, AIA implementation confirmation, and traceability update submitted. ET-028 remains pending reviewer decision. |
| 0.9.0 | 2026-07-22 | IR-023 approved unconditionally by Architecture / Implementation Review at evidence baseline commit 0abc46f; ET-028 closed. |


## S2/S3 implementation evidence

S2 and S3 were executed together because the Research schema must accept the new aggregation_provenance object before the Builder can emit it. The schema adds a closed object with the five approved fields and exact constants. ResearchBuilder copies those fields without defaults or aliases, and rejects missing, malformed, contradictory, or out-of-domain provenance even when an injected upstream validator reports valid. Existing Research-local provenance remains separate. S4 subsequently verified the ResearchValidator path; broader compatibility and final regression evidence remain S5 scope.

Evidence: docs/et-028-s2-research-schema-boundary-record.md, docs/et-028-s3-research-builder-provenance-transfer-record.md.

## S4 ResearchValidator evidence

S4 verified the formal ResearchValidator path for the transferred provenance object. A valid Builder record remains valid. Removing the object or a required member, changing aggregation_mode, or changing a non-action flag produces stable schema findings after canonical hash recomputation; no content-hash mismatch is used to disguise the result. Existing ET-020 evidence semantics, REQ-11903 checks, canonical hash handling, report shape, and deterministic ordering remain unchanged. No duplicate Python structural rule was added because these constraints are the Research schema's responsibility. S5 subsequently added compatibility coverage and full regression evidence.

Evidence: docs/et-028-s4-research-validator-provenance-record.md.

## S5 compatibility and regression evidence

S5 added an explicit compatibility matrix over the existing Builder API with absent, flat, and nested metadata. Every case preserves the established Research Record field set plus the authorized aggregation_provenance object, keeps Research-local provenance distinct, leaves the source Aggregation record unchanged, and continues to pass Aggregation validation. The complete focused Research suite and full repository regression both pass. S6 subsequently assembled the Completion Report, IR-023 evidence package, AIA confirmation, and traceability update.

Evidence: docs/et-028-s5-compatibility-and-regression-record.md.

## S6 closure submission

S6 assembled the Completion Report, IR-023 evidence package, Architecture Impact confirmation, and traceability update. The evidence baseline is the current working tree because no implementation commit has been created yet. ET-028 is completed for implementation purposes but remains pending the independent IR-023 reviewer decision. No reviewer verdict, approval, closure, or recommendation is declared here.

## Closure

| Field | Value |
|---|---|
| Decision | Approve |
| Decided by | Architecture / Implementation Review |
| Decision date | 2026-07-22 |
| Evidence baseline | commit 0abc46f |
| Reviewer verdicts | 13/13 Pass |
| Scope outcome | REQ-12001 through REQ-12008 implemented; no out-of-scope capability introduced |
