# GOV-014 - ET-062 Governance Reconciliation and Closure Registration (Work Order)

## 1. Identifier and status

| Field | Value |
|---|---|
| Status | **Proposed — not authorized for execution**, until the separate execution instruction issued in this session |
| Date | 2026-08-01 |
| Identifier | **GOV-014** — `git ls-files "tasks/GOV-014*"` returned no hit before this file was created; unclaimed |
| Governing process | `spec/governance/requirement-change-process.md` (GOV-003) |
| Trigger | IR-075 §10's own "ET-062 Closure Eligibility" findings (REQ-12212 eligible, REQ-12213 eligible narrowly, ET-062 eligible for closure) and IR-073's Finding G-1 (Catalog self-attribution phrase left unbumped at GOV-013, recommended "as a trivial housekeeping fix ... alongside the next governance cycle") |
| Precedent | ET-057 → GOV-010; ET-058 → GOV-011; ET-059 → GOV-012; ET-061/ET-061-R1 → GOV-013; **this is the sixth repetition of the same structural pattern** |
| Baseline at authoring | Root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `8231ee79b4ce838728bfc71e8e318de35f616fa0`; Parent `fc8c47a4cb35ee8a7d388916bb9321b215f421c9`; ahead 26 / behind 0; untracked: `wheelhouse/` only |
| Type | **Governance Reconciliation, not Runtime Development.** No new capability, no ET-063, no product-code or test change |

## 2. Objective

Bring the Requirements Catalog (DOC-004) and the Traceability Matrix (GOV-001) into agreement with HEAD after ET-062; formally register **ET-062 Closed**, citing IR-074 (session-level) and IR-075 (organization-independent, Approved with Observation); advance REQ-12212 and REQ-12213 exactly as far as IR-075 §10 supports and no further; register **GOV-013 itself as Closed**, citing IR-073 (organization-independent, Approved with Observation) — the same one-cycle-behind closure discipline this Repository already uses (GOV-012 was recorded Closed by GOV-013; GOV-013 is recorded Closed by this cycle); correct the Catalog's Finding-G-1 self-attribution phrase; reconcile Build Tool Provenance (PyInstaller `6.21.0`, PyPI source, SHA-256) by citation to already-independently-verified evidence, not re-derived here; produce a Closure Evidence record. **Nothing else.** No requirement is added, promoted beyond what ET-062's own independently-reviewed evidence supports, or demoted.

## 3. Authorization boundary

Confined to exactly: `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md` (GOV-008 section only), this Work Order, its Execution Record, a Closure Evidence record. **Forbidden**: `desktop_app/**`, `tests/**`, `desktop_app.spec`, `adr/**`, `tasks/RCR-*`, `pyproject.toml`, `wheelhouse/**`, any `ET-063` artifact, Windows 11 Smoke Test, Security/SBOM record, and every pre-existing committed ET/IR/GOV document (ET-062 Work Order/Execution Record, IR-074, IR-075, GOV-013 Work Order/Execution Record/Closure Evidence, IR-073 are sealed and must not be edited).

## 4. Requirement-state constraints

| # | Constraint |
|---|---|
| R-1 | REQ-12212 SHALL be advanced from "not implemented" to an **"implemented at source level (engineering-complete), release-unverified"** framing — matching exactly what IR-075 §10 supports: a real onedir build succeeds, guarded by static tests, independently re-verified by IR-075 §3/§7. No SHA-256 publication, Windows 11 Smoke Test, or Release Gate satisfaction may be claimed. |
| R-2 | REQ-12213 SHALL remain **"partially implemented,"** additionally citing ET-062's real-bundle frozen config-resource-resolution verification (IR-075 §4) as newly-discharged evidence, while explicitly preserving "binary end-to-end / Windows 11 Smoke Test pending" (IR-075 Finding F-2) as the still-open residual. No broader advancement. |
| R-3 | REQ-12214..12217 SHALL remain exactly as previously recorded; no checksum/smoke-test/security-review/signing evidence exists to justify any change. |
| R-4 | ET-062 SHALL be recorded as **Closed**, citing IR-074 (session-level) and IR-075 (organization-independent, Approved with Observation — no Defect, no blocking Condition per IR-075's own Final Review Decision). |
| R-5 | GOV-013 SHALL be recorded as **Closed**, citing IR-073 (organization-independent, Approved with Observation) — its prior "Complete — independent review pending" status is now discharged. |
| R-6 | No Requirement ID is added, withdrawn, renumbered, or reworded. RCR-007's and the Catalog's Normative Requirements table are read-only. |
| R-7 | Build Tool Provenance (PyInstaller `6.21.0`; source `https://pypi.org/simple`; SHA-256 `7fae06c494ce0ebfe6bd3055c0e409def884f63af2e3705d06bd431ad9237fc7`) is reconciled **by citation** to ET-062 Execution Record §2 and IR-075 §2 (an independent external re-check against PyPI's own JSON API) — **not re-fetched or re-derived by this Work Order.** Build-time only; the ADR-0008 / RCR-001 eight-package runtime dependency closure is unchanged (`pyproject.toml` untouched). |

## 5. Validation commands

```
git diff --name-status
git diff -- spec/04-requirements-catalog.md spec/governance/traceability-matrix.md
git diff --name-only -- desktop_app tests adr pyproject.toml desktop_app.spec
git diff --check
git status --porcelain
.venv\Scripts\python.exe -m pip check
```

## 6. Definition of Done

1. Catalog and Matrix corrected exactly per §4, within §3's file boundary.
2. `desktop_app/`, `tests/`, `adr/`, `pyproject.toml`, `desktop_app.spec` all blob-identical to HEAD after this work.
3. Execution Record discloses its authorization source and does not claim this Work Order self-authorized.
4. A Closure Evidence record cites IR-075, the ET-062 Execution Record, and IR-074.
5. One commit containing only Governance Documents. No push, no tag, no Release, no ET-063.

## Traceability

GOV-014 (this Work Order); trigger: IR-075 §10, IR-073 Finding G-1; ET-062 (**Closed** by this reconciliation, commit `fc8c47a4cb35ee8a7d388916bb9321b215f421c9`); IR-074, IR-075 (supporting/authorizing reviews); GOV-013 (**Closed** by this reconciliation, commit `6121f96bfd04f40a757cebc4769ffb5e6c5bbeed`, confirmed by IR-073); DOC-004 **v1.15.0 → v1.16.0**; `spec/governance/traceability-matrix.md` (GOV-008); ET-063 (**not authorized, not scoped, not derived, not prepared, not started**).
