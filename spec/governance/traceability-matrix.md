# Traceability Matrix ??Foundation Baseline

## Document Metadata

| Field | Value |
|---|---|
| Document ID | GOV-001 |
| Version | 1.0.0 |
| Status | Approved |
| Owner | Chief Architect |
| Approver | Product Owner |
| Effective date | 2026-07-18 |
| Related documents | DOC-000 to DOC-105, ET-000 |

## Purpose and Scope

This matrix records the governed path from Foundation requirements to specifications, objects, future implementation, tests, and review. It is limited to ET-000 governance finalisation and does not authorise implementation.

## Normative Rules

- Every approved requirement shall have one row or an approved `N/A` rationale.
- Future implementation and test references remain `Blocked ??Gate 3` until implementation is authorised.
- No requirement may be implemented without a linked specification, object where applicable, test, and review record.

## Informative Notes

Requirements are grouped by range to keep this initial matrix readable. ET-specific matrices may expand individual IDs when implementation is authorised.

## Matrix

| Requirement range | Specification | Object(s) | Implementation | Test | Review | Status |
|---|---|---|---|---|---|---|
| REQ-00001..00004 | DOC-000 | N/A ??product boundary | N/A ??no code | Document review | Specification Baseline Review | Approved |
| REQ-00005..00027 | DOC-002 | N/A ??governance | N/A ??no code | Governance document review | ET-000 Review | Approved |
| REQ-00028..00032 | DOC-100 | N/A ??governance | N/A ??no code | Governance document review | ET-000 Review | Approved |
| REQ-00033..00039 | ADR-0003, A2-001, GOV-005, GOV-006 | Design governance | Completed | Review evidence complete | Gate 3 Review | Completed |
| REQ-00040..00044 | ADR-0004, DR-001-A..D | Logical interface and module design | Completed | Review evidence complete | DR-001 | Approved |
| REQ-00045..00048 | ADR-0005, DR-001-B..C, DR-002-A..G | Logical implementation baseline design | Completed | Review evidence complete | DR-002 | Approved |
| REQ-00049..00052 | ADR-0006, GOV-007, Gate 3 review | Implementation governance | ET-006 through ET-016 closed | Regression 65 passed | Gate 3 / IR-001..IR-011 | Approved |
| REQ-01001..01012 | DOC-001, DOC-101, ARC-001..003 | Module ownership and dependency boundaries | Foundation implementation complete | Regression evidence current | Gate 1 / Gate 3 | Completed |
| REQ-02001..02008 | DOC-102, DATA-001..003, ET-006..ET-014 | Source Definition, Source Snapshot, Data Record, Integrity/Validation reports, GovernedSnapshot | ET-006..ET-014 closed | Current regression: 65 passed | IR-001..IR-009 | Completed |
| REQ-03001..03010 | DOC-103, EVD-001..003, ADR-0007, ET-015 | Evidence Package | ET-013 design closed; ET-015 closed | Current regression: 65 passed | IR-008, IR-010 | Completed |
| REQ-04001..04008 | DOC-104, KNO-001..003 | Knowledge specification | No v1.0 runtime implementation; deferred to Roadmap v1.1 | N/A for v1.0 runtime | Specification review | Approved specification; implementation deferred |
| REQ-05001..05007 | DOC-105, INT-001..003, ET-016 | Governed integration path | ET-005 and ET-016 closed | Current regression: 65 passed | Gate 3, IR-011 | Completed |

## Constraints

Production implementations are recorded only through approved Engineering Tasks and their associated Implementation Reviews.

## Acceptance Criteria

- All Requirement Catalog ranges have a traceability row.
- Each row identifies an explicit current lifecycle state.
- No row claims implementation or test completion.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-18 | Initial Foundation baseline matrix. |
| 1.1.0 | 2026-07-19 | Added A2 and DR-001 governance traceability. |
| 1.2.0 | 2026-07-19 | Added ADR-0005 and DR-002 traceability. |
| 1.3.0 | 2026-07-19 | Added ADR-0006 and Gate 3 authorization traceability. |
| 1.4.0 | 2026-07-19 | Recorded Gate 3 approval and ET-006 implementation-review state. |
| 1.5.0 | 2026-07-19 | Recorded IR-001 approval, ET-006 closure, and ET-007 proposal. |
| 1.6.0 | 2026-07-19 | Recorded ET-007 implementation and IR-002 submission. |
| 1.7.0 | 2026-07-19 | Recorded IR-002 approval, ET-007 closure, and ET-008 proposal. |
| 1.8.0 | 2026-07-19 | Recorded ET-008 implementation and IR-003 submission. |
| 1.9.0 | 2026-07-19 | Recorded IR-003 approval, ET-008 closure, and ET-009 proposal. |
| 2.0.0 | 2026-07-19 | Recorded ET-009 implementation and IR-004 submission. |
| 2.1.0 | 2026-07-19 | Recorded IR-004 approval, ET-009 closure, and ET-010 proposal. |
| 2.2.0 | 2026-07-19 | Recorded ET-010 implementation and IR-005 submission. |
| 2.3.0 | 2026-07-19 | Recorded IR-005 approval and ET-010 closure. |
| 2.4.0 | 2026-07-19 | Recorded ET-011 implementation and IR-006 submission. |
| 2.5.0 | 2026-07-19 | Recorded IR-006 approval, ET-011 closure, and Data Foundation Phase 1 completion. |
| 2.6.0 | 2026-07-19 | Recorded ET-012 implementation and IR-007 submission. |
| 2.7.0 | 2026-07-19 | Recorded IR-007 approval, ET-012 closure, and Phase 2 continuation. |
| 2.8.0 | 2026-07-19 | Historical record: ET-013 design package and IR-008 submission; superseded by ADR-0007 Accepted and ET-015 closure. |






## ET-014 Implementation Trace Extension

| Requirement range | Specification | Object(s) | Implementation | Test | Review | Status |
|---|---|---|---|---|---|---|
| REQ-02001, REQ-02003, REQ-02004, REQ-02007, REQ-02008 | DATA-001 v1.1.0, ET-014 | GovernedSnapshot, SourceDefinition, SourceSnapshot, DataRecord | `war_pro.data.acquisition.ManualTwseSnapshotAcquirer` | `tests/test_manual_twse_snapshot_acquisition.py` | IR-009 | Closed; IR-009 Approved |

## IR-008 Final Review Trace Extension

| Requirement range | Specification | Object(s) | Implementation | Test / review evidence | Review | Status |
|---|---|---|---|---|---|---|
| REQ-01008..REQ-01012, REQ-03001..REQ-03010, REQ-04001..REQ-04008, REQ-05001..REQ-05007 | EVD-DES-001, EVD-INT-001, EVD-FLOW-001, ADR-0007 | Logical Evidence Input / Evidence Package | ET-013 design closed; executable read-only Evidence Package delivered by ET-015 | IR-008 final review and IR-010 implementation review | IR-008 / IR-010 | Closed; ADR-0007 Accepted |

## ET-015 Implementation Trace Extension

| Requirement / source | Specification | Object(s) | Implementation | Test | Review | Status |
|---|---|---|---|---|---|---|
| MVP Blocking Capability #2; ADR-0007; EVD-INT-001 | MVP-B2-SCOPE-001, EVD-INT-001 | EvidenceItem, CoverageDeclaration, GapDeclaration, EvidencePackage | `war_pro.evidence.EvidencePackageGenerator` | `tests/test_read_only_evidence_integration.py` | IR-010 | Closed; IR-010 Approved |

## ET-016 Implementation Trace Extension

| Requirement / source | Specification | Object(s) | Implementation | Test | Review | Status |
|---|---|---|---|---|---|---|
| MVP Blocking Capability #3; MVP-B3-SCOPE-001 | MVP-B3-SCOPE-001 | MorningReport | `war_pro.presentation.MorningReportRenderer` | `tests/test_governed_morning_report.py` | IR-011 | Closed; IR-011 Approved |


## RC-001 Current Governance Status (Authoritative)

The table above is aligned to the current approved state. Historical revision entries retain their original dates but are not current status authority.

| Governance item | Current status | Authority |
|---|---|---|
| ADR-0007 | Accepted | Architecture Authority / IR-008 |
| ET-006 through ET-017 | Closed | Approved IR records through IR-012 |
| Product Baseline v1.0 | Frozen | Product Owner |
| Future Roadmap / Backlog | Planning only; not authorized | ROADMAP-001 / FUT-BACKLOG-001 |

## ET-017 Presentation Optimization Trace Extension

| Product condition | Implementation | Verification | Review | Current status |
|---|---|---|---|---|
| MVP-DEF-001 five-minute Morning Report; RC-002 usability blocker | `war_pro.presentation.MorningReportRenderer`; `tests/test_governed_morning_report.py` | Focused 7 passed; regression 66 passed; first pass 1,269 UTF-8 bytes / 35 lines; raw JSON excluded from first pass | IR-012 | Closed; IR-012 Approved |

## WAR Pro v1.0 Release Trace Extension

| Release condition | Evidence | Status |
|---|---|---|
| All v1.0 ET records closed | ET-006 through ET-017; Foundation and Design records closed as completed historical phases | Pass |
| All v1.0 IR records approved | IR-008 through IR-012, together with IR-001 through IR-007 | Pass |
| ADR lifecycle formalized | ADR-0002 through ADR-0007 Accepted | Pass |
| Five-minute Morning Report | ET-017 first pass: 1,269 UTF-8 bytes / 35 lines; deterministic; raw detail retained | Pass |
| Release decision | Release declaration `REL-DECL-001` | Released |

## ET-018 Knowledge Contract Foundation Trace Extension

| Requirement range | Specification | Contract / schema | Implementation evidence | Review | Status |
|---|---|---|---|---|---|
| REQ-11001 through REQ-11008 | KNO-V11-001, KNO-V11-REQ-001, KNO-V11-VAL-001, KNO-V11-REF-001, KNO-V11-COMPAT-001 | `schemas/knowledge/knowledge_record.schema.json` | `tests/test_knowledge_contract_schema.py` | IR-013 | Closed ??IR-013 Approved |

## ET-019 Knowledge Source Registry Foundation Trace Extension

