# ET-028 Architecture Impact Assessment

| Field | Value |
|---|---|
| Document ID | ET-028-AIA |
| Status | **Closed - IR-023 approved** |
| Governing decision | RCR-003 approved 2026-07-22 |
| Related review | IR-023 Approved - closed by Architecture / Implementation Review |

## Purpose

Assess the anticipated architecture impact of implementing the approved D5 provenance transfer baseline.

## Assessment

**Low and contained; not None.** ET-028 would touch the closed Research Record output boundary, so it requires an explicit requirement-change implementation task and review. It introduces no new dependency or capability class.

| Boundary | Assessment |
|---|---|
| Research contract | Changed only within REQ-12001..12008; existing REQ-11701..11710 and REQ-11801..11808 meanings preserved. |
| Aggregation contract | Read-only input; ET-024/IR-019 and ET-027/IR-022 remain closed and unchanged. |
| Schema/Python boundary | Must be updated together with explicit equivalence evidence. |
| Hash/determinism | Must be proven preserved or intentionally revised under the approved requirement baseline. |
| Dependencies | Existing closure reused; no package, pin, install, or wheelhouse change. |
| Runtime/capability boundary | No analysis, inference, ranking, recommendation, scoring, conflict resolution, trust decision, storage, network, or AI capability. |
| v1.0 frozen path | Untouched. |

## Risks and controls

| Risk | Control |
|---|---|
| Similar field names conceal different meanings | S1 field-level transfer matrix and reviewer sign-off |
| Invalid flags silently become False | Fail-closed implementation and negative tests |
| Closed ET-025 behavior regresses | Full regression and IR-023 check |
| Provenance is confused with action | Normative reference-only prohibition |

## Rollback

A future implementation is revertible as one commit series; no data migration is anticipated. Exact rollback must be recorded in ET-028 before implementation.

## Acceptance criteria

- S1 transfer matrix is complete before code changes.
- No scope outside REQ-12001..12008 is implemented.
- Architecture impact is confirmed against delivered code before IR-023.
- ET-025/IR-020 remains Closed/Approved.

## Traceability

RCR-003; REQ-12001..12008; ET-025/IR-020; ADR-0008; EDS-001; EDS-VAL-001; EDS-RUNTIME-001; GOV-005.

## Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-07-22 | Planned ET-028 architecture impact assessment. No implementation started. |
| 1.0.0 | 2026-07-22 | Confirmed Low and contained impact against the delivered implementation; IR-023 decision remains pending. |
| 1.1.0 | 2026-07-22 | IR-023 approved the Low and contained impact; ET-028 closed at commit 0abc46f. |


## Confirmation against delivered implementation

The delivered implementation remains Low and contained as assessed. It changes only the Research Record schema, ResearchBuilder transfer boundary, ResearchValidator evidence path, focused tests, and governance evidence. It introduces no dependency, capability, Aggregation, v1.0, CI, lockfile, wheelhouse, storage, network, or AI change. Final architecture acceptance was recorded through IR-023 approval at commit 0abc46f.
