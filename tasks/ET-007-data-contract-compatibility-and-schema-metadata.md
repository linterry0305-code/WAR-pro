# ET-007 — Data Contract Compatibility and Schema Metadata

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | ET-007 |
| Version | 0.1-proposed |
| Status | Closed ? IR-002 Approved |
| Owner | Lead Engineer |
| Related ADR | ADR-0006 |
| Related requirements | REQ-00047, REQ-00050, REQ-00051, REQ-02001..REQ-02008 |
| Related review | IR-001 comments |

## Purpose

Propose a narrowly scoped follow-up task that makes IF-DAT-001 evolution more testable through Concrete Schema version metadata and compatibility tests.

## Scope

If authorized, ET-007 will add standard metadata to the three ET-006 Data Concrete Schemas and add tests that demonstrate permitted compatible evolution and detect a representative breaking change.

## Normative Statements

1. Each Data Concrete Schema SHALL declare `schema_version`, `compatibility`, `stability`, `introduced_in`, and `deprecated_in` metadata.
2. Compatibility tests SHALL cover at least one backward-compatible addition and one breaking required-field change.
3. ET-007 SHALL NOT change Data record semantics, introduce a database/API, or connect legacy Evidence code to the new Data contract.

## Informative Notes

The tests will validate the policy in GOV-007 at the schema-contract level. They will not implement a generic migration engine or external API compatibility framework.

## Interfaces Affected

| Interface | Proposed effect | Stability |
| --- | --- | --- |
| IF-DAT-001 | Add version/compatibility metadata around existing v0.1 contract | Experimental |

## Schema Changes

Add metadata fields only to the three existing Data Concrete Schemas. No removal or renaming of existing required business fields is proposed.

## Architecture Impact

None. The task remains inside the Data boundary and does not change module dependencies or Evidence/Knowledge independence.

## Rollback Considerations

Changes are limited to three Data Schema files and focused compatibility tests. Reverting those files restores ET-006 behavior without affecting legacy packages.

## Dependencies

- IR-001 approval and ET-006 closure.
- ADR-0006 and GOV-007.
- Explicit authorization of ET-007.

## Deliverables

- Updated Data Concrete Schema metadata.
- Contract compatibility test cases.
- ET-007 Completion Report and IR-002 review package.

## Constraints

- No feature expansion into Data ingestion, external APIs, database storage, Evidence, Knowledge, Research, Review, Decision, or Presentation.
- No breaking change without a new Design Review and an approved migration/deprecation plan.

## Acceptance Criteria

- All three Data schemas include the five governed metadata fields.
- Compatibility tests pass for the expected compatible case and fail for the representative breaking case.
- Full project regression suite passes.
- IR-002 package is submitted before the task is marked complete.

## Traceability

| Requirement | Proposed implementation | Proposed test |
| --- | --- | --- |
| REQ-00047 | schema stability metadata | compatibility tests |
| REQ-00050 | schema version metadata | compatibility tests |
| REQ-00051 | breaking-change detection | compatibility tests |
| REQ-02001..REQ-02008 | Data schema continuity | regression tests |

## Authorization Request

Request authorization to implement ET-007 only within the scope above.

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 0.1-proposed | 2026-07-19 | Initial proposal following IR-001 comments. |
| 1.0 | 2026-07-19 | Authorized, implemented, and submitted for IR-002. |
| 1.1 | 2026-07-19 | Closed following IR-002 approval. |
