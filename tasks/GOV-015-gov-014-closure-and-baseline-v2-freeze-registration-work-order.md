# GOV-015 - GOV-014 Closure and Desktop Packaging Governance Baseline v2 Freeze Registration (Work Order)

## 1. Identifier and status

| Field | Value |
|---|---|
| Status | **Proposed — not authorized for execution**, until the separate execution instruction issued in this session |
| Date | 2026-08-01 |
| Identifier | **GOV-015** — `git ls-files "tasks/GOV-015*"` returned no hit before this file was created; unclaimed. Highest prior GOV is GOV-014; highest prior IR is IR-076. |
| Governing process | `spec/governance/requirement-change-process.md` (GOV-003) |
| Trigger | IR-076 §"ET-062 / GOV-014 Closure Determination": "Is GOV-014 itself formally Closed? Yes, by this review... GOV-014 should be recorded Closed in the Catalog/Matrix by a future governance-registration act citing this review." IR-076 §"...Baseline... ready to Freeze? Yes, with the same distinction IR-073 drew for v1." |
| Precedent | GOV-010 closed GOV-009... through GOV-014 closed GOV-013; **this is the seventh repetition of the same one-cycle-behind governance-closure pattern**, and the first cycle to additionally perform a named Baseline Freeze registration (no prior GOV cycle performed a Baseline Freeze act under a versioned name) |
| Baseline at authoring | Root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `cd566fd4e8e4dde76fcd2a6d5d8414f9097c8bd6`; subject `docs(ir-076): independently review GOV-014 reconciliation`; parent `a516372afe133c88416b0fa3e2e8aeaf046610ad`; ahead 28 / behind 0 vs `origin/main`; untracked: `wheelhouse/` only |
| Type | **Governance Reconciliation, not Runtime Development.** No new capability, no ET-063, no product-code or test change, no Windows 11 Smoke Test |

## 2. Objective

1. Register **GOV-014 as Closed**, citing **IR-076** (organization-independent, Approved with Observation, no Defect and no blocking Condition) as the closure authority.
2. Register **Desktop Packaging Governance Baseline v2** (ADR-0012 + RCR-007 + the REQ-12201..12222 Catalog baseline + the Traceability Matrix GOV-008 section, each as reconciled through GOV-014) as **Frozen**.
3. Bind the Baseline Freeze to an explicit, three-way commit distinction: content/reviewed commit (GOV-014, `a516372a`), independent-certification commit (IR-076, `cd566fd4`), and this cycle's own registration commit (not yet created).
4. Correct the Catalog/Matrix text that currently reads "GOV-014 Complete — independent review pending," which is now superseded by IR-076.
5. Produce a Baseline Freeze Registration Evidence record, citation-only, no new independent finding.

**Nothing else.** No requirement is added, promoted beyond what GOV-014's own already-independently-reviewed evidence supports, or demoted. No release-readiness claim is made.

## 3. Authorization boundary

Confined to exactly: `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md` (GOV-008 section only), this Work Order, its Execution Record, a Baseline Freeze Registration Evidence record.

**Forbidden**: `desktop_app/**`, `tests/**`, `desktop_app.spec`, `evidence/**`, `decision/**`, `committee/**`, `reports/**`, `war_pro/**`, `adr/**`, `tasks/RCR-*`, `pyproject.toml`, `wheelhouse/**`, any `ET-063` artifact, any Windows 11 Smoke Test / Security / SBOM / Release artifact / checksum publication / Release Notes / tag / push / GitHub Release, and every pre-existing committed ET/IR/GOV document (ET-062 Work Order/Execution Record, IR-074, IR-075, GOV-014 Work Order/Execution Record/Closure Evidence, IR-076 — all sealed, must not be edited).

## 4. Requirement-state constraints

| # | Constraint |
|---|---|
| R-1 | **GOV-014 SHALL be recorded Closed**, citing IR-076 (organization-independent, Approved with Observation, no Defect and no blocking Condition), discharging its prior "Complete — independent review pending" status. |
| R-2 | **Desktop Packaging Governance Baseline v2 SHALL be registered Frozen**, with content commit `a516372afe133c88416b0fa3e2e8aeaf046610ad`, certified by IR-076 at commit `cd566fd4e8e4dde76fcd2a6d5d8414f9097c8bd6`, and this cycle's own registration commit recorded as the new starting baseline for future Work Orders. |
| R-3 | REQ-12212 and REQ-12213 SHALL remain **exactly** as GOV-014 registered them ("implemented at source level (engineering-complete), release-unverified" and "partially implemented" respectively). No further advancement. |
| R-4 | REQ-12214, REQ-12215, REQ-12216, REQ-12217 SHALL remain exactly as previously recorded ("not implemented"). No checksum/smoke-test/security-review/signing evidence exists to justify any change. |
| R-5 | No Requirement ID is added, withdrawn, renumbered, or reworded. RCR-007's and the Catalog's Normative Requirements table are read-only. |
| R-6 | No large-scale rewriting or reordering of historical content. Edits are confined to: the GOV-014-pending phrase and its immediate replacement, one appended Catalog Constraints sentence, one appended Matrix GOV-008 prose sentence, one appended Catalog Revision History row, and the Specification-authority/Status cells of the single REQ-12201..12222 Matrix row. |
| R-7 | No release-readiness claim is made. RB-1..RB-11 (and RB-12) remain explicitly standing. v0.3.0 remains explicitly not release-ready. |
| R-8 | ET-063, a Windows 11 Smoke Test, or any Security/SBOM/Release artifact is not started, not scoped, not derived, and not prepared by this Work Order. |

