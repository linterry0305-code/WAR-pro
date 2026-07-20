# ET-006 — Platform and Data Contract Foundation

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | ET-006 |
| Version | 1.0 |
| Status | Closed ? IR-001 Approved |
| Owner | Lead Engineer |
| Approver | Product Owner / Architecture Authority |
| Related ADR | ADR-0002 through ADR-0006 |
| Related requirements | REQ-00009..00011, REQ-00023..00024, REQ-00034..00037, REQ-00040..00052, REQ-02001..REQ-02008 |

## Purpose

Create the smallest production foundation that makes the approved Data boundary concrete and testable without modifying the legacy Evidence, Decision, or Committee implementations.

## Scope

ET-006 creates an isolated `war_pro.platform` and `war_pro.data` package with immutable Data-domain models, an in-memory Data catalog for controlled use and tests, concrete JSON Schemas for core Data records, explicit contract errors, and unit tests.

## Normative Statements

1. The implementation SHALL expose the concrete realization of logical IF-DAT-001 only through `war_pro.data` public exports.
2. Source definitions, snapshots, and data records SHALL preserve provenance, timestamps, and immutable record content.
3. Repository reads SHALL fail explicitly when a source or snapshot is unavailable.
4. ET-006 SHALL NOT integrate, refactor, or change existing `evidence`, `decision`, `committee`, scripts, or reports.
5. Concrete schemas SHALL be versioned under `schemas/data/` and match the ET-006 Data models.

## Informative Notes

The in-memory catalog is an implementation seam for early validation and unit tests. It is not the selected production database and does not decide future storage technology.

## Inputs

- Gate 3 Implementation Authorization.
- IF-DAT-001 Data Read Contract.
- DR-002-A Logical Data Model.
- GOV-007 Interface Versioning Policy.

## Outputs

- `war_pro.platform` error boundary.
- `war_pro.data` immutable Data models, contract, and in-memory catalog.
- JSON Schemas for Source Definition, Source Snapshot, and Data Record.
- Unit tests and ET-006 completion report.

## Interfaces Affected

| Interface | Effect | Stability |
| --- | --- | --- |
| IF-DAT-001 Data Read Contract | First concrete internal implementation | Experimental |

## Schema Changes

New Concrete Schema v0.1 files only. No migration of existing schemas or legacy Evidence formats is included.

## Architecture Impact

None. ET-006 implements approved Data and Platform ownership without changing any layer dependency. Evidence and Knowledge remain independent upstream inputs.

## Rollback Considerations

All ET-006 files are additive and isolated under `war_pro/`, `schemas/data/`, and `tests/`. If the task must be rolled back, remove only those listed files; legacy packages remain untouched.

## Dependencies

- Gate 3 authorization approved.
- DR-001 and DR-002 approved.
- No unresolved architecture or design blocker.

## Deliverables

- Source code and Concrete Schemas.
- Unit tests.
- ET-006 Completion Report.
- Traceability updates.

## Constraints

- No external data ingestion, API, database, frontend, Research, Review, Decision, Presentation, or ET-006 expansion beyond this scope.
- No backward-incompatible change to legacy packages.
- Any future connection from legacy Evidence code to IF-DAT-001 requires a separately reviewed ET.

## Acceptance Criteria

- Models reject invalid identifiers and preserve immutable mapping payloads.
- Catalog requires known source definitions and matching snapshot provenance.
- Reads return immutable records and raise explicit contract errors for absent data.
- JSON Schemas load as valid JSON and describe the required provenance/timestamp fields.
- New and existing test suites pass.
- No legacy source file is modified by ET-006.

## Definition of Done

- All deliverables exist and acceptance criteria have passing evidence.
- Requirement-to-code-to-test traceability is updated.
- Self Review and Implementation Review package are submitted.
- No architecture change or breaking contract change is introduced.

## Traceability

| Requirement | Implementation target | Test target |
| --- | --- | --- |
| REQ-02001..REQ-02004 | `war_pro.data.models`, schemas/data | `tests/test_war_pro_data.py` |
| REQ-02005..REQ-02008 | `war_pro.data.repository`, `war_pro.data.contracts` | `tests/test_war_pro_data.py` |
| REQ-00010, REQ-00034 | public contract and explicit errors | `tests/test_war_pro_data.py` |
| REQ-00023, REQ-00024 | task constraints and scoped implementation | ET-006 self review |

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-07-19 | Initial controlled production task after Gate 3 approval. |
| 1.1 | 2026-07-19 | Closed following IR-001 approval. |
