# DOC-004 ??WAR Pro Requirements Catalog

## Document Metadata

| Field | Value |
|---|---|
| Document ID | DOC-004 |
| Version | 1.13.0 |
| Status | Approved — baseline retained; deferred scope remains explicit |
| Owner | Chief Architect |
| Approver | Product Owner |
| Last updated | 2026-07-30 |
| Related documents | DOC-000 to DOC-105 |

## Purpose and Scope

This catalog is the authoritative registry for Foundation Requirement IDs. Requirement IDs are immutable identifiers: a retired ID shall never be reassigned to a different meaning.

## Normative Requirements

| ID | Summary | Source |
|---|---|---|
| REQ-00001..00004 | Product boundary, user responsibility, traceability, MVP focus | DOC-000 |
| REQ-00005..00027 | Specification governance, traceability, gates, AI safety | DOC-002 |
| REQ-00028..00032 | Foundation document governance, precedence, impact assessment | DOC-100 |
| REQ-00033..00039 | Architecture Milestone A2, design review, and review package governance | ADR-0003, A2-001, GOV-005, GOV-006 |
| REQ-00040..00044 | Interface First, module design cards, directional dependencies, Change Impact, and DR-001 package governance | ADR-0004, DR-001-A..D |
| REQ-00045..00048 | Design Traceability, dependency direction, interface stability, and Gate 3 review package governance | ADR-0005, DR-001-B..C, DR-002-A..G |
| REQ-00049..00052 | ADR lifecycle, interface versioning, breaking-change, and Gate 3 authorization governance | ADR-0006, GOV-007, GATE-003-REVIEW |
| REQ-01001..01007 | Architecture flow, separation, modularity, fail-closed behaviour | DOC-001 |
| REQ-01008..01012 | Layer dependency direction and future-layer scope control | DOC-101 |
| REQ-02001..02008 | Data acquisition, raw preservation, validation, snapshots, catalog, failure handling | DOC-102 |
| REQ-03001..03010 | Evidence object, provenance, quality, freshness, conflict, coverage | DOC-103 |
| REQ-04001..04008 | Knowledge sources, citation, approval, versioning, independence, disclosure | DOC-104 |
| REQ-05001..05007 | Cross-layer contracts, integration, traceability, compatibility, migration, scope control | DOC-105 |
| REQ-11601..11610 | Multi-source Aggregation Foundation: additive reference-graph contract, read-only/stateless/deterministic processing, provenance and constituent-validation preservation, fail-closed validation, compatibility, and EDS-001 runtime boundary | AGG-V11-REQ-001, AGG-V11-001, AGG-V11-VALIDATION-001, ET-024, IR-019 |
| REQ-11701..11710 | Research Layer Foundation: versioned Research Record contract, valid Aggregation references, read-only/stateless/deterministic fail-closed builder, provenance and validation-evidence preservation, prohibited-intelligence boundary, deterministic validation, and EDS-001 compliance | RES-V11-REQ-001, RES-V11-001, RES-V11-PROVENANCE-001, RES-V11-VALIDATION-001, ET-025, IR-020 |
| REQ-11801..11808 | Research Record schema runtime validation baseline: schema as the source of truth for structure, Python for semantics, `FormatChecker` and `date-time` registration, approved dependency closure, closed schema path set, no remote `$ref` or network I/O, installation integrity | RCR-001, ADR-0008, RES-V11-REQ-001, RES-V11-VALIDATION-001 |
| REQ-11901..11908 | Aggregation Contract schema runtime validation baseline: schema as the source of truth for structure, Python for cross-field/cross-array semantics and ET-020 evidence, `FormatChecker` and `date-time` registration, unmodified reuse of the approved dependency closure, closed schema path set, local `#/$defs/...` fragment `$ref` permitted with all remote/dynamic forms prohibited, equivalence-proof-before-removal discipline | RCR-002, ADR-0008, AGG-V11-REQ-001, AGG-V11-VALIDATION-001 |
| REQ-12001..12008 | D5 Aggregation provenance transfer baseline: explicit field mapping, reference-only semantics, fail-closed absence/contradiction handling, preservation of ET-020/REQ-11903/hash/determinism, and isolation from v1.0/runtime dependencies | RCR-003, RES-V11-REQ-001, RES-V11-VALIDATION-001 |
| REQ-12101..12109 | Bounded file-backed Knowledge Repository baseline: versioned read-only contract; fixed-manifest membership; deterministic exact selector, lifecycle and effective-period eligibility; reuse of existing validation; hybrid receipt ownership; closed-path/no-network operation; deterministic fail-closed outcomes; v1.0 and existing-contract preservation; release-safe compatibility evidence | RCR-004, ADR-0009 (Proposed), IR-040, KREP-V02-DECISION-001 |
| REQ-12201..12222 | Windows Desktop MVP baseline: Tkinter-only GUI toolkit; exclusive reuse of the V1 stack (`evidence`/`decision`/`committee`/`reports`); exclusion of `war_pro.data.acquisition` and all network I/O; Raw-Records-only input with mandatory full four-stage pipeline execution; fail-closed halt-on-failure with readable error presentation; automatic four-artifact output with overwrite confirmation; real-directory-only output (no PyInstaller temp-path writes); PyInstaller `--onedir` packaging with correct frozen config-resource resolution; SHA-256 checksum, Windows 11 smoke test, and offline security review before release; unsigned-binary/SmartScreen disclosure; no Knowledge Repository/TWSE/network claim; single orchestration call site; non-blocking GUI thread model; no unauthorized external URL/process launch | RCR-007, ADR-0012 (Accepted) |