| Requirement range | Specification | Contract / schema | Implementation evidence | Review | Status |
|---|---|---|---|---|---|
| REQ-11101 through REQ-11109 | KSR-V11-001, KSR-V11-REQ-001, KSR-V11-VAL-001, KSR-V11-COMPAT-001 | `schemas/knowledge/knowledge_source_registry_entry.schema.json` | `tests/test_knowledge_source_registry_schema.py` | IR-014 | Closed ??IR-014 Approved |


## ET-020 ??Knowledge Validation Pipeline

| Requirement | Specification | Implementation / verification | Status |
|---|---|---|---|
| REQ-11201 | `spec/knowledge/v1.1-knowledge-validation-pipeline-specification.md` | `war_pro/knowledge/validation.py`; focused tests | Closed ??IR-015 Approved |
| REQ-11202 | Same | contract stage and findings | Closed ??IR-015 Approved |
| REQ-11203 | Same | reference and citation stages | Closed ??IR-015 Approved |
| REQ-11204 | Same | coverage and gap stages | Closed ??IR-015 Approved |
| REQ-11205 | Same | compatibility stage | Closed ??IR-015 Approved |
| REQ-11206 | Same | Source Registry stage | Closed ??IR-015 Approved |
| REQ-11207 | `spec/knowledge/v1.1-knowledge-validation-report-contract.md` | `schemas/knowledge/knowledge_validation_report.schema.json` | Closed ??IR-015 Approved |
| REQ-11208 | Same | deterministic report tests | Closed ??IR-015 Approved |
| REQ-11209 | `tasks/ET-020-knowledge-validation-pipeline.md` | boundary scan and self review | Closed ??IR-015 Approved |
| REQ-11210 | `tasks/IR-015-et-020-knowledge-validation-pipeline.md` | focused + full regression results | Closed ??IR-015 Approved |


## ET-021 ??Historical Data Adapter Foundation

| Requirement | Specification | Implementation / verification | Status |
|---|---|---|---|
| REQ-11301 | HIS-V11-MAP-001 | `HistoricalMarketDataInput`; focused tests | Closed ??IR-016 Approved |
| REQ-11302 | HIS-V11-REQ-001 | boundary scan; no external or analysis imports | Closed ??IR-016 Approved |
| REQ-11303 | HIS-V11-META-001 | `HistoricalMetadata`; determinism test | Closed ??IR-016 Approved |
| REQ-11304 | HIS-V11-MAP-001 | `HistoricalDataAdapter`; ET-020 result valid | Closed ??IR-016 Approved |
| REQ-11305 | HIS-V11-COVERAGE-001 | generated coverage and gap test | Closed ??IR-016 Approved |
| REQ-11306 | HIS-V11-MAP-001 | in-memory Source Registry registration | Closed ??IR-016 Approved |
| REQ-11307 | HIS-V11-MAP-001 | locator equality assertion | Closed ??IR-016 Approved |
| REQ-11308 | HIS-V11-VALIDATION-REPORT-001 | ET-020 fail-closed integration | Closed ??IR-016 Approved |
| REQ-11309 | ET-021 / IR-016 | regression + boundary compliance review | Closed ??IR-016 Approved |


## ET-022 ??Macro Data Adapter Foundation

| Requirement | Specification | Implementation / verification | Status |
|---|---|---|---|
| REQ-11401 | MAC-V11-MAP-001 | `MacroEconomicDataInput`; focused tests | Closed ??IR-017 Approved |
| REQ-11402 | MAC-V11-REQ-001 | stateless adapter and runtime boundary scan | Closed ??IR-017 Approved |
| REQ-11403 | MAC-V11-META-001 | Macro Input JSON Schema | Closed ??IR-017 Approved |
| REQ-11404 | MAC-V11-MAP-001 | `MacroDataAdapter` Knowledge Record mapping | Closed ??IR-017 Approved |
| REQ-11405 | MAC-V11-COVERAGE-001 | coverage and gap test | Closed ??IR-017 Approved |
| REQ-11406 | MAC-V11-MAP-001 | in-memory official Source Registry entry | Closed ??IR-017 Approved |
| REQ-11407 | MAC-V11-MAP-001 | citation / locator equality assertion | Closed ??IR-017 Approved |
| REQ-11408 | MAC-V11-VALIDATION-REPORT-001 | ET-020 fail-closed integration | Closed ??IR-017 Approved |
| REQ-11409 | MAC-V11-COVERAGE-001 | deterministic hash test | Closed ??IR-017 Approved |
| REQ-11410 | ET-022 / IR-017 | regression and boundary review | Closed ??IR-017 Approved |


## ET-023 ??News Data Adapter Foundation

| Requirement | Specification | Implementation / verification | Status |
|---|---|---|---|
| REQ-11501 | NEW-V11-MAP-001 | `OfficialNewsInput`; focused tests | Closed ??IR-018 Approved |
| REQ-11502 | NEW-V11-REQ-001 | stateless adapter and runtime boundary scan | Closed ??IR-018 Approved |
| REQ-11503 | NEW-V11-META-001 | News Input JSON Schema | Closed ??IR-018 Approved |
| REQ-11504 | NEW-V11-MAP-001 | `NewsDataAdapter` Knowledge Record mapping | Closed ??IR-018 Approved |
| REQ-11505 | NEW-V11-COVERAGE-001 | content-preservation and gap tests | Closed ??IR-018 Approved |
| REQ-11506 | NEW-V11-MAP-001 | in-memory Official News Source Registry entry | Closed ??IR-018 Approved |
| REQ-11507 | NEW-V11-MAP-001 | citation / locator equality assertion | Closed ??IR-018 Approved |
| REQ-11508 | NEW-V11-VALIDATION-REPORT-001 | ET-020 fail-closed integration | Closed ??IR-018 Approved |
| REQ-11509 | NEW-V11-COVERAGE-001 | deterministic hash test | Closed ??IR-018 Approved |
| REQ-11510 | ET-023 / IR-018 | regression and boundary review | Closed ??IR-018 Approved |


## EDS-001 ??Engineering Development Standard

| EDS section | Source document | Evidence / review | Status |
|---|---|---|---|
| EDS-LC-001 | `engineering-lifecycle.md` | Lifecycle defined | Accepted |
| EDS-ET-001 | `engineering-task-standard.md` | ET mandatory content | Accepted |
| EDS-IR-001 | `review-standard.md` | IR checklist / approval rule | Accepted |
| EDS-ARCH-001 | `architecture-boundary-standard.md` | Boundary checklist | Accepted |
| EDS-RUNTIME-001 | `runtime-boundary-standard.md` | Runtime checklist | Accepted |
| EDS-VAL-001 | `validation-standard.md` | Validation requirements | Accepted |
| EDS-REG-001 | `regression-standard.md` | Regression requirements | Accepted |
| EDS-REPORT-001 | `completion-report-template.md` | Completion Report template | Accepted |
| EDS-PROMPT-001 | `prompt-templates.md` | ET / IR / review templates | Accepted |
| EDS-TRACE-001 | `traceability-standard.md` | Matrix update rules | Accepted |


## ET-024 ??Multi-source Aggregation Foundation

| Requirement | Specification | Implementation / verification | Status |
|---|---|---|---|
| REQ-11601 | AGG-V11-001 | Aggregation Contract / JSON Schema | Closed ??IR-019 approved |
| REQ-11602 | AGG-V11-001 | `KnowledgeAggregationEngine` | Closed ??IR-019 approved |
| REQ-11603 | AGG-V11-001 | provenance reference graph | Closed ??IR-019 approved |
| REQ-11604 | AGG-V11-001 | provenance non-action flags / tests | Closed ??IR-019 approved |
| REQ-11605 | AGG-V11-VALIDATION-001 | ET-020 constituent validation | Closed ??IR-019 approved |
| REQ-11606 | AGG-V11-VALIDATION-001 | `AggregatedKnowledgeValidator` | Closed ??IR-019 approved |
| REQ-11607 | AGG-V11-COVERAGE-001 | per-record coverage / gaps | Closed ??IR-019 approved |
| REQ-11608 | AGG-V11-001 | reordering deterministic test | Closed ??IR-019 approved |
| REQ-11609 | AGG-V11-COVERAGE-001 | contract compatibility / impact assessment | Closed ??IR-019 approved |
| REQ-11610 | EDS-001 / ET-024 | runtime boundary / regression evidence | Closed ??IR-019 approved |

## ET-025 ??Research Layer Foundation

| Requirement | Specification | Implementation / verification | Status |
|---|---|---|---|
| REQ-11701 | RES-V11-001 | Research Record Contract; JSON Schema | Closed ??IR-020 approved |
| REQ-11702 | RES-V11-001 | `ResearchBuilder` accepts validated Aggregation only | Closed ??IR-020 approved |
| REQ-11703 | RES-V11-001 | read-only/stateless/deterministic builder tests | Closed ??IR-020 approved |
| REQ-11704 | RES-V11-PROVENANCE-001 | preserved aggregation, knowledge, citation, source, coverage and gap references | Closed ??IR-020 approved |
| REQ-11705 | RES-V11-001 | provenance boundary flags and runtime boundary review | Closed ??IR-020 approved |
| REQ-11706 | RES-V11-VALIDATION-001 | `ResearchValidator`; schema syntax check | Closed ??IR-020 approved |
| REQ-11707 | RES-V11-VALIDATION-001 | invalid Aggregation fail-closed test | Closed ??IR-020 approved |
| REQ-11708 | RES-V11-VALIDATION-001 | deterministic hash and ordered findings | Closed ??IR-020 approved |
| REQ-11709 | RES-V11-PROVENANCE-001 | upstream Aggregation validation evidence retained | Closed ??IR-020 approved |
| REQ-11710 | EDS-001 / ET-025 | 11 focused tests; 116 full regression; boundary review | Closed ??IR-020 approved |

## RCR-001 ??Research Record Schema Runtime Validation Pilot (requirement baseline)

Approved 2026-07-22 by Product Owner and Architecture Review, under ADR-0008 accepted at commit `ae69bfe`. RCR-001 authorizes the requirement baseline; the requirement text is unchanged by any later planning step.

