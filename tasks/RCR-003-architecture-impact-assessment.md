# RCR-003 Architecture Impact Assessment

| Field | Value |
|---|---|
| Document ID | RCR-003-AIA |
| Status | **Approved** |
| Date | 2026-07-22 |
| Approved by | Product Owner and Architecture Review |
| Governing process | GOV-003 `requirement-change-process.md` step 2 |
| Related request | RCR-003 |
| Related closed item | ET-025 / IR-020 |

## Purpose

Assess the impact of the proposed D5 requirement baseline itself and identify the bounded impact a future, separately authorized ET-028 could have.

## Impact of RCR-003 itself

Document-only. RCR-003 changes the requirement and specification baseline only; it changes no code, schema, test, manifest, dependency, or runtime behavior. Its direct impact is contained documentation governance. The anticipated ET-028 implementation impact remains **Low and contained**, subject to separate review.

## Anticipated impact of a future ET-028

**Low and contained, subject to review.** The likely impact is not `None` because the proposed change would transfer upstream provenance facts into an already-closed Research Record contract and would alter the Research Builder/Validator responsibility boundary. It would not introduce a new dependency or capability class.

| Boundary | Assessment |
|---|---|
| Research contract | Potentially affected; ET-028 must provide a field-level transfer matrix and preserve existing REQ-11701..11710 and REQ-11801..11808 meanings. |
| Aggregation contract | Read-only input only. ET-024 / IR-019 and ET-027 / IR-022 remain closed and must not be rewritten. |
| Schema responsibility | Requires a separate equivalence review because transferred fields may be structural while their provenance meaning is semantic. |
| Hash and determinism | Potentially affected; ET-028 must prove canonical material and hash behavior remain deterministic and intentional. |
| Runtime dependency closure | Unchanged. No new package, pin, install, or wheelhouse is anticipated. |
| v1.0 frozen path | Untouched: data, evidence, and presentation layers remain outside scope. |
| Capability boundary | No analysis, inference, recommendation, scoring, ranking, trust decision, conflict resolution, storage, network, or AI capability is permitted. |

## Risks

| ID | Risk | Mitigation |
|---|---|---|
| R1 | Similar flag names hide different meanings. | Mandatory source-to-target field matrix and semantic review before implementation. |
| R2 | Missing or malformed upstream flags silently become false. | Fail-closed requirements and explicit absence policy. |
| R3 | Provenance transfer is mistaken for performing the represented action. | Normative prohibition on analysis, inference, ranking, conflict resolution, and trust decisions. |
| R4 | Changing the closed Research Record breaks historical assumptions. | Requirement-change authorization, focused compatibility tests, full regression, and IR-023. |
| R5 | Structural rules become duplicated between schema and Python. | Update responsibility boundary and require equivalence evidence before removal. |

## Rollback

RCR-003 draft rollback is deletion of the unapproved draft documents. A future ET-028 rollback would be a single revert of its implementation and documentation commits, with no data migration expected; the exact rollback plan must be approved in ET-028.

## Acceptance criteria for this draft

- Product Owner and Architecture Review explicitly decide whether REQ-12001..12008 should become an authorized baseline.
- The decision records that acceptance does not authorize ET-028 or IR-023.
- The Architecture impact is recorded as contained for the anticipated implementation, not silently copied as `None`.
- ET-025 / IR-020 remains Closed / Approved and historical evidence is preserved.

## Traceability

RCR-003; ET-025 / IR-020; ADR-0008; RCR-001; RCR-002; GOV-003; EDS-001; EDS-VAL-001; EDS-RUNTIME-001.

## Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-07-22 | Drafted architecture impact assessment for D5 requirement change. No approval or implementation authorized. |
| 1.0.0 | 2026-07-22 | Approved by Product Owner and Architecture Review. Requirement baseline approved; ET-028 / IR-023 implementation remains unauthorized. |