## Informative Notes

Detailed wording is owned by the source document. This catalog is an index, not a competing specification.

## Constraints

- Requirements for Review, Decision, and Presentation are `TBD` until their respective specifications exist.
- REQ-11801..11808 is an **authorized requirement baseline with implementation not started**. Registration here does not authorize creating ET-026 or IR-021, nor any implementation.
- REQ-11601..11610 and REQ-11701..11710 were registered by ET-040 as a catalog-index reconciliation. Their detailed wording and the closed ET-024 / IR-019 and ET-025 / IR-020 evidence remain in their original authoritative records; this registration neither rewrites those baselines nor changes requirement meaning, lifecycle status, implementation, tests, schemas, or review decisions.
- REQ-11901..11908 is an **authorized requirement baseline with implementation completed and IR-022 closed**.
- REQ-12101..12109 is an **authorized requirement baseline with implementation not started**. RCR-004's selector and hybrid-receipt decisions are the authoritative requirement basis; ADR-0009 remains Proposed. This registration does not authorize ET-047, ET-048, a Contract, Schema, Runtime, API, code, test, dependency, or release change.
- REQ-12001..12008 is an **authorized requirement baseline with implementation not started**. Registration here does not authorize creating ET-028 or IR-023, nor any implementation.
- REQ-12201..12222 is an **authorized requirement baseline that is partially implemented**: component-level implementation and integration-level verification are complete for the config-resource-resolution path, while binary-level end-to-end validation is not. RCR-007 and ADR-0012 (Accepted) remain the authoritative requirement basis; the state recorded here is a GOV-009 traceability reconciliation, updated by GOV-010 after ET-057 and by GOV-011 after ET-058, of already-authorized work — not a new or amended requirement. As of commit `fd03b4e8de5e2c6b46b94613a4c87abf78ef735a` (ET-058; reviewed by IR-059 session-level and by IR-060 organization-independent at commit `c051d9cf7553ca0efc155059b00cb8278e09b725`), building on commit `eece362289ecb9ffb32b63656d8a9d5abd160664` (ET-057; reviewed by IR-055 session-level and by IR-056 organization-independent at commit `738cf7669f04e796ff33e63db3b8675e72a4e4c0`): (a) **Resource Locator component — implemented** (`desktop_app/resource_locator.py`, ET-056), with the Application Service (`desktop_app/application/analysis_service.py`, ET-054) and Export Service (`desktop_app/application/export_service.py`, ET-055) likewise implemented, and the **Desktop Shell skeleton, application entry point, and dependency composition root — implemented at source level** (ET-058: `desktop_app/shell/main_window.py`, `desktop_app/shell/composition.py`, `desktop_app/shell/__init__.py`, `desktop_app/__main__.py`), where `main_window.py` is the only module in the Repository that imports a GUI toolkit, **Tkinter is the source-level verified toolkit** with no prohibited toolkit anywhere in `desktop_app/`, and the ADR-0008 / RCR-001 dependency closure is **unchanged at exactly eight packages** (`pyproject.toml` untouched, no `[build-system]`, `[project.scripts]`, or `[gui-scripts]` entry); (b) **component and integration tests — verified** (`tests/test_desktop_app_resource_locator.py`, `tests/test_desktop_app_export_service.py`, `tests/test_desktop_app_analysis_service.py`, the ET-057 integration module `tests/test_desktop_app_analysis_service_resource_resolution.py`, 16 cases, and the ET-058 modules `tests/test_desktop_app_shell.py`, 102 cases, and `tests/test_desktop_app_shell_startup_errors.py`, 14 cases, 116 focused cases in total; reviews IR-049, IR-050, IR-051, IR-055 session-level supporting review, IR-056 organization-independent approval, IR-059 session-level supporting review, IR-060 organization-independent approval); (c) **production consumer integration — discharged** (ET-057): `AnalysisService` obtains its default config directory from `ResourceLocator().config_dir()`, resolved per instance inside `__init__` and never at module import, failing closed with no fallback to a source-tree or working-directory path, while an explicitly supplied `config_dir` retains priority and constructs no Resource Locator (ADR-0012 D7); the ET-058 Shell **preserves that single resolution path** — it constructs `AnalysisService()` with no `config_dir`, builds no second `ResourceLocator`, and computes no `Path(__file__)...parents[N]`, working-directory, or executable-directory fallback of its own; (d) **frozen runtime end-to-end behaviour — not completed**: no PyInstaller `.spec` file, build, or binary exists, so the resolution seam is evidenced only by controlled `sys.frozen` / `sys._MEIPASS` simulation, which is **not** a binary end-to-end demonstration. REQ-12213 is therefore **partially implemented** and must not be recorded as satisfied, verified, closed, or complete until (d) is discharged. Requirement states as reconciled by GOV-011, none of them a release or binary claim: **implemented at source level** — REQ-12201 (Tkinter is the sole GUI toolkit; corrected by GOV-011 from the pre-ET-058 "not implemented" state, which HEAD falsified), REQ-12202, REQ-12203, REQ-12204, REQ-12219, REQ-12220, and REQ-12222 (no external URL or process launch exists in any owned code path), each guarded by test over every `desktop_app/` source; **partially advanced** — REQ-12206 and REQ-12207, whose orchestration seam and startup-level halt exist while no pipeline run is triggered and no per-stage halt presentation exists, and REQ-12213 as set out above; **preserved prohibition** — REQ-12218, preserved and test-guarded rather than implemented as a product capability. REQ-12209/12211 have their write-side mechanics and REQ-12210 its fail-closed precondition in ET-055, while REQ-12210's user-confirmation surface, REQ-12205, REQ-12208, REQ-12212, REQ-12214..12217, and REQ-12221 remain **not implemented**. No complete user workflow, file selection, validation presentation, complete error presentation, report preview, or export interaction exists. This registration continues to authorize no GUI code, `.spec` file, binary build, Contract, Schema, Runtime, API, dependency, or release change beyond the separately authorized ET-054/ET-055/ET-056/ET-057/ET-058 work already committed. This baseline explicitly does not extend to, and must not be read as authorizing, any `war_pro/` capability (Knowledge Repository, Research, Data acquisition, Presentation, Platform).
- Test identifiers, deployment requirements, and approver identity records are `TBD`.

