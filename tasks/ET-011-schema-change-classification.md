# ET-011 — Schema Change Classification

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | ET-011 |
| Version | 1.0 |
| Status | Closed ? IR-006 Approved |
| Owner | Lead Engineer |
| Related ADR | ADR-0006 |
| Related requirements | REQ-00047, REQ-00050, REQ-00051, REQ-02001..REQ-02008 |
| Related review | IR-006 |

## Purpose

Classify atomic differences between two Data Schemas without determining compatibility or modifying either Schema.

## Scope

ET-011 adds a Data-owned Schema Change Classifier, a fixed machine-readable classification report, its JSON Schema, focused tests, and IR-006 artifacts.

## Normative Statements

1. Classification SHALL describe changes and SHALL NOT calculate compatibility.
2. Any Compatibility Hint SHALL only reproduce an explicitly supplied existing Compatibility Result.
3. Output SHALL contain atomic changes in deterministic path and type order.
4. Existing compatibility logic, validation behavior, Data Schema semantics, and module boundaries SHALL remain unchanged.

## Informative Notes

`rename` and `unknown` are reserved stable taxonomy values. ET-011 intentionally does not infer renames because inference could introduce ambiguous semantics.

## Constraints

- No database, API, external source, mutation, migration, Evidence integration, compatibility rewrite, or validation rewrite.
- No Schema Change Classification may change a Schema or trigger an automated action.

## Schema Changes

- New: `schemas/data/schema_change_classification.schema.json` for the classification report only.
- Unchanged: all existing Data Schema semantics.

## Architecture Impact

None. The classifier remains in `war_pro.data`, consumes an optional existing Compatibility Result, and creates no cross-module dependency.

## Rollback Considerations

The change is additive. Rollback removes only classifier/report files, exports, Schema, tests, and governance entries.

## Deliverables

- `SchemaChangeClassifier` and immutable change/report objects.
- Stable change taxonomy and Classification Report Schema.
- Focused tests, completion report, updated traceability, and IR-006 package.

## Acceptance Criteria

- Additions, removals, type, constraint, metadata, deprecation, and documentation changes are classified atomically where applicable.
- Classification output is deterministic for identical inputs and timestamp.
- Compatibility Hint reflects only supplied Compatibility Result.
- Focused and full regression suites pass.
- IR-006 is submitted before ET-011 is closed.

## Traceability

| Requirement | Implementation | Test |
| --- | --- | --- |
| REQ-00047 | deterministic Classification Report | ordering and serialization tests |
| REQ-00050 | Schema version metadata in report | report contract test |
| REQ-00051 | Compatibility Hint consumes existing result | supplied-result test |
| REQ-02001..REQ-02008 | Data Schema governance continuity | focused and full regression tests |

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-07-19 | Authorized implementation; submitted for IR-006 after validation. |
| 1.1 | 2026-07-19 | Closed after IR-006 approval. |
