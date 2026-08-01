# GOV-013 - ET-061 Governance Reconciliation and Closure Registration (Work Order)

## 1. Identifier and status

| Field | Value |
|---|---|
| Status | **Proposed — not authorized for execution**, until the separate execution instruction issued in this session |
| Date | 2026-08-01 |
| Identifier | **GOV-013** — `git ls-files "tasks/GOV-013*"` returned no hit before this file was created; unclaimed |
| Governing process | `spec/governance/requirement-change-process.md` (GOV-003) |
| Trigger | IR-072's organization-independent confirmation that IR-070's Conditions C-1 and C-2 are discharged, and IR-072 §12's own "Recommended Next Governance Step" |
| Precedent | ET-057 → GOV-010; ET-058 → GOV-011; ET-059 → GOV-012; **this is the fifth repetition of the same structural pattern, extended to also register two ET closures rather than one** |
| Baseline at authoring | Root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `acd57e69734a73e1a205b2e747cf0ed2cb3e2a6a`; Parent `5f2c4c43eec99f18f4c0fda40515f2146909d17d`; ahead 22 / behind 0; untracked: ET-060 WO/ER, IR-067, IR-069, IR-070, `wheelhouse/` |
| Type | **Governance Reconciliation, not Runtime Development.** No new capability, no ET-062, no product-code or test change |

## 2. Objective

Bring the Requirements Catalog (DOC-004) and the Traceability Matrix (GOV-001) into agreement with HEAD after ET-061 and ET-061-R1; formally register **ET-061 Closed** and **ET-061-R1 Closed**, citing IR-070/IR-072 and IR-071/IR-072 respectively; produce a Closure Evidence record; resolve the disposition of the untracked ET-060/IR-067/IR-069/IR-070 governance chain. **Nothing else.** No requirement is added, promoted beyond what ET-061/ET-061-R1's own independently-reviewed evidence supports, or demoted.

## 3. Authorization boundary

Confined to exactly: `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md` (GOV-008 section only), this Work Order, its Execution Record, a Closure Evidence record, and — pending the untracked-chain decision in the Execution Record — `git add` of previously-untracked, unmodified `tasks/ET-060-*`, `tasks/IR-067-*`, `tasks/IR-069-*`, `tasks/IR-070-*`. **Forbidden**: `desktop_app/**`, `tests/**`, `adr/**`, `tasks/RCR-*`, `pyproject.toml`, `wheelhouse/**`, any `ET-062` artifact, and every pre-existing committed ET/IR/GOV document (ET-061's and ET-061-R1's Work Orders/Execution Records, IR-068, IR-070, IR-071, IR-072 are sealed and must not be edited).

## 4. Requirement-state constraints

| # | Constraint |
|---|---|
| R-1 | REQ-12209, REQ-12210, REQ-12211 SHALL be reconfirmed against HEAD and recorded as **implemented at source level**, matching exactly what ET-061's Execution Record §3 and ET-061-R1's remediation already evidence — no higher, no lower |
| R-2 | REQ-12212 SHALL remain **not implemented**; the mapping correction from REQ-12212 to REQ-12222/D11 (already made by the ET-061 Correction Addendum) SHALL be reflected in the Catalog and Matrix, not re-litigated |
| R-3 | REQ-12213, REQ-12214..12217 SHALL remain exactly as previously recorded; no packaging/binary evidence exists to justify any change |
| R-4 | ET-061 SHALL be recorded as **Closed**, citing IR-068 (session-level) and IR-070 (organization-independent, Conditionally Approved) with C-1/C-2 discharged per IR-072 |
| R-5 | ET-061-R1 SHALL be recorded as **Closed**, citing IR-071 (session-level) and IR-072 (organization-independent, Approved with Observation) |
| R-6 | No Requirement ID is added, withdrawn, renumbered, or reworded. RCR-007's and the Catalog's Normative Requirements table are read-only |

## 5. Validation commands

`git diff --name-status` (exactly the authorized paths); `git diff -- spec/04-requirements-catalog.md spec/governance/traceability-matrix.md` (no Normative Requirements table line touched); `git diff --name-only -- desktop_app tests adr pyproject.toml` (empty); full regression re-executed and confirmed unchanged from ET-061-R1's own count (552 passed, 1 skipped, 2 warnings) as a **sanity check that Runtime was not touched**, not as GOV-013's own test evidence; `git diff --check`.

## 6. Definition of Done

1. Catalog and Matrix corrected exactly per §4, within §3's file boundary.
2. `desktop_app/`, `tests/`, `adr/`, `pyproject.toml` all blob-identical to HEAD after this work.
3. Execution Record discloses its authorization source and does not claim this Work Order self-authorized.
4. A Closure Evidence record cites IR-072, the ET-061-R1 Execution Record, and the ET-061 Execution Record's Correction Addendum.
5. The untracked-chain question (ET-060, IR-067, IR-069, IR-070) is answered with a stated governance rationale, not assumed.
6. One commit containing only Governance Documents. No push, no tag, no Release, no ET-062.

## Traceability

GOV-013 (this Work Order); trigger: IR-072 §12; ET-061 (**Closed** by this reconciliation, commit `61c7c469`, remediated by `5f2c4c43`); ET-061-R1 (**Closed** by this reconciliation, commit `5f2c4c43`); IR-068, IR-070, IR-071, IR-072 (supporting/authorizing reviews); GOV-012 (Closed, IR-066) — the precedent this repeats; DOC-004 **v1.14.0 → v1.15.0**; `spec/governance/traceability-matrix.md` (GOV-008); ET-062 (**not authorized, not scoped, not derived, not prepared, not started**).
