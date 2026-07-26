# GOV-003 - Requirements Catalog / Traceability Baseline Update

| Field | Value |
|---|---|
| Status | Complete — pending IR-041 Catalog / Traceability Review |
| Date | 2026-07-24 |
| Governing process | GOV-003 `spec/governance/requirement-change-process.md` |
| Approval basis | IR-040 approved RCR-004 / ADR-0009 Decision Package |
| Related decision records | RCR-004; KREP-V02-DECISION-001; ADR-0009 (Proposed) |
| Requirements registered | REQ-12101..12109 |
| Scope | Requirements Catalog and GOV-001 traceability baseline only |

## Purpose

Record the authorized v0.2 Knowledge Repository requirement baseline in the authoritative catalog and traceability matrix after IR-040. This is a governance update only; it does not implement a product capability.

## Requirement registration

`DOC-004` v1.9.0 registers `REQ-12101..12109` as the bounded file-backed Knowledge Repository baseline. Detailed requirement wording and the binding selector and receipt decisions remain in RCR-004:

| Requirement | Registered scope |
|---|---|
| REQ-12101 | Versioned, read-only repository contract. |
| REQ-12102 | Fixed-manifest admission of declared immutable Knowledge/Source pairs. |
| REQ-12103 | Exact selector, strict inclusive effective-period filter, eligible lifecycle and exactly-one fail-closed resolution. |
| REQ-12104 | Reuse existing validation before return. |
| REQ-12105 | Versioned hybrid receipt with bounded repository snapshots and immutable upstream references. |
| REQ-12106 | Closed-path, no-network operation. |
| REQ-12107 | Deterministic, non-sensitive fail-closed findings. |
| REQ-12108 | Preservation of v1.0 and existing-contract boundaries. |
| REQ-12109 | Release-safe compatibility evidence. |

## Traceability update

`GOV-001` now contains one grouped `REQ-12101..12109` row. It links the baseline to RCR-004, the decision package, ADR-0009 and DOC-004, while recording that neither implementation nor tests have started. The row makes the gate explicit: IR-041 must review this update before a separate ET-047 Work Order may be considered; ET-048 remains blocked.

## Impact analysis

| Area | Result |
|---|---|
| ADR lifecycle | ADR-0009 remains **Proposed**. This work neither accepts nor changes it. |
| Product / Contract / Schema / Runtime / API / code | No change. |
| ET authorization | ET-047 remains unauthorized pending IR-041 and a separate Work Order; ET-048 remains unauthorized. |
| Existing requirements | REQ-116xx through REQ-120xx are unchanged. The DOC-004 / GOV-001 lifecycle-status maintenance issue remains exclusively in ET-053 scope. |
| Dependencies, tests and release | No change; no regression rerun is required for this Markdown-only governance update. |

## Verification record

| Check | Result |
|---|---|
| `git diff --check` | Pass. |
| Markdown trailing whitespace | Pass for all GOV-003 changed Markdown. |
| Cross-references | Pass for in-repository RCR-004, decision-package, ADR-0009, DOC-004 and GOV-001 references. |
| Requirement uniqueness | Pass: one `REQ-12101..12109` range row exists in DOC-004 and one in GOV-001. |
| Traceability consistency | Pass with an evidence boundary: the supplied IR-040 approval is recorded by identifier, but no standalone IR-040 review file was present in the inspected repository. IR-041 must retain or resolve this evidence boundary without inventing historical evidence. |
| Regression | Not run: this work changes only governance Markdown and no executable artifact. |

## Non-goals

- No ET-053 maintenance reconciliation.
- No ADR-0009 status change.
- No ET-047 or ET-048 authorization or implementation.
- No Contract, Schema, Runtime, API, code, dependency, test, tag, push, release, or `wheelhouse/` operation.

## Recommended next step

Submit **IR-041 - Catalog / Traceability Review**. The review must verify registration wording, uniqueness, decision references, the explicit ET-047/ET-048 gate, ADR-0009's Proposed status, and the absence of ET-053 changes.

## Traceability

GOV-003; GOV-001; DOC-004; RCR-004; KREP-V02-DECISION-001; ADR-0009; IR-040; ET-046 / IR-039.