ET-026 and IR-021 planning documents were created on 2026-07-22. ET-026 implementation stages S1 through S7 executed and completed 2026-07-22; S8 evidence assembly (Completion Report, IR-021 evidence package, this traceability update) followed the same day, and Architecture / Implementation Review approved IR-021 unconditionally the same day, evidence baseline commit `35a98c25`. **REQ-11801 through REQ-11808 below are recorded as Closed ??IR-021 approved.** REQ-11701 through REQ-11710 above are unchanged by ET-026.

| Requirement | Specification | Implementation / verification | Status |
|---|---|---|---|
| REQ-11801 | RCR-001 / RES-V11-VALIDATION-001 | JSON Schema as the source of truth for contract structure | `war_pro/research/foundation.py` `_schema_findings()` (commit `4bc5708`); S6 19-row removal matrix (commit `9e02766`) ??**Closed ??IR-021 approved** |
| REQ-11802 | RCR-001 / RES-V11-VALIDATION-001 | Python retains semantic rules only; no duplicated structure rule | S6 removal matrix, `tasks/ET-026-research-record-schema-runtime-validation-pilot.md`; `test_s6_no_field_whitelist_remains_in_the_module` (commit `9e02766`) ??**Closed ??IR-021 approved** |
| REQ-11803 | RCR-001 / RES-V11-VALIDATION-001 | `aggregation_reference` semantic-version and non-empty checks retained in Python | `_aggregation_reference_findings()` in `war_pro/research/foundation.py`; `test_s6_req_11803_checks_are_retained_and_not_replaced_by_the_schema` (commit `9e02766`) ??**Closed ??IR-021 approved** |
| REQ-11804 | RCR-001 / ADR-0008 | `FormatChecker` enabled; `date-time` checker registration proven; fail closed if absent | `_build_schema_validator()` in `war_pro/research/foundation.py`; `test_s4_format_checker_is_attached_to_the_fixed_schema_validator`, `test_s4_builder_fails_closed_when_the_date_time_checker_is_missing` (commit `32bde9f`) ??**Closed ??IR-021 approved** |
| REQ-11805 | RCR-001 / ADR-0008 | Approved eight-package closure at approved pins; no `format` or `format-nongpl` extra | `pyproject.toml` `[project.dependencies]` (commit `f671e2d`); `pip check` clean ??**Closed ??IR-021 approved** |
| REQ-11806 | RCR-001 / ADR-0008 | Closed set of fixed in-repository schema paths; no caller-supplied schema | `_SCHEMA_DIRECTORY` / `_SCHEMA_PATHS` in `war_pro/research/foundation.py`; `test_s3_schema_path_is_closed_and_derived_from_the_package`, `test_s3_no_public_interface_can_supply_or_select_a_schema` (commit `d7f1877`) ??**Closed ??IR-021 approved** |
| REQ-11807 | RCR-001 / ADR-0008 | No remote `$ref`, HTTP retrieval, dynamic URI, or network I/O during validation | `test_s7_schema_declares_no_ref_or_dynamic_resolution_keywords`, `test_s7_validation_and_build_perform_no_network_io` (commit `44f9c44`) ??**Closed ??IR-021 approved** |
| REQ-11808 | RCR-001 / ADR-0008 | Exact pins, hash verification, single official PyPI source, `--only-binary=:all:`, Windows CPython 3.11+ wheelhouse | `docs/et-026-s1-supply-chain-and-wheelhouse-record.md`, `docs/et-026-s2-manifest-and-wheelhouse-install-record.md` (commits `54498bc`, `f671e2d`); `wheelhouse/` verified 12 `.whl`, 0 sdist ??**Closed ??IR-021 approved** |

## RCR-002 ??Aggregation Contract Schema Runtime Validation Pilot (requirement baseline)

Approved 2026-07-22 by Product Owner and Architecture Review, under ADR-0008 accepted at commit `ae69bfe`. RCR-002 authorizes the requirement baseline for the second ADR-0008 pilot; the requirement text is unchanged by any later planning step.

ET-027 and IR-022 planning documents were created 2026-07-22 (`tasks/ET-027-aggregation-contract-schema-runtime-validation-pilot.md`, `tasks/IR-022-et-027-aggregation-contract-schema-runtime-validation-pilot.md`, `tasks/ET-027-architecture-impact-assessment.md`). **The S7 evidence package was submitted and approved by Architecture / Implementation Review at closure baseline `5912043`.** REQ-11601 through REQ-11610 above are unchanged; REQ-11901 through REQ-11908 are closed below. Implementation and test locations are recorded in the ET-027 and IR-022 evidence packages per EDS-TRACE-001.

| Requirement | Specification | Implementation / verification | Status |
|---|---|---|---|
| REQ-11901 | RCR-002 / AGG-V11-VALIDATION-001 | JSON Schema as the source of truth for Aggregation Contract structure | Closed -- IR-022 approved |
| REQ-11902 | RCR-002 / AGG-V11-VALIDATION-001 | Python retains semantic rules only; no duplicated structure rule | Closed -- IR-022 approved |
| REQ-11903 | RCR-002 / AGG-V11-VALIDATION-001 | Cross-field/cross-array correspondence, canonical hash, and ET-020 evidence semantics retained in Python (8 items ??see AGG-V11-VALIDATION-001) | Closed -- IR-022 approved |
| REQ-11904 | RCR-002 / ADR-0008 | `FormatChecker` enabled; `date-time` checker registration proven for `generated_at`; fail closed if absent | Closed -- IR-022 approved |
| REQ-11905 | RCR-002 / ADR-0008 | Existing approved eight-package closure reused unmodified; no new package, pin, or install | Closed -- IR-022 approved |
| REQ-11906 | RCR-002 / ADR-0008 | Closed set of fixed in-repository schema paths; no caller-supplied schema | Closed -- IR-022 approved |
| REQ-11907 | RCR-002 | Local `#/$defs/...` fragment `$ref` permitted; remote/dynamic reference forms prohibited; full-traversal no-network-I/O proof required | Closed -- IR-022 approved |
| REQ-11908 | RCR-002 | No Python check removed without a documented, line-by-line equivalence proof against its candidate schema constraint | Closed -- IR-022 approved |

## RCR-003 -- Aggregation Provenance Transfer to Research Record (requirement baseline)

Approved 2026-07-22 by Product Owner and Architecture Review. RCR-003 authorized the D5 requirement baseline; ET-028 implementation and S6 evidence are complete, and Architecture / Implementation Review approved IR-023 unconditionally at commit 0abc46f. ET-024 / IR-019 and ET-025 / IR-020 remain Closed / Approved.

| Requirement | Specification | Implementation / verification | Status |
|---|---|---|---|
| REQ-12001 | RCR-003 / RES-V11-REQ-001 | Preserve approved Aggregation provenance facts without changing the Aggregation record | Closed -- IR-023 approved |
| REQ-12002 | RCR-003 / RES-V11-REQ-001 | Explicit source/meaning/type/absence/compatibility mapping for each transferred field | Closed -- IR-023 approved |
| REQ-12003 | RCR-003 / RES-V11-REQ-001 | Reference-only transfer; no analysis, inference, ranking, recommendation, scoring, conflict resolution, or trust decision | Closed -- IR-023 approved |
| REQ-12004 | RCR-003 / RES-V11-REQ-001 | Fail closed for absent, malformed, contradictory, or out-of-domain flags | Closed -- IR-023 approved |
| REQ-12005 | RCR-003 / RES-V11-REQ-001 | ET-020 evidence semantics and REQ-11903 checks remain unchanged | Closed -- IR-023 approved |
| REQ-12006 | RCR-003 / RES-V11-VALIDATION-001 | Research schema/Python boundary updated together with equivalence evidence | Closed -- IR-023 approved |
| REQ-12007 | RCR-003 / RES-V11-REQ-001 | Deterministic material and canonical hash preserved with focused/full regression evidence | Closed -- IR-023 approved |
| REQ-12008 | RCR-003 / RES-V11-REQ-001 | Isolated to Research provenance transfer; v1.0 path and dependency closure unchanged | Closed -- IR-023 approved |


## ET-028 / IR-023 - D5 Aggregation Provenance Transfer

RCR-003 approved the REQ-12001..12008 baseline on 2026-07-22. ET-028 implementation and S6 evidence are complete; Architecture / Implementation Review approved IR-023 unconditionally at commit 0abc46f. ET-025 / IR-020 remains Closed / Approved.

## ET-029 / IR-024 ? Release Readiness Evidence Refresh

ET-029 is a documentation-only evidence refresh with no new product requirement or runtime capability. Architecture / Implementation Review approved IR-024 after the existing `.venv` reproduced the ET-028 regression baseline (`238 passed`) and `pip check` reported no broken requirements. The evidence explicitly records that remote/upstream publication state is not verifiable and that current vulnerability/outdated-dependency results are not verified. `wheelhouse/` remains an unchanged, untracked governance decision point.

| Governance item | Evidence | Status |
|---|---|---|
| ET-029 release-readiness evidence | `tasks/ET-029-release-readiness-evidence-refresh.md`; `tasks/ET-029-completion-report.md`; existing `.venv` verification | Closed ? IR-024 approved |

## ET-030 / IR-025 ??Wheelhouse Asset Governance Decision

ET-030 is a documentation-only governance clarification. It confirms the existing ET-026 S2 policy: `requirements-et026.txt` is the tracked, hash-pinned installation specification, while `wheelhouse/` is a local, untracked Windows offline-install artifact intentionally left visible in Git status. IR-025 approved the evidence that all 12 current wheel hashes match the recorded hashes and that the directory is not used by runtime, tests, CI, or build automation. No new ADR or RCR applies because no architecture, requirement, dependency, interface, or implementation change is made.

| Governance item | Evidence | Status |
|---|---|---|
| ET-030 wheelhouse governance clarification | `tasks/ET-030-wheelhouse-asset-governance-decision.md`; `tasks/ET-030-completion-report.md`; `tasks/IR-025-et-030-wheelhouse-asset-governance-review.md` | Closed ??IR-025 approved |

## ET-031 / IR-026 ??Dependency Security Evidence Strategy

