# GOV-012 - Post-ET-059 Requirements and Traceability Reconciliation (Work Order)

## 1. Identifier and status

| Field | Value |
|---|---|
| Status | **Proposed — not authorized for execution**, until the separate execution instruction issued in this session |
| Date | 2026-07-30 |
| Identifier | **GOV-012** — `git grep`/`git ls-files "tasks/GOV-012*"` returned no hit before this file was created; unclaimed |
| Governing process | `spec/governance/requirement-change-process.md` (GOV-003) |
| Trigger | IR-064's own independent finding (§9 of `tasks/IR-064-...md`) that the Requirements Catalog and Traceability Matrix had fallen stale — an **underclaim**, not an overclaim — with respect to ET-059's committed state |
| Precedent | ET-057 → GOV-010; ET-058 → GOV-011; **this is the fourth repetition of the same structural pattern** |
| Baseline at authoring | Root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `722af0bcf2a3dda704562d83adc4ae21ab1cacdc`; Parent `64e95472c0172998fed1664b5fea4883cf238d76`; `git status --short` = `?? wheelhouse/`; ahead 17 / behind 0; no tag at HEAD |
| Type | **Governance Reconciliation, not Runtime Development.** No new capability, no ET-060, no product-code or test change |

## 2. Objective

Bring the Requirements Catalog (DOC-004) and the Traceability Matrix (GOV-001) into agreement with HEAD after ET-059, closing the underclaim IR-064 identified, and record ET-059's disposition from `Complete — independent review pending` to `Closed`. **Nothing else.** No requirement is added, promoted beyond what ET-059's own evidence supports, or demoted.

## 3. Authorization boundary

Confined to exactly: `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md` (GOV-008 section only), this Work Order, its Execution Record, and a review. **Forbidden**: `desktop_app/**`, `tests/**`, `adr/**`, `tasks/RCR-*`, `pyproject.toml`, `wheelhouse/**`, any `ET-060` artifact, and every pre-existing committed ET/IR/GOV document (ET-059's Work Order/Execution Record, IR-063, IR-064 are sealed).

## 4. Requirement-state constraints

| # | Constraint |
|---|---|
| R-1 | REQ-12205, REQ-12206, REQ-12207, REQ-12208, REQ-12221 SHALL be recorded as **partially advanced**, matching exactly what ET-059's Execution Record §24 and IR-064 §8 already evaluated — no higher, no lower |
| R-2 | REQ-12221 SHALL explicitly retain the "no window-close cancellation" qualifier; it SHALL NOT be recorded as fully advanced or implemented |
| R-3 | REQ-12213 SHALL remain exactly `Partially implemented`; no `.spec`/build/binary evidence exists to justify any change |
| R-4 | REQ-12212, REQ-12214..12217, and REQ-12210's user-confirmation surface SHALL remain **not implemented** |
| R-5 | RB-12 SHALL be recorded as **advanced, not fully discharged** — matching IR-064 §7/§9 exactly |
| R-6 | ET-059 SHALL be recorded as **Closed**, citing IR-063 (session-level) and IR-064 (organization-independent, commit `722af0b`) |
| R-7 | No Requirement ID is added, withdrawn, renumbered, or reworded. RCR-007's and the Catalog's Normative Requirements table are read-only |

## 5. Validation commands

`git diff --name-status` (exactly the authorized paths); `git diff -- spec/04-requirements-catalog.md spec/governance/traceability-matrix.md` (no Normative Requirements table line touched; exactly one appended Catalog revision row; Matrix confined to the GOV-008 section); `git diff --name-only -- desktop_app tests adr pyproject.toml` (empty); full regression re-executed and confirmed unchanged from ET-059's own count (498 passed, 1 skipped, 2 warnings) as a **sanity check that Runtime was not touched**, not as GOV-012's own test evidence.

## 6. Definition of Done

1. Catalog and Matrix corrected exactly per §4, within §3's file boundary.
2. `desktop_app/`, `tests/`, `adr/`, `pyproject.toml` all blob-identical to HEAD after this work.
3. Execution Record discloses its authorization source and does not claim this Work Order self-authorized.
4. A review is produced stating its independence status truthfully.
5. One commit for the Catalog/Matrix pair (plus this Work Order, the Execution Record, and the review, following the GOV-011 five-path precedent). No push, no tag, no Release.

## Traceability

GOV-012 (this Work Order); trigger: IR-064 §9 (Catalog/Matrix staleness finding); ET-059 (**Closed** by this reconciliation, commit `64e95472`); IR-063 (session-level supporting review); IR-064 (organization-independent approval, commit `722af0b`); GOV-011 (Closed, IR-061, IR-062) — the precedent this repeats; DOC-004 **v1.13.0 → v1.14.0**; `spec/governance/traceability-matrix.md` (GOV-001); ET-060 (**not authorized, not scoped, not derived, not prepared, not started**).