## Acceptance Criteria

- Every normative statement in DOC-000 through DOC-105 is represented by a unique Requirement ID.
- No identifier is assigned to multiple meanings.

## Traceability

This document is the top-level input to the traceability matrix required by REQ-00009 through REQ-00011.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-18 | Initial Foundation requirement registry. |
| 1.1.0-draft | 2026-07-19 | Added REQ-00033..00039 for A2 and review governance. |
| 1.2.0-draft | 2026-07-19 | Added REQ-00040..00044 for Interface First and DR-001 governance. |
| 1.3.0-draft | 2026-07-19 | Added REQ-00045..00048 for DR-002 and Gate 3 review governance. |
| 1.4.0-draft | 2026-07-19 | Added REQ-00049..00052 for ADR lifecycle, interface versioning, and Gate 3 authorization. |
| 1.5.0 | 2026-07-22 | Registered REQ-11801..11808 under RCR-001. Requirement baseline only; implementation not started. Recorded the open REQ-116xx and REQ-117xx registration gap. |
| 1.6.0 | 2026-07-22 | Registered REQ-11901..11908 under RCR-002. Requirement baseline only; implementation not started. |
| 1.9.0 | 2026-07-24 | Registered REQ-12101..12109 under the approved RCR-004 / IR-040 decision baseline. ADR-0009 remains Proposed; ET-047 and ET-048 remain unauthorized. |
| 1.7.0 | 2026-07-22 | Registered REQ-12001..12008 under approved RCR-003. Requirement baseline only; ET-028 / IR-023 implementation not started. |
| 1.8.0 | 2026-07-24 | Registered the existing REQ-11601..11610 and REQ-11701..11710 blocks after ET-040 evidence reconciliation. No historical requirement wording, closed-task baseline, implementation, schema, test, or review evidence was changed. |
| 1.10.0 | 2026-07-28 | Registered REQ-12201..12222 under approved RCR-007 / Accepted ADR-0012 (GOV-008). Windows Desktop MVP requirement baseline only; implementation not started; explicitly excludes any `war_pro/` capability. |
| 1.11.0 | 2026-07-29 | GOV-009 traceability reconciliation of REQ-12201..12222 against committed state (ET-054 `d6035e1`, ET-055 `936a61d`, ET-056 `e524ece`), raised by IR-051 Condition C1. Records that the Desktop Resource Locator component is implemented and its component verification complete, while production consumer integration and frozen runtime end-to-end behaviour are not completed. No requirement is added, withdrawn, renumbered, re-scoped, or reworded; no implementation, GUI, packaging, or release authorization is granted. |
| 1.12.0 | 2026-07-29 | GOV-010 post-ET-057 reconciliation of REQ-12201..12222 against committed state (ET-057 `eece362`, reviewed by IR-055 session-level and IR-056 organization-independent `738cf76`), raised by IR-056 Observation O-9. Records that the AnalysisService production consumer integration is implemented and its integration tests verified, discharging the previously pending consumer-integration condition, while frozen binary end-to-end validation remains **pending** and is now the only outstanding core condition for REQ-12213. REQ-12213 remains **partially implemented**. REQ-12214..12217 remain not implemented and v0.3.0 remains not release-ready. No requirement is added, withdrawn, renumbered, re-scoped, or reworded; no implementation, GUI, packaging, or release authorization is granted. |
| 1.13.0 | 2026-07-30 | GOV-011 post-ET-058 reconciliation of REQ-12201..12222 against committed state (ET-058 `fd03b4e8`, reviewed by IR-059 session-level and IR-060 organization-independent `c051d9cf`), raised by IR-060 Observation O-11. Registers the Desktop Shell skeleton, the application entry point, and the dependency composition root as **implemented at source level**, the Tkinter framework boundary as source-level verified with the eight-package dependency closure unchanged, and the ET-058 test evidence (102 + 14 = 116 focused cases; full regression 451 passed, 1 skipped, 2 pre-existing warnings). Records IR-059 as a session-level supporting review, IR-060 as the organization-independent approval, and ET-058 as **Closed at source level**. Corrects REQ-12201, which HEAD had falsified as "not implemented". REQ-12213 remains **partially implemented** with frozen binary end-to-end **pending**; REQ-12214..12217 remain not implemented; the release boundary is unchanged and v0.3.0 remains not release-ready. No requirement is added, withdrawn, renumbered, re-scoped, or reworded; no implementation, GUI, packaging, or release authorization is granted. |