ET-031 is a documentation-only governance strategy. It records the approved exact/hash-pinned dependency closure and local untracked wheelhouse policy without changing either. It defines permitted future offline and online vulnerability-evidence modes, a per-run authorization boundary for online disclosure, required evidence retention, and the conditions under which a scan may truthfully be described as completed. It neither executes a scan nor authorizes installation, download, external query, or dependency-data disclosure. No new ADR or RCR applies because no architecture, requirement, dependency, interface, or implementation changes.

| Governance item | Evidence | Status |
|---|---|---|
| ET-031 dependency-security evidence strategy | `tasks/ET-031-dependency-security-evidence-strategy.md`; `tasks/ET-031-completion-report.md`; `tasks/IR-026-et-031-dependency-security-evidence-strategy-review.md` | Closed ??IR-026 approved |

## ET-032 / IR-027 ??Offline Dependency Security Scan Enablement

ET-032 performed a read-only inventory of locally available scanners, advisory datasets, SBOM/lock inputs, caches, and historical records. Its original blocker was valid: no approved offline scanner or advisory dataset with verifiable provenance and digest was present. The separately authorized ET-033 acquisition and ET-034 evidence resolved that blocker without runtime, dependency, wheelhouse, CI, remote, .gitignore, or code changes.

| Governance item | Evidence | Status |
|---|---|---|
| ET-032 offline scan enablement | tasks/ET-032-offline-dependency-security-scan-enablement.md; tasks/ET-032-completion-report.md; tasks/IR-027-et-032-offline-dependency-security-scan-review.md; ET-034 evidence | Closed - IR-027 approved for closure by IR-029 |

## ET-033 / IR-028 ??Approved Offline Security Asset Acquisition

ET-033 is governance tooling under the explicit post-ET-032 acquisition/install authorization. It retains Anchore Grype `0.112.0`, Syft `1.44.0`, and a locally validated Grype schema `v6.1.9` database outside the repository. Official release archives were SHA-256 checked against publisher checksum manifests. With automatic database updates disabled, Syft cataloged the approved hash-pinned manifest and Grype completed a local scan with no reported matches. No runtime, dependency, CI, artifact-policy, remote, or application-code change was made.

| Governance item | Evidence | Status |
|---|---|---|
| ET-033 offline security acquisition and scan evidence | `tasks/ET-033-approved-offline-security-asset-acquisition.md`; `tasks/ET-033-completion-report.md`; `tasks/IR-028-et-033-approved-offline-security-asset-acquisition-review.md` | Closed ??IR-028 approved |

## ET-034 / IR-029 - Offline Dependency Security Scan Closure and Evidence Consolidation

ET-034 revalidated the ET-033-approved Grype 0.112.0, Syft 1.44.0, and valid local schema v6.1.9 DB by version, status, and SHA-256. With update checks disabled and the local DB explicitly selected, it regenerated the manifest SBOM and completed a parseable offline vulnerability scan. Grype exited successfully with matches: []; this is limited to that database, matcher, SBOM, and timestamp and is not a claim of zero vulnerabilities. This evidence resolves ET-032's blocker.

| Governance item | Evidence | Status |
|---|---|---|
| ET-034 offline scan closure | tasks/ET-034-offline-dependency-security-scan-closure-and-evidence-consolidation.md; tasks/ET-034-completion-report.md; tasks/IR-029-et-034-offline-dependency-security-scan-closure-review.md; evidence/et-034/ | Closed - IR-029 approved |

## ET-035 / IR-030 - Dependency Freshness Governance Strategy

ET-035 is a documentation-only governance strategy for dependency-version freshness evidence. It preserves the approved eight-package, exact/hash-pinned closure and local untracked `wheelhouse/` policy. It defines reproducible check modes, source/tool boundaries, per-run authorization for online disclosure, update-evaluation criteria, evidence retention, and conditions requiring a separate implementation ET. It does not query a package index, acquire metadata, install or upgrade a package, or change runtime behavior.

| Governance item | Evidence | Status |
|---|---|---|
| ET-035 dependency freshness governance strategy | tasks/ET-035-dependency-freshness-governance-strategy.md; tasks/ET-035-completion-report.md; tasks/IR-030-et-035-dependency-freshness-governance-strategy-review.md | Closed - IR-030 approved |

## ET-036 / IR-031 - Online Dependency Freshness Assessment

Under the explicit per-run authorization to query official PyPI metadata only, ET-036 assessed all eight exact/hash-pinned closure entries without downloading, installing, upgrading, or changing a dependency. The retained JSON summary identifies the closure hashes, official endpoint, UTC query time, response digest, semantic-version selection method, marker, latest release publication time, target-Python declaration, exclusions, and limitations for each package. All eight approved pins equal the selected current stable, non-yanked, target-compatible versions; no update implementation ET is proposed. This is a time-bounded freshness result, not a security, compatibility, support, or upgrade-approval claim.

| Governance item | Evidence | Status |
|---|---|---|
| ET-036 online dependency freshness assessment | tasks/ET-036-online-dependency-freshness-assessment.md; tasks/ET-036-completion-report.md; tasks/IR-031-et-036-online-dependency-freshness-assessment-review.md; evidence/et-036/pypi-freshness-summary.json | Closed - IR-031 approved |

## ET-037 / IR-032 - Release Readiness Evidence Consolidation and Final Governance Review

ET-037 consolidated ET-029 through ET-036 and completed a final governance assessment without querying, downloading, installing, upgrading, publishing, or changing application behavior. Current regression, dependency integrity, diff hygiene, exact/hash-pinned closure governance, wheelhouse governance, and time-bounded freshness evidence pass. The assessment found a release-governance blocker: five ET-034 artifacts represented as JSON are not valid JSON because their Windows path serialization contains invalid escape sequences. The ET-034 machine-readable evidence set must be repaired or regenerated before a release-governance declaration can be approved. The absence of a remote/upstream remains a publication-operation limitation, not a finding that repository code lacks readiness.

| Governance item | Evidence | Status |
|---|---|---|
| ET-037 release-readiness consolidation and final review | tasks/ET-037-release-readiness-evidence-consolidation-and-final-governance-review.md; tasks/ET-037-completion-report.md; tasks/IR-032-et-037-final-governance-review.md; spec/governance/release-readiness-checklist.md; evidence/et-037/release-readiness-summary.json | Closed - IR-032 approved; release-governance gate not met |

## ET-038 / IR-033 - ET-034 Evidence Verification and Release-Readiness Re-evaluation

ET-038 independently parsed all six retained ET-034 JSON artifacts at baseline `f5a093f` using the Python standard-library parser and verified the required structure for the execution record, Grype result, Syft SBOM, scan summary, SHA-256 manifest, and tool/database status. The ET-037 assertion that five artifacts were invalid could not be reproduced; no ET-034 evidence value was changed. The release-governance readiness gate is approved. Remote/upstream absence remains a separate publication-operation limitation.

| Governance item | Evidence | Status |
|---|---|---|
| ET-038 ET-034 evidence verification and readiness re-evaluation | tasks/ET-038-repair-et-034-machine-readable-evidence-and-re-evaluate-release-readiness.md; tasks/ET-038-completion-report.md; tasks/IR-033-et-038-evidence-verification-and-readiness-review.md; evidence/et-038/et-034-json-validation-summary.json | Closed - IR-033 approved; release-governance readiness met |

## GOV-003 - Knowledge Repository Requirements Baseline Update

IR-040 approved the RCR-004 decision baseline and IR-041 approved its catalog/traceability update. ADR-0009 is Accepted. ET-047 is separately authorized only for contract/schema design; it does not authorize runtime, implementation, integration, API, dependencies, testing code, or release work. RCR-005, ADR-0010, and IR-042-A authorize ET-047-A only for the manifest amendment. IR-042-B independently approved ET-047-A on 2026-07-24. RCR-006, IR-042-C, and ADR-0011 Accepted authorized ET-047-B only for the invalid-request Contract/Schema amendment. IR-042-D independently approved ET-047-B. The ET-048 Resume Preflight has authorized bounded Runtime implementation.

| Requirement range | Specification / decision authority | Object(s) | Implementation | Test | Review | Status |
|---|---|---|---|---|---|---|
| REQ-12101..12109 | RCR-004; RCR-005; RCR-006; KREP-V02-DECISION-001; ADR-0009 (Accepted); ADR-0010 (Accepted); ADR-0011 (Accepted); DOC-004 v1.9.0 | ET-047 Contract / Schema, ET-047-A manifest amendment, ET-047-B invalid-request receipt amendment, and ET-048 Runtime | Runtime focused Schema-conformance tests completed | 11 focused tests and 249 full-regression tests passed | IR-040 approved; IR-041 approved; IR-042 approved; IR-042-A approved; IR-042-B approved; IR-042-C approved with authorization condition resolved by IR-042-B; IR-042-D approved; IR-043 Not Approved superseded by IR-043-R1 Approved | ET-048 Closed; v0.2.0 release readiness remains Not Ready |

## GOV-008 - Windows Desktop MVP Architecture Decision and Requirements Registration