## 5. IR-076 Authority Verification (performed independently before drafting §4)

IR-076 is **not** accepted at face value. This Work Order's authoring session independently re-read IR-076 in full alongside ADR-0012, RCR-007, ET-062 Work Order/Execution Record, IR-074, IR-075, GOV-014 Work Order/Execution Record/Closure Evidence, the Requirements Catalog, and the Traceability Matrix, and confirms:

1. IR-076 is organization-independent by its own Phase 0 declaration (fresh session, no transcript continuity, no participation in GOV-014's authoring/execution), matching the same test IR-070/IR-072/IR-073/IR-075 satisfied.
2. IR-076's Final Review Decision is `Approved with Observation`; its one finding (H-1, test-suite hygiene, carried forward from IR-073's G-2) is explicitly Informational and non-blocking.
3. IR-076 explicitly answers "Is GOV-014 itself formally Closed?" **Yes**, and explicitly answers the Baseline readiness question **Yes**, both with reasoning re-derived from primary sources (git objects, RCR-007/ADR-0012 verbatim text, re-executed regression) rather than accepted from GOV-014's own prose.
4. **Disclosed limitation, not a defect**: the term "Desktop Packaging Governance Baseline v2" is introduced by IR-076 itself; no prior Repository document registers a "v1" under that name. IR-076's own phrase "the same distinction IR-073 drew for v1" is IR-076's retrospective analogy to IR-073's "Ready for Freeze" finding for the GOV-013 cycle — `git grep` independently confirms IR-073 never used the term "Baseline v1." This is recorded as a non-blocking naming-precedent finding in the Execution Record, not a Stop Condition, because IR-076's substantive readiness determination is independent of the label.
5. The Catalog (v1.16.0) and Matrix (GOV-008 section), independently re-read at this Work Order's own baseline HEAD, both still read "GOV-014 Complete — independent review pending" — confirming the registration gap IR-076 identified is real and unaddressed as of this Work Order's authoring.
6. No other committed document performs the GOV-014-Closed or Baseline-Frozen registration ahead of this Work Order — independently confirmed by `git grep` across `spec/` and `tasks/`.
7. No Document ID, Baseline name, or commit-binding conflict exists: `GOV-015` is unclaimed; the three commits bound by this registration (`a516372a`, `cd566fd4`, and this cycle's own future commit) are distinct, resolvable git objects with no ambiguity.

**Verdict: IR-076's evidence is sufficient to support both the GOV-014 Closed registration and the Baseline Freeze registration. Proceeding to execution per §4.**

## 6. Validation commands

```
git status --short
git diff --check
git diff --name-only
git diff --name-only -- desktop_app tests desktop_app.spec adr pyproject.toml
.venv\Scripts\python.exe -m pip check
```

## 7. Definition of Done

1. Catalog and Matrix corrected exactly per §4, within §3's file boundary.
2. `desktop_app/`, `tests/`, `adr/`, `pyproject.toml`, `desktop_app.spec`, `evidence/`, `decision/`, `committee/`, `reports/`, `war_pro/` all blob-identical to HEAD after this work.
3. Execution Record discloses its authorization source and does not claim this Work Order self-authorized.
4. A Baseline Freeze Registration Evidence record cites IR-076, GOV-014's Work Order/Execution Record/Closure Evidence, and ET-062/IR-074/IR-075 only by reference — no new independent finding is derived there.
5. One local commit containing only Governance Documents, subject `docs(gov-015): register GOV-014 closure and packaging baseline freeze`. No push, no tag, no Release, no ET-063.
6. GOV-015's own Final Status is `Complete — organization-independent review pending`. This Work Order does not self-close.

## Traceability

GOV-015 (this Work Order); trigger: IR-076 (organization-independent, `cd566fd4e8e4dde76fcd2a6d5d8414f9097c8bd6`); GOV-014 (**Closed** by this reconciliation, commit `a516372afe133c88416b0fa3e2e8aeaf046610ad`); ET-062 (Closed, `fc8c47a4`, unmodified); IR-074, IR-075 (unmodified, sealed); GOV-013 (Closed, unmodified); IR-073 (organization-independent, unmodified); DOC-004 **v1.16.0 → v1.17.0**; `spec/governance/traceability-matrix.md` (GOV-008); ET-063 (**not authorized, not scoped, not derived, not prepared, not started**); Windows 11 Smoke Test, Security/SBOM record (**not started, not authorized, out of scope**).
