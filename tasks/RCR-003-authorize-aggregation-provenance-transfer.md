# RCR-003 - Authorize Aggregation Provenance Transfer to Research Record

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | RCR-003 |
| Type | Requirement Change Request |
| Status | **Approved** |
| Proposed date | 2026-07-22 |
| Approved date | 2026-07-22 |
| Approved by | Product Owner and Architecture Review |
| Owner | Chief Architect |
| Governing process | GOV-003 `requirement-change-process.md` |
| Governing decisions | ADR-0008 accepted; RCR-001 approved; RCR-002 approved |
| Related closed item | ET-025 / IR-020, Closed / Approved |
| Proposed future tasks | ET-028 / IR-023, not created |
| New requirements | REQ-12001 through REQ-12008 |

## Purpose

Authorize a new requirement baseline for the separately governed D5 change: carrying Aggregation provenance facts into the Research Record without turning the Research layer into an analysis, inference, ranking, trust, or decision layer. This draft does not authorize implementation and does not reopen ET-025 or IR-020.

## Problem statement

The Aggregation Contract records reference-graph provenance flags including `content_modified`, `duplicates_removed`, `conflicts_resolved`, and `trust_decision_made`. The Research Record currently records its own reference-only provenance flags, but the transfer contract does not normatively state which upstream Aggregation facts must be preserved, how name/meaning correspondence is defined, or how contradictory values fail closed. This is a requirement gap, not an implementation defect proven by this request.

## What this request would authorize if approved

Requirement and specification updates only:

1. Create immutable REQ-12001 through REQ-12008.
2. Update `spec/research/v1.1-research-requirements.md` with the D5 requirement block.
3. Update `spec/research/v1.1-research-validation-specification.md` with the Research/Aggregation provenance transfer boundary.
4. Register the new block in `spec/04-requirements-catalog.md` and `spec/governance/traceability-matrix.md`.
5. Maintain explicit traceability to ET-024 / IR-019 and ET-025 / IR-020 without changing their closed decisions or historical evidence.
6. Create an architecture impact assessment for this requirement change.

Approval of this request would authorize only the documents above. It would not authorize ET-028 implementation.

## What this request does not authorize

- Creating ET-028 or IR-023.
- Modifying `war_pro/research/foundation.py`, `tests/test_research_foundation.py`, any schema, `pyproject.toml`, `requirements-et026.txt`, CI, lockfile policy, or wheelhouse.
- Reopening ET-025 / IR-020, ET-024 / IR-019, ADR-0008, RCR-001, or RCR-002.
- Changing the Aggregation Contract or its validator.
- Introducing analysis, inference, recommendation, scoring, ranking, fusion, conflict resolution, trust decisions, search, storage, network I/O, or AI capability.
- Treating a provenance transfer as permission to perform the represented action.
- Self-approval or self-closure.

## Proposed normative requirement baseline

| ID | Proposed requirement |
|---|---|
| REQ-12001 | The Research Record shall preserve the approved Aggregation provenance facts required by the D5 transfer contract without changing the Aggregation record itself. |
| REQ-12002 | Each transferred field shall have an explicit source field, meaning, type, default/absence rule, and compatibility mapping; names alone are not sufficient evidence of equivalence. |
| REQ-12003 | Transfer shall be reference-only and shall not perform analysis, inference, ranking, recommendation, scoring, conflict resolution, or trust decisions. |
| REQ-12004 | A transferred flag that is absent, malformed, contradictory, or outside its approved value domain shall fail closed; it shall not silently default to `False`. |
| REQ-12005 | Existing ET-020 validation evidence semantics and the eight REQ-11903 Aggregation semantic checks shall remain unchanged and independently enforced. |
| REQ-12006 | The Research Record schema and Python validator responsibility boundary shall be updated together; no structure rule may be duplicated or removed without equivalence evidence. |
| REQ-12007 | The change shall preserve deterministic record material and canonical hash behavior, with transfer rules covered by focused tests and full regression. |
| REQ-12008 | The change shall remain isolated to the Research provenance transfer boundary and shall not modify the v1.0 frozen path, data/evidence/presentation layers, or runtime dependency closure. |

These requirements are approved as the RCR-003 baseline. Acceptance still does not authorize ET-028 or IR-023 implementation.

## Affected closed items

| Item | Treatment |
|---|---|
| ET-025 / IR-020 | Remains Closed / Approved. Any future implementation consumes the closed output under a requirement-change authorization; it does not rewrite the historical closure. |
| ET-024 / IR-019 | Remains Closed / Approved and unchanged. |
| ADR-0008 / RCR-001 / RCR-002 | Remain accepted/approved. D5 is outside their scopes and requires this separate decision. |

## Required future implementation gates

If this request is approved, a later ET-028 must first produce a field-level transfer matrix, update the Research schema/specification under the approved scope, implement the Builder/Validator change, add fail-closed and hash-preservation tests, run full regression, and submit IR-023. No implementation may begin merely because this request is accepted.

## Architecture and security boundary

The proposed transfer is metadata preservation only. It must not create a new capability class, network path, schema resolver, dependency, or data store. Any proposal to change the Aggregation schema, dependency closure, or runtime boundary requires a separate decision.

## Approval record

| Field | Value |
|---|---|
| Decision | **Approved** |
| Decided by | Product Owner and Architecture Review |
| Scope | Requirement baseline only; ET-028 / IR-023 implementation not authorized |

## Traceability

ET-024 / IR-019; ET-025 / IR-020; ADR-0008; RCR-001; RCR-002; GOV-003; EDS-001; EDS-VAL-001; EDS-RUNTIME-001; REQ-12001 through REQ-12008.

## Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-07-22 | Drafted D5 requirement-change baseline. No approval, task creation, implementation, schema change, or test change. |
| 1.0.0 | 2026-07-22 | Approved by Product Owner and Architecture Review. REQ-12001..12008 baseline recorded; ET-028 / IR-023 implementation remains unauthorized. |