RCR-007 authorized, and ADR-0012 (Accepted) decided, the v0.3.0 Windows Desktop MVP architecture: exclusive reuse of the V1 stack (`evidence`/`decision`/`committee`/`reports`), Tkinter as the sole GUI toolkit, Raw-Records-only input with a mandatory full four-stage pipeline, PyInstaller `--onedir` packaging, no code signing (with explicit SmartScreen/checksum disclosure), and a new binary-asset Release Gate requirement. The Governed stack (`war_pro/knowledge`, `war_pro/research`, `war_pro/data/acquisition.py`, `war_pro/presentation`, `war_pro/platform`) is explicitly out of scope. GOV-008 itself was a requirement/catalog/traceability baseline registration only and created no implementation. Component implementation has since been separately authorized and committed by ET-054 (`d6035e19563235824708ae9fbd8be533981273eb`), ET-055 (`936a61db8e1efa43be42b0e78631070abcaea75a`), ET-056 (`e524ece55fdec6102fda14524bfa0553d60d54cb`), ET-057 (`eece362289ecb9ffb32b63656d8a9d5abd160664`), ET-058 (`fd03b4e8de5e2c6b46b94613a4c87abf78ef735a`), ET-059 (`64e95472c0172998fed1664b5fea4883cf238d76`), ET-061 (`61c7c469e49b786d87e97bb1c522e6335201c985`), and ET-061-R1 (`5f2c4c43eec99f18f4c0fda40515f2146909d17d`): `desktop_app/` exists with **seven substantive production modules** — `resource_locator.py`, `application/analysis_service.py`, `application/export_service.py`, `shell/composition.py`, `shell/main_window.py`, `shell/run_controller.py`, and `__main__.py` — plus three package `__init__.py` files, and **seven** Desktop test modules, the seventh being `tests/test_desktop_app_shell_validation_workflow.py`, added by ET-059. **A Desktop Shell skeleton, a `MainWindow`, a dependency composition root, a working `python -m desktop_app` entry point, a source-selection / user-triggered-analysis / error-presentation validation workflow, and a Report Preview / Export / Overwrite Confirmation / Explicit Open Output Action workflow now exist at source level, and Tkinter is the source-level verified GUI toolkit.** No PyInstaller `.spec` file, build, `dist/`, or binary exists, and no packaging tool has been installed. This section's implementation status was reconciled by GOV-009 after IR-051 Condition C1; further reconciled by GOV-010 after IR-056 Observation O-9 (ET-057 consumer-integration falsifications); further reconciled by GOV-011 after IR-060 Observation O-11 (five ET-058 falsifications); further reconciled by **GOV-012** after IR-064's own independent finding that this section and the Catalog had fallen stale (an **underclaim**, not an overclaim) with respect to ET-059 — the production-module and test-module counts, the absence of a validation workflow, and the not-implemented state of REQ-12205/12206/12207/12208/12221 all needed correction; and reconciled by **GOV-013** after **IR-072**'s organization-independent confirmation that IR-070's Conditions **C-1** and **C-2** (opened against ET-061) are discharged — this section's absence of the Export workflow was itself an underclaim, and **ET-061** and **ET-061-R1** are recorded below as **Closed**. This section is further reconciled by **GOV-014** after **IR-075**'s organization-independent confirmation that ET-062 (PyInstaller onedir packaging and frozen resource-resolution verification, commit `fc8c47a4cb35ee8a7d388916bb9321b215f421c9`) is eligible for closure — **ET-062** is recorded below as **Closed**, and REQ-12212 is advanced from "not implemented" to "implemented at source level (engineering-complete), release-unverified." **GOV-013** is also now recorded as **Closed**, confirmed by **IR-073** (organization-independent, Approved with Observation, no Defect and no blocking Condition), discharging its prior "Complete — independent review pending" status. Each has been corrected in place rather than annotated; superseded wording is retained only in the GOV-011, GOV-012, GOV-013, and GOV-014 Execution Records. This section is further reconciled by **GOV-015**, which records **GOV-014** as **Closed** — confirmed by **IR-076** (organization-independent, Approved with Observation, no Defect and no blocking Condition) — and registers **Desktop Packaging Governance Baseline v2** as **Frozen**: content/reviewed commit `a516372afe133c88416b0fa3e2e8aeaf046610ad` (GOV-014's own reconciliation commit), independently certified by IR-076 at commit `cd566fd4e8e4dde76fcd2a6d5d8414f9097c8bd6`, registered by GOV-015's own commit, which is also the new starting baseline for any future Work Order. This Freeze records governance-baseline internal consistency only and creates no release-readiness claim. This section is further reconciled by **GOV-016** after **IR-079**'s organization-independent confirmation (Approved with Observation, no Defect and no blocking Condition, commit `1d1183a9293bbb6dca3d20505154c512288f518e`) that **ET-063** (Windows 11 Frozen Binary Smoke Test and Subprocess Validation, commit `9894068d38044ebb1c5b1e10f44880747f64fee9`) is eligible for closure — **ET-063** is recorded below as **Closed**, and REQ-12213/REQ-12215 are advanced from "partially implemented"/"not implemented" to "implemented (engineering-complete), release-unverified." **RB-1** and **RB-5** are additionally recorded **Discharged** by GOV-016 — the first individual Release Blocker discharges in this Repository's history, a disclosed judgment call reasoned in the GOV-016 Work Order §5, not a mechanical carry-forward. REQ-12212 remains exactly as GOV-014 left it; **REQ-12215 remains implemented (engineering-complete), release-unverified**, as just stated; **REQ-12214, REQ-12216, and REQ-12217 remain not implemented** (GOV-018 corrects this range's wording only — see below — changing no Requirement's or Release Blocker's recorded state); every other Release Blocker (RB-2, RB-3, RB-4, RB-6, RB-7, RB-8, RB-9, RB-10, RB-11, RB-12) remains exactly as previously recorded; and v0.3.0 remains not release-ready. This section is further reconciled by **GOV-017**, a governance-ratification cycle (not a requirement reconciliation) triggered by **IR-080** (organization-independent review of GOV-016, Approved with Observation, commit `a1df6f94d30234e98629bed4c7ead560d3373379`). GOV-017 formally **ratifies, as a one-time, non-precedential act**, the authorization deviation IR-080 Finding 1 identified (GOV-016's own commit of IR-079, `1d1183a9293bbb6dca3d20505154c512288f518e`, within GOV-016's own authoring session, ahead of that session's explicit file authorization) as a disclosed **Minor Nonconformance** — content-neutral, local-only, no history rewrite required or recommended, and explicitly not a precedent for any future agent to commit outside a governing instruction's explicit authorization; a future-authorization rule is recorded in the GOV-017 Execution Record, restoring the pattern every GOV cycle before GOV-016 already followed. GOV-017 further **ratifies RB-1's discharge with qualification**, writing its discharge-criterion boundary into this record (see the REQ-12201..12222 row's Status cell below): RB-1's discharge covers real OS-process-level launch/GUI-readiness/clean-exit lifecycle evidence and bundled-config-resource presence, matching RB-1's own literal historical wording and this Repository's own IR-061 distinction between "frozen binary end-to-end" and "complete user workflow"; it does not cover the full analysis-to-export workflow driven inside the frozen binary itself, nor installer/distribution/checksum/release-artifact identity (RB-4/RB-9/RB-11, unaffected). REQ-12213/REQ-12215 states and RB-2 through RB-12 are independently reconfirmed unchanged by GOV-017; no release-readiness claim is made. This section is further reconciled by **GOV-018**, a documentation-only reconciliation of RB-10's carried-forward membership range: the recurring **REQ-12214..12217 remain not implemented** phrasing used above (echoing GOV-015/GOV-016/GOV-017's own wording) is a stale range that still literally includes **REQ-12215**, contradicting this same section's own record that REQ-12215 is **implemented (engineering-complete), release-unverified** (GOV-016, unchanged by GOV-017). GOV-018 changes no Requirement's or Release Blocker's recorded state — REQ-12215 remains **implemented (engineering-complete), release-unverified** and **RB-5 remains Discharged**, exactly as before — and corrects only RB-10's going-forward membership description to its three still-outstanding constituent Requirements, **REQ-12214, REQ-12216, and REQ-12217**. **RB-10 itself remains Standing**: no single constituent Requirement's completion discharges RB-10; all three must be implemented and reconciled by a future GOV cycle first. No other Release Blocker is touched, and v0.3.0 remains not release-ready. This section is further reconciled by **GOV-019** after **IR-086**'s organization-independent confirmation (Approved, no Defect and no blocking Condition, commit `8f3935f14d9aaf64c947b3b0008f1eda15f7af5d`) that **ET-065** (Unsigned Binary and Windows SmartScreen Disclosure, commit `d3df094c023733eb9541823dd02a0742f6a3b55d`) is eligible for closure — **ET-065** is recorded below as **Closed**, and **REQ-12217** is advanced from "not implemented" to "implemented (documentation-complete), release-unverified": `docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md` discloses the binary is unsigned and that SmartScreen may warn, matching REQ-12217's own text, but its content is not yet embedded in a v0.3.0 Release Notes/Declaration (none exists), so this is documentation-complete, not unqualified implementation. **RB-8** is additionally recorded **Discharged** by GOV-019 — a disclosed judgment call, reasoned in the GOV-019 Work Order §5, applying the same literal-satisfaction reasoning GOV-016 used for RB-1/RB-5: RB-8's own Standing criterion (IR-058 §23, "no document exists") is now satisfied by a real, accurate, twice-independently-reviewed document; this discharge is not a release-readiness claim. **RB-10**'s remaining constituent Requirements are narrowed from REQ-12214, REQ-12216, and REQ-12217 to **REQ-12214 and REQ-12216** — **RB-10 itself remains Standing**. Every other Release Blocker (RB-1, RB-5 Discharged by GOV-016; RB-2, RB-3, RB-4, RB-6, RB-7, RB-9, RB-11, RB-12 unchanged) remains exactly as previously recorded, and v0.3.0 remains not release-ready. This section is further reconciled by **GOV-020** after **IR-090**'s organization-independent confirmation (Approved, no Defect, commit `63f662b01e62cf9e88003016c7d1bdde7aa6c1a3`) that **ET-067** (Security Asset Lifecycle Strategy) governs future asset reuse/refresh, and after **IR-092**'s organization-independent confirmation (Approved with Observation, no Defect, one disclosed Minor Nonconformance, commit `5ef47afc1cc5d507737e8c663cb073495255a1f7`) that **ET-066-R1** (Resume Packaging-Time Dependency Offline Security Review and SBOM Evidence, commit `a9a3172657c61f81e50f46afa9c64c58a1bb128f`, executed under ET-067 §4.6 Reuse Authorization) is eligible for reconciliation. Advances **REQ-12216** from "not implemented" to **implemented (engineering-complete), release-unverified**, citing ET-066-R1's SBOM (`packaging-time-dependencies.sbom.json`) and Grype scan (`packaging-time-dependencies.grype.json`, `matches: []`) of the seven-package packaging-time closure, produced under a disclosed, bounded database-staleness override (`GRYPE_DB_MAX_ALLOWED_BUILT_AGE=336h`) authorized per ET-067 §4.6 — read through ADR-0012 D5's own gloss resolving REQ-12216's compound text ("release binary and any newly introduced packaging-time dependency") to a single, dependency-level obligation, a disclosed interpretive judgment call. Records **RB-6** ("Offline security review") as **Discharged** — literal-satisfaction reasoning identical in kind to GOV-016's RB-1/RB-5 and GOV-019's RB-8 discharges, qualified to dependency-level evidence (the eight-package runtime closure, ET-033/034/038, and the seven-package packaging-time closure, ET-062/066/066-R1) and explicitly **not** covering any scan of the compiled binary's own bytes (no such obligation is or has ever been defined in this Repository) nor a Release Gate discharge. **Does not discharge RB-7** ("SBOM") — explicit judgment call: ET-066-R1's SBOM covers the packaging-time closure only; the pre-existing, differently-governed ET-034/ET-038 SBOM of the runtime closure was never cited as RB-7 evidence by any v0.3.0-era GOV cycle from GOV-009 through GOV-019, and this cycle does not retroactively combine the two into a unified v0.3.0-release SBOM claim — **RB-7 remains Standing**. Narrows **RB-10**'s remaining constituent Requirements from REQ-12214 and REQ-12216 to **REQ-12214 only**; **RB-10 itself remains Standing** on that sole remaining, not-implemented constituent. **Ratifies, as a one-time, non-precedential act** mirroring GOV-017's ratification of the IR-079 commit-authorization deviation, **IR-092 §8.7's Minor Nonconformance finding** (the total absence of any ET-066-R1 Work Order document, partially disclosed) as a disclosed, content-neutral, non-blocking historical fact — explicitly not a license for any future ET to omit a physical Work Order document. Every other Release Blocker (RB-1, RB-5 Discharged by GOV-016; RB-8 Discharged by GOV-019; RB-2, RB-3, RB-4, RB-9, RB-11, RB-12) remains exactly as previously recorded, and v0.3.0 remains not release-ready. This section is further reconciled by **GOV-021** after **IR-099**'s organization-independent confirmation (Approved with Observation, no Defect and no blocking Condition, commit `3f9701c7b4120555ecc1593e76d30aeff64c03e4`) that **ET-070** (Checksum Generation and Publication Preparation, commit `e82f72a66c0ebde9f7f6a8e4e5ad63297a107fa0`) is eligible for closure — **ET-070** is recorded below as **Closed**, and **REQ-12214** is advanced from "not implemented" to **implemented (engineering-complete), release-unverified**, citing ET-070's fresh SHA-256 checksum generation for both the ZIP and EXE release artifacts and the byte-identical `WAR-Pro-v0.3.0-SHA256SUMS.txt` manifest, independently re-derived a fourth time and confirmed accurate with zero discrepancies by IR-099. **This advancement is deliberately capped, not unqualified**: REQ-12214's own text requires the checksum to be **published**, and no publication (push, tag, GitHub Release, or external upload) has occurred — ET-070's own release-notes draft remains headed `DRAFT — UNPUBLISHED`. **Disclosed, release-boundary-specific judgment call, and this cycle discharges no Release Blocker**: GOV-021 records **RB-4** as remaining **Standing** — real, independently-verified checksum-engineering evidence now exists, and RB-4's literal wording may appear technically satisfied by that evidence alone, but RB-4 tracks REQ-12214 within ADR-0012 D5's end-user-verification purpose, and REQ-12214's explicit `published` condition remains unmet; this is not a rejection of ET-070/IR-099's evidence and not a reinterpretation of RB discharge doctrine generally. **RB-9** (the binary-asset Release Gate) remains **Standing** — checksum-engineering evidence alone does not satisfy the complete Release Gate. **RB-10**'s sole remaining constituent (REQ-12214) is unchanged by name; **RB-10 itself remains Standing**, because REQ-12214 remains release-unverified and its publication condition remains unresolved. **RB-11** remains **Standing** — no push, tag, GitHub Release, or publication authorization exists anywhere in the Repository, independently reconfirmed by ET-070 §11 and IR-099 §13. Every other Release Blocker (RB-1, RB-5 Discharged by GOV-016; RB-8 Discharged by GOV-019; RB-6 Discharged by GOV-020; RB-2, RB-3, RB-7, RB-12) remains exactly as previously recorded, and v0.3.0 remains not release-ready. This section is further reconciled by **GOV-024**, an RB-7 (SBOM) reconciliation disposition, triggered by **ET-071** (SBOM Reconciliation Evidence, commit `4a389a8fd16f1b471d7a51490ce1e2463a3c4b4b`) and independently confirmed by **IR-109** (organization-independent review of ET-071, Approved with Observation, no Defect, commit `da69da5f0918981058682bf3ec559412f9a3ec96`) — IR-109 §21 found ET-071's evidence "eligible to be cited as input to a future GOV cycle's own RB-7 disposition decision," and this cycle is that GOV cycle. Records **RB-7** ("SBOM") as **Discharged**: v0.3.0 now has an independently validated reconciliation of the runtime and packaging-time Python dependency SBOM scopes — the 8-package runtime closure (`evidence/et-034/requirements-et026.sbom.json`, ADR-0008/RCR-001) and the 7-package packaging-time closure (`evidence/et-066-r1/packaging-time-dependencies.sbom.json`, ADR-0012/RCR-007), 15 components total, zero overlap, zero version conflicts, both source SBOMs hash-verified and the reconciliation independently re-verified three times (ET-071's own SBOM Identity Preflight, IR-108's same-session second recomputation, IR-109's organization-independent third recomputation) — closing the exact gap GOV-020 named: "no session has ever performed the work of reconciling the two SBOMs into one current, cross-verified, unified v0.3.0-release SBOM statement." **This discharge does not assert an exhaustive compiled-binary, bootloader, native-component, or binary-byte vulnerability inventory, and does not itself constitute or authorize a Release Gate discharge (RB-9, unaffected, Standing).** REQ-12216 and RB-6 (Discharged, qualified to dependency-level evidence, GOV-020) are unchanged and not re-litigated by this cycle. Every other Release Blocker (RB-1, RB-5 Discharged by GOV-016; RB-8 Discharged by GOV-019; RB-6 Discharged by GOV-020; RB-2, RB-3, RB-4, RB-9, RB-10, RB-11, RB-12) remains exactly as previously recorded, and v0.3.0 remains **not release-ready** — RB-4, RB-9, RB-10, RB-11, and RB-12 each remain independently sufficient standing blockers. `tasks/RR-002-v0.3.0-release-readiness-review.md`'s own **Not Ready** Gate Decision, recorded 2026-08-07 before ET-071 existed, is a historical snapshot and is not itself edited by this cycle.

| Requirement range | Specification / decision authority | Object(s) | Implementation | Test | Review | Status |
|---|---|---|---|---|---|---|
| REQ-12201..12222 | RCR-007 (Approved); ADR-0012 (Accepted); DOC-004 v1.19.0; GOV-008; GOV-009; GOV-010; GOV-011; GOV-012; GOV-013 (Closed, IR-073); GOV-014 (Closed, IR-076); GOV-015; GOV-016; GOV-017 (governance ratification, not a requirement reconciliation) | `desktop_app/application/analysis_service.py` (ET-054, integrated with the Resource Locator by ET-057); `desktop_app/application/export_service.py` (ET-055); `desktop_app/resource_locator.py` (ET-056, REQ-12213 resolution capability); `desktop_app/shell/main_window.py`, `desktop_app/shell/composition.py`, `desktop_app/shell/__init__.py`, `desktop_app/__main__.py` (ET-058, Desktop Shell skeleton and application entry point); `desktop_app/shell/run_controller.py` and the extended `main_window.py`/`composition.py` (ET-059, Desktop Validation Workflow; ET-061, Report Preview and Export Workflow; ET-061-R1, export-state remediation); `desktop_app.spec` (ET-062, repository root, PyInstaller onedir packaging spec); `tests/test_desktop_app_pyinstaller_spec.py` and `tests/test_desktop_app_pyinstaller_packaging.py` (ET-062); `tests/test_desktop_app_windows_smoke.py` (ET-063); ET-055 through ET-059, ET-061, ET-061-R1, ET-062, and ET-063 Work Orders and Execution Records | Component implementation complete for the Application Service, Export Service, and Resource Locator (commits `d6035e1`, `936a61d`, `e524ece`). Production consumer integration **complete** (ET-057, commit `eece362`), preserved unchanged by ET-058 and ET-059 — `AnalysisService` obtains its default config directory from `ResourceLocator().config_dir()`, resolved per instance inside `__init__` and never at module import, failing closed with no fallback to a source-tree or working-directory path; no `Path(__file__).resolve().parents[N]` resource computation survives anywhere in `desktop_app/` except the Locator's own sanctioned single point at `desktop_app/resource_locator.py:69` (ADR-0012 D7). Desktop Shell skeleton, application entry point, and dependency composition root **implemented at source level** (ET-058, commit `fd03b4e8`) — a Tkinter-only `MainWindow` in `shell/main_window.py`, the sole module in the Repository importing a GUI toolkit; a thin `python -m desktop_app` entry point with stable exit codes `0`/`1`; one composition root `build_services()`. **Desktop Validation Workflow implemented at source level** (ET-059, commit `64e95472`) — an injectable source-selection seam (`desktop_app/shell/run_controller.py`) limited to Raw Records JSON, with the actual format enforcement remaining `JsonFileAdapter.load`; a user-triggered analysis action calling `AnalysisService.analyze_file` exactly once per activation, on a real background thread (`threading.Thread`, independently proven non-blocking), with results marshalled to the main thread only through an `after_scheduler` seam — no widget is mutated from the worker thread; a closed six-state `RunState`/immutable `ViewState` model; validation-error (`ValueError`/`OSError`) vs. runtime-error (`AnalysisError`) vs. unexpected-exception (uncaught, never swallowed, never reported as success) classification, with no third, catch-all clause; a root-exists-only, best-effort visible startup-error dialog (`show_error_dialog`) layered on top of the still-unconditional `stderr` signal — never attempted before a root exists, and never by constructing a second, unmanaged root. **No window-close cancellation of an in-flight run exists.** At ET-059, the Shell and workflow added no second resource resolver and called no `ExportService` method; **ET-061** (commit `61c7c469e49b786d87e97bb1c522e6335201c985`) subsequently added the Report Preview / Export / Overwrite Confirmation / Explicit Open Output Action workflow — `RunController.export()`/`_run_export()`/`open_output()` in `desktop_app/shell/run_controller.py`, calling `ExportService.export(...)` as the sole write path and never a second write mechanism, with `desktop_app/shell/main_window.py` extended with a preview `Text` widget and export/open-output controls. **ET-061-R1** (commit `5f2c4c43eec99f18f4c0fda40515f2146909d17d`) subsequently remediated a dialog/publish-ordering defect (F-1: two of five export status strings were structurally unreachable) and a stale-export-state defect (F-2: a failed retry could disable access to a still-valid prior export), restructuring `ViewState`'s export fields into two orthogonal, invariant-asserted groups — `output_directory` is now a property derived from `export_result`, eliminating the wrong-folder risk structurally rather than by gating; the invariant is stated in the type's docstring and asserted by `_assert_export_invariants` on every published state. **This is source-level implementation only.** Frozen runtime end-to-end **partially discharged by ET-062** (commit `fc8c47a4cb35ee8a7d388916bb9321b215f421c9`): a real `desktop_app.spec` (`--onedir` semantics only, `exclude_binaries=True` + `COLLECT(...)`, never `--onefile`) packages exactly the four required `config/*.yaml` files, and a real onedir build was independently verified — by ET-062 and independently re-confirmed by IR-075 §3–§4 — to resolve all four config files from the real, on-disk bundle, content-identical to source, CWD-independent, outside the Repository source tree, containing no unauthorized Repository resource directory (`war_pro`, `schemas`, `docs`, `references`, `spec`, `adr`, `tasks`, `examples`, `templates`, `wheelhouse` all independently confirmed absent). PyInstaller `6.21.0` was acquired build-time-only from PyPI (`https://pypi.org/simple`), SHA-256 `7fae06c494ce0ebfe6bd3055c0e409def884f63af2e3705d06bd431ad9237fc7` independently re-verified against PyPI's own JSON API by IR-075 §2, never added to `pyproject.toml` — the ADR-0008/RCR-001 eight-package runtime dependency closure is **unchanged**. That residual gap (IR-075 Finding F-2) is now discharged by **ET-063** (commit `9894068d38044ebb1c5b1e10f44880747f64fee9`, Windows 11 Frozen Binary Smoke Test and Subprocess Validation): a real OS subprocess of the built `WAR Pro.exe`, launched with no host-process monkeypatch, reached a visible top-level window titled `"WAR Pro"` owned by that exact subprocess PID and exited on its own, through the application's own unmodified `WM_DELETE_WINDOW`/`mainloop()` lifecycle, at exit code `0`, in response to a native `WM_CLOSE` message — reproduced twice by ET-063's own opt-in run, reviewed same-session by **IR-078** (Approved with Observation), and independently re-executed twice more by **IR-079** (organization-independent, Approved with Observation, no Defect and no blocking Condition, commit `1d1183a9293bbb6dca3d20505154c512288f518e`). Disclosed, unchanged limitation: neither reads the child process's own `sys.frozen`/`sys._MEIPASS` directly — no legitimate seam exists without a new product-only hook, none was added. **ET-063 is Closed** (IR-078 session-level supporting review; IR-079 organization-independent review, Approved with Observation, no Defect and no blocking Condition — GOV-016). A complete Report Preview / Export / Overwrite Confirmation / Explicit Open Output Action workflow exists at source level (ET-061/ET-061-R1), a real, verified onedir packaging build exists at source level (ET-062), and a real frozen-binary launch/run/exit lifecycle is now engineering-evidenced (ET-063); none of the three is release- or binary-verified, and release work (checksum publication, offline security review, SBOM, signing, Release Notes/Declaration, tag, GitHub Release) has not started | `tests/test_desktop_app_analysis_service.py` (11 passed); `tests/test_desktop_app_analysis_service_resource_resolution.py` (16 passed); `tests/test_desktop_app_export_service.py` (17 passed); `tests/test_desktop_app_resource_locator.py` — focused 42 passed, 1 skipped; `tests/test_desktop_app_shell.py` (**115 passed**, up from ET-058's 102 — the increase is `run_controller.py` joining pre-existing parametrized static guards, not a new behavioural claim); `tests/test_desktop_app_shell_startup_errors.py` (14 passed); `tests/test_desktop_app_shell_validation_workflow.py` (ET-059 — 34 passed, headless: no real Tk root, no real file dialog, no real event loop; the one test exercising the real background-thread default uses `threading.Event`, not `sleep`; ET-061 — 63 passed, +29 for Preview/Export/Cancel/Overwrite/Open-Output/Error/Static-Guard/Architecture-Boundary coverage; ET-061-R1 — **88 passed**, +25 for the F-1/F-2 remediation and the `ViewState` export invariant, mutation-verified — 14 of the 25 new cases fail when the two changed production files are reverted to ET-061's committed content, confirmed independently by IR-072); full regression **552 passed, 1 skipped, 2 pre-existing `jsonschema.RefResolver` deprecation warnings** from `tests/test_knowledge_repository_runtime.py:7` (498 + 29 + 25, by addition only — no existing test's outcome changed, independently re-executed by IR-072 in an isolated `git worktree`); `pip check` pass; `git diff --check` pass. The skipped case is the symlink-escape test, unrelated to ET-058/ET-059/ET-061/ET-061-R1. One production path — `ShellView`'s two `ttk` statements — remains **not directly covered by the repository test suite**, the same disclosed evidence-boundary category as ET-058's `build_placeholder_content`. **ET-062**: `tests/test_desktop_app_pyinstaller_spec.py` — **5 passed** (always run); `tests/test_desktop_app_pyinstaller_packaging.py` — **4 passed** (opt-in, gated behind `ET062_RUN_PYINSTALLER_BUILD=1`, real isolated onedir build); full regression **556 passed, 1 failed, 5 skipped, 2 warnings** (+5 static tests, +4 opt-in-skipped by default, 0 new failures — the one known failure is the same pre-existing, disclosed, byte-unmodified GOV-013-era Catalog-version-guard node, independently re-confirmed unchanged by IR-075 §7); `git diff --check` clean; `pip check` clean. **ET-063**: `tests/test_desktop_app_windows_smoke.py` — 2 cases, default-skipped (win32-only, opt-in `ET063_RUN_WINDOWS_SMOKE_TEST=1`), **2 passed** on ET-063's own opt-in run and independently re-executed **2 passed** twice more by IR-079 (four passing runs total, fresh onedir builds/PIDs/window handles each time); full regression after ET-063 **556 passed, 1 failed, 7 skipped, 2 warnings** (+2 opt-in-skipped by default, 0 new failures, same pre-existing Catalog-version-guard node, independently re-confirmed unchanged by IR-079); `git diff --check` clean; `pip check` clean | IR-048 (GOV-008); IR-049 (ET-055); IR-050 (ET-056, same-session); IR-051 (ET-056 independent closure — Conditionally Approved, conditions C1/C2 discharged by GOV-009); IR-055 (ET-057 — session-level supporting review); IR-056 (ET-057 — organization-independent approval, commit `738cf76`); IR-059 (ET-058 — session-level supporting review); IR-060 (ET-058 — organization-independent approval, commit `c051d9cf`); IR-063 (ET-059 — **session-level supporting review**, Approved with Observation, produced in the same session by the same agent that authored the Work Order and implementation; **not organizationally independent, by its own disclosure**); IR-064 (ET-059 — **organization-independent approval**, Approved with Observation, no defect and no condition, commit `722af0b`, which independently re-derived every claim from the Repository rather than accepting IR-063's or the Execution Record's prose); IR-068 (ET-061 — **session-level supporting review**); IR-070 (ET-061 — **organization-independent review**, Conditionally Approved pending Conditions C-1 and C-2, commit `61c7c469`; superseded IR-069, which disclosed itself as not organizationally independent); IR-071 (ET-061-R1 — **session-level supporting review**, produced in the same session by the same agent that authored and executed the remediation Work Order; **not organizationally independent, by its own disclosure**; recorded C-1/C-2 as "discharged-pending-confirmation," explicitly deferring ratification of the `ViewState` invariant's departure from IR-070's literal wording to an organization-independent reviewer); IR-072 (ET-061-R1 — **organization-independent review**, Approved with Observation, commit `acd57e69734a73e1a205b2e747cf0ed2cb3e2a6a`, which independently re-derived every claim — including re-executing the full regression suite in an isolated `git worktree` — rather than accepting IR-071's or the Execution Records' prose, and ratified the invariant departure IR-071 declined to self-ratify; confirmed **Conditions C-1 and C-2 discharged**); IR-074 (ET-062 — **session-level supporting review**, Approved with Observation — session-level only, explicitly **not** organizationally independent by its own disclosure); IR-075 (ET-062 — **organization-independent review**, Approved with Observation, no Defect and no blocking Condition, commit `8231ee79b4ce838728bfc71e8e318de35f616fa0`, which independently re-derived every claim — including one externally-verified PyPI SHA-256 provenance re-check and a re-executed default-suite full regression — rather than accepting IR-074's or the Execution Record's prose); IR-073 (GOV-013 — **organization-independent governance review**, Approved with Observation, no Defect and no blocking Condition, commit `fe2c7cf5545ffe01ce21633ad4a85e2a0aa00155`, confirming GOV-013's ET-061/ET-061-R1 closures correct and flagging non-blocking Finding G-1, corrected by this GOV-014 cycle); IR-078 (ET-063 — **session-level supporting review**, Approved with Observation, produced in the same session by the same agent that authored the Work Order and the smoke-test module; **not organizationally independent, by its own disclosure**); **IR-079** (ET-063 — **organization-independent review**, Approved with Observation, no Defect and no blocking Condition, commit `1d1183a9293bbb6dca3d20505154c512288f518e`, which independently re-derived every claim — including re-executing the opt-in Windows smoke test twice more, with fresh onedir builds, fresh subprocess PIDs, and fresh window handles — rather than accepting IR-078's or the Execution Record's prose, and additionally supplemented a child/descendant-process check (`Win32_Process`/`ParentProcessId`) beyond what ET-063's own evidence covered); **ET-054 has no Independent Review — recorded as an evidence boundary, not inferred as approved** | Resource Locator component **implemented**; AnalysisService integration **implemented**; Desktop Shell skeleton, application entry point, and dependency composition root **implemented at source level**; **Desktop Validation Workflow implemented at source level**; **Report Preview and Export Workflow implemented at source level**; **PyInstaller onedir packaging and frozen resource-resolution verification implemented at source level** (ET-062); Tkinter framework boundary **verified at source level**; import inertness **verified**; startup fail-closed seam **verified**; background execution **verified non-blocking**; component, integration, and workflow tests **verified**; frozen simulation seam **verified**; real-bundle frozen config-resolution **verified** (ET-062; not a `sys._MEIPASS` simulation); frozen binary **subprocess** end-to-end **engineering-evidence discharged by ET-063** (IR-075 Finding F-2, closed by real, independently-reproduced OS-subprocess launch/GUI-readiness/clean-exit evidence — IR-078, **IR-079**); **overall REQ-12213 implemented (engineering-complete), release-unverified**, advanced by **GOV-016** — not release- or checksum-verified. **ET-059 Closed** (IR-063 session-level supporting review; IR-064 organization-independent approval); ET-058 Closed at source level; **ET-061 Closed** (IR-068 session-level supporting review; IR-070 organization-independent review, Conditionally Approved pending Conditions C-1/C-2); **ET-061-R1 Closed** (IR-071 session-level supporting review; IR-072 organization-independent review, Approved with Observation, confirming Conditions C-1 and C-2 discharged); **ET-062 Closed** (IR-074 session-level supporting review; IR-075 organization-independent review, Approved with Observation, no Defect and no blocking Condition); **ET-063 Closed** (IR-078 session-level supporting review; IR-079 organization-independent review, Approved with Observation, no Defect and no blocking Condition, commit `1d1183a9293bbb6dca3d20505154c512288f518e`); GOV-011 Closed; **GOV-013 Closed** (IR-073, organization-independent, Approved with Observation, no Defect and no blocking Condition — discharging GOV-013's prior "Complete — independent review pending" status); **GOV-014 Closed** (IR-076, organization-independent, Approved with Observation, no Defect and no blocking Condition, discharging GOV-014's prior "Complete — independent review pending" status). **Desktop Packaging Governance Baseline v2 Frozen** by **GOV-015** — content/reviewed commit `a516372afe133c88416b0fa3e2e8aeaf046610ad` (GOV-014), certified by IR-076 at `cd566fd4e8e4dde76fcd2a6d5d8414f9097c8bd6`, registered by GOV-015's own commit, which is the new starting baseline for future Work Orders; this Freeze is a governance-consistency registration only, not a release-readiness claim. This row covers a requirement range and promotes nothing beyond the above: REQ-12201, REQ-12202, REQ-12203, REQ-12204, REQ-12209, REQ-12211, REQ-12219, REQ-12220, and REQ-12222 are **implemented at source level** only — not release verified, not binary verified, and not end-to-end complete; REQ-12210 (overwrite confirmation, both its fail-closed precondition and its user-facing confirmation surface) is now likewise **implemented at source level** only; REQ-12212 (packaging, ADR-0012 D4/D12) is now likewise **implemented at source level (engineering-complete), release-unverified** — ET-061's Execution Record originally mis-mapped the "open output folder" action to REQ-12212, corrected by ET-061-R1's appended Correction Addendum to map that action to REQ-12222/D11 instead (preserved, not advanced), and REQ-12212's own, correctly-mapped evidence is instead ET-062's `desktop_app.spec` and its independently-verified real onedir build; REQ-12205, REQ-12206, REQ-12207, REQ-12208, and REQ-12221 are **partially advanced** (REQ-12221 specifically: real background execution verified non-blocking, but no window-close cancellation exists — not fully advanced); REQ-12218 is a **preserved prohibition**, not a product capability; **REQ-12215 remains implemented (engineering-complete), release-unverified**, exactly as advanced by GOV-016 and left unchanged by GOV-017; and **REQ-12214, REQ-12216, and REQ-12217 remain not implemented** — **GOV-018** corrects this range's wording only (it previously read "REQ-12214..12217," a stale phrasing that literally, and incorrectly, included the already-advanced REQ-12215), changing no Requirement's or Release Blocker's recorded state. No checksum, offline security review, SBOM, unsigned-binary/SmartScreen disclosure, or v0.3.0 Release Gate exists. The Windows 11 Smoke Test's own engineering evidence (REQ-12215; RB-5) is recorded **Discharged** below, per GOV-016/GOV-017; that discharge is not itself a Release Gate discharge. **GOV-016** records **RB-1** ("frozen binary end-to-end validation on a real PyInstaller `--onedir` build") and **RB-5** ("Windows 11 smoke test") as **Discharged**, citing ET-063/IR-078/IR-079's real, independently-reproduced OS-subprocess launch/GUI-readiness/clean-exit evidence — the first individual Release Blocker discharges in this Repository's history, a disclosed judgment call (GOV-016 Work Order §5), not a mechanical carry-forward; RB-1/RB-5 discharge is explicitly **not** a release-readiness claim (no checksum, security review, SBOM, signing, or Release Gate evidence exists). **GOV-017 ratifies RB-1's discharge with qualification**: the discharge covers real OS-process-level launch, GUI-readiness (exact-PID window match), bundled-config-resource presence, and clean-exit lifecycle evidence for the frozen onedir binary — it does **not** cover the full Import→Analysis→Committee→Report→Preview→Export workflow driven inside the frozen binary process itself (never exercised by ET-063's smoke test, which only launches and closes the GUI window; that workflow remains verified only at source level against the interpreter), and does not cover installer/distribution/checksum/release-artifact identity (RB-4, RB-9, RB-11, all independently reconfirmed standing and unaffected). GOV-017 also formally ratifies, as a one-time, non-precedential act, the IR-080-identified authorization deviation in GOV-016's own commit of IR-079 (`1d1183a9293bbb6dca3d20505154c512288f518e`) as a disclosed **Minor Nonconformance** — see `tasks/GOV-017-...-work-order.md` / `-execution-record.md` for the full ratification record and the future-authorization rule it establishes. Every other blocker from IR-058 remains exactly as previously recorded: RB-2 is advanced at source level only, not discharged; RB-3, RB-4, RB-6, RB-7, RB-8, RB-9, **RB-10** (Standing — **GOV-018** narrows its remaining constituent Requirements to **REQ-12214, REQ-12216, and REQ-12217**; completing fewer than all three does not discharge RB-10), RB-11 all **stand**; **RB-12 (IR-060 O-10) is advanced by ET-059's visible startup-error dialog for the window-construction-failure path, but not fully discharged — a pre-root failure remains `stderr`-only.** No checksum, security-review, SBOM, or signing RB item is release-verified by this or any prior cycle. **Release blocking: Yes**. **GOV-018** (documentation-only): reconciles RB-10's carried-forward membership range with REQ-12215's already-advanced status; changes no Requirement's or Release Blocker's recorded state; makes no release-readiness claim. **GOV-019**: records **ET-065 Closed** (IR-085 session-level; IR-086 organization-independent, Approved, no Defect, no blocking Condition); advances **REQ-12217** to **implemented (documentation-complete), release-unverified**; records **RB-8 Discharged** (disclosed judgment call, §5 of the GOV-019 Work Order); narrows RB-10's remaining constituents to **REQ-12214 and REQ-12216** (**RB-10 remains Standing**); makes no release-readiness claim; **Release blocking: Yes** retained. **GOV-020**: advances **REQ-12216** to **implemented (engineering-complete), release-unverified**, citing ET-066-R1's SBOM/Grype-scan evidence under ET-067 §4.6 Reuse Authorization (IR-090/IR-092 organization-independent); records **RB-6 Discharged** (disclosed judgment call, qualified to dependency-level evidence, not a binary-byte scan); records **RB-7 remains Standing** (a packaging-time-only SBOM is insufficient for a Release Blocker scoped to the whole v0.3.0 release; disclosed judgment call); narrows **RB-10**'s remaining constituents to **REQ-12214 only** (RB-10 remains Standing); ratifies IR-092 §8.7's Minor Nonconformance (ET-066-R1's missing Work Order) as non-precedential, mirroring GOV-017; makes no release-readiness claim; **Release blocking: Yes** retained. **GOV-021**: records **ET-070 Closed** (IR-098 session-level; **IR-099** organization-independent, Approved with Observation, no Defect, no blocking Condition); advances **REQ-12214** to **implemented (engineering-complete), release-unverified**, citing ET-070's formal SHA-256 checksum generation and manifest, independently re-verified by IR-099; **REQ-12214's publication component remains explicitly unmet** — no checksum has been published; **this cycle is reconciliation-only and discharges no Release Blocker**: records **RB-4** as remaining **Standing** (disclosed, release-boundary-specific judgment call — engineering evidence exists but the requirement's own `published` condition is unmet, not a rejection of ET-070/IR-099); **RB-9** remains **Standing**; **RB-10** remains **Standing** on its sole remaining constituent REQ-12214; **RB-11** remains **Standing** — no push/tag/GitHub Release/publication exists; makes no release-readiness claim; **Release blocking: Yes** retained. **GOV-024**: RB-7 (SBOM) reconciliation disposition, triggered by **ET-071** and independently confirmed by **IR-109** (organization-independent, Approved with Observation, no Defect); records **RB-7 Discharged** — v0.3.0 now has an independently validated reconciliation of the runtime (ET-034/ET-038, 8 packages) and packaging-time (ET-066-R1, 7 packages) SBOM scopes, zero overlap, closing the exact gap GOV-020 named (no prior cycle had reconciled the two SBOMs into one unified v0.3.0-release SBOM statement); **does not** assert compiled-binary, bootloader, or native-component inventory, and **does not** discharge RB-9; REQ-12216 and RB-6 unchanged; makes no release-readiness claim; **Release blocking: Yes** retained. |
