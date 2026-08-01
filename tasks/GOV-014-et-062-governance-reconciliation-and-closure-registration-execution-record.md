# GOV-014 - ET-062 Governance Reconciliation and Closure Registration (Execution Record)

| Field | Value |
|---|---|
| Status | **Complete — independent review pending** |
| Date | 2026-08-01 |
| Type | Governance Reconciliation — no Runtime Development |
| Discharges | IR-075 §10's own "ET-062 Closure Eligibility" findings; IR-073's Finding G-1 |
| Does **not** discharge | Any release blocker; RB-1..RB-11 and RB-12's not-fully-discharged half all stand; REQ-12213/12214..12217 remain not implemented / partially implemented; no checksum, Windows 11 Smoke Test, offline security review, SBOM, or Release Gate is claimed satisfied |

## 1. Baseline (verified before modification)

Root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `8231ee79b4ce838728bfc71e8e318de35f616fa0` ("docs(ir-075): independently review ET-062 packaging"); parent `fc8c47a4cb35ee8a7d388916bb9321b215f421c9` ("feat(desktop): add PyInstaller onedir packaging", ET-062); `git status --porcelain` = exactly one untracked entry, `wheelhouse/`, nothing staged, nothing modified; ahead of `origin/main` by 26, behind 0; no tag at HEAD; no git operation in progress. All re-derived independently from the repository and the git object store this session — no value was assumed from any prior session, transcript, or chat summary, per this session's own reconstruction gate. Re-read in full: ADR-0012, RCR-007, ET-062 Work Order, ET-062 Execution Record, IR-074, IR-075, GOV-013 Work Order, GOV-013 Execution Record, GOV-013 Closure Evidence, IR-073, the Requirements Catalog (v1.15.0 at read time), and the Traceability Matrix (GOV-008 section).

**No divergence found between the expected chain (ET-062 → IR-074 → IR-075) and the observed repository state. Proceeding.**

## 2. Authorization

The Work Order (`tasks/GOV-014-et-062-governance-reconciliation-and-closure-registration-work-order.md`) was authored `Proposed — not authorized for execution`; **this session's GOV-014 execution instruction is the authorization source**, not a Repository-resident artifact — the same structural limitation IR-058/IR-060/IR-062/IR-064/IR-073/GOV-012/GOV-013 all recorded for their own authorizing instructions. The Work Order's Status row was **not** rewritten.

## 3. Files changed

| File | Action |
|---|---|
| `spec/04-requirements-catalog.md` | Modified — `Version` 1.15.0→1.16.0 and `Last updated` (metadata block); the GOV-cycle citation sentence (added GOV-014, recorded GOV-013 Closed); item (d) corrected (frozen runtime end-to-end partially discharged by ET-062); item (f) inserted (PyInstaller packaging, ET-062 Closed); the self-attribution phrase corrected from "GOV-012" to "GOV-014" (IR-073 Finding G-1); the REQ-12212 status sentence advanced to "implemented at source level (engineering-complete), release-unverified"; the "already committed" ET list extended with ET-062; one appended revision row (1.16.0) |
| `spec/governance/traceability-matrix.md` | Modified — GOV-008 section only: prose paragraph (GOV-014/ET-062/GOV-013 closure sentence added); the REQ-12201..12222 row's Specification-authority, Object(s), Implementation, Test, Review, and Status columns |
| `tasks/GOV-014-...-work-order.md` | Created |
| `tasks/GOV-014-...-execution-record.md` | Created (this file) |
| `tasks/GOV-014-et-062-and-gov-013-closure-evidence.md` | Created |

`git diff --name-only -- desktop_app tests adr pyproject.toml desktop_app.spec` → **empty**, independently re-confirmed after every edit in §3. No product code, no test, no ADR, no RCR, no packaging spec, and no `pyproject.toml` was touched.

## 4. Requirement-state reconciliation

| Requirement | Before (v1.15.0 / GOV-013) | After (v1.16.0 / GOV-014) | Source of the advancement |
|---|---|---|---|
| REQ-12212 | Not implemented (packaging requirement, ADR-0012 D4/D12) | **Implemented at source level (engineering-complete), release-unverified** | ET-062's `desktop_app.spec` and real, guarded onedir build (Execution Record §5–§6), independently re-verified by IR-075 §3 with "no defect found," and IR-075 §10's explicit closure-eligibility determination — no wording beyond what IR-075 §10 itself supports |
| REQ-12213 | Partially implemented; frozen binary end-to-end pending | **Unchanged tier — partially implemented**, additionally citing ET-062's real-bundle (not simulated) frozen `ResourceLocator` verification as newly-discharged evidence | IR-075 §4/§10: real-bundle verification confirmed genuine; binary-level end-to-end UI acceptance (a true OS-subprocess launch of `WAR Pro.exe`) explicitly and correctly deferred to the future Windows 11 Smoke Test (Finding F-2) — "no broader advancement is supported" |
| REQ-12214..12217 | Not implemented | **Unchanged** | No checksum/smoke-test/security-review/signing evidence exists; not touched by ET-062 |
| GOV-013 (self-status) | Complete — independent review pending | **Closed** | IR-073, organization-independent, Approved with Observation, no Defect and no blocking Condition, explicit "Ready for Freeze" determination |
| Catalog self-attribution (IR-073 Finding G-1) | "Requirement states as reconciled by GOV-012" (stale since GOV-013) | "Requirement states as reconciled by **GOV-014**" | Wording-only correction; no factual requirement claim was ever wrong (IR-073's own characterization) |

**No requirement was promoted beyond what ET-062's own Execution Record, and IR-075's independent re-derivation of every substantive claim in it, already evaluated as true.** No requirement was demoted. REQ-12213 is deliberately held at its existing tier, not advanced further, per IR-075 §10's own explicit "no broader advancement is supported."

## 5. ET-062 and GOV-013 disposition

Both recorded as **Closed** in the Catalog and Matrix, citing:
- **ET-062**: IR-074 (session-level supporting review) and IR-075 (organization-independent review, commit `8231ee79b4ce838728bfc71e8e318de35f616fa0`, Approved with Observation, no Defect and no blocking Condition).
- **GOV-013**: IR-073 (organization-independent governance review, commit `fe2c7cf5545ffe01ce21633ad4a85e2a0aa00155`, Approved with Observation, no Defect and no blocking Condition, "Ready for Freeze").

Full citation chain and evidence detail: `tasks/GOV-014-et-062-and-gov-013-closure-evidence.md`, matching IR-075's and IR-073's own findings exactly, not asserted independently of them.

## 6. Build Tool Provenance Reconciliation

Reconciled by citation only — no new acquisition, fetch, or installation performed by this Execution Record. Full detail: `tasks/GOV-014-et-062-and-gov-013-closure-evidence.md` §3.

| Field | Value |
|---|---|
| Tool / version | PyInstaller `6.21.0` |
| Source | PyPI, `https://pypi.org/simple` |
| SHA-256 (`pyinstaller-6.21.0-py3-none-win_amd64.whl`) | `7fae06c494ce0ebfe6bd3055c0e409def884f63af2e3705d06bd431ad9237fc7` — self-reported by ET-062 Execution Record §2, **independently re-fetched from PyPI's own JSON API and confirmed byte-identical by IR-075 §2** |
| Scope | Build-time only — installed into the untracked `.venv` only; never added to `pyproject.toml`; no `wheelhouse/` file touched |
| Runtime dependency closure | **Unchanged** — ADR-0008/RCR-001 eight-package closure remains byte-identical; independently re-confirmed by this record's own `grep -n pyinstaller pyproject.toml` (no match) and `pip check` (`No broken requirements found.`), re-run 2026-08-01 |

## 7. Runtime/test/architecture modification check

Re-confirmed by three independent means: (a) `git diff --name-only` restricted to `desktop_app`, `tests`, `adr`, `pyproject.toml`, `desktop_app.spec` → empty; (b) the full regression suite was **not** re-executed by this record — this Governance Reconciliation cycle, like GOV-013 before it, performs no Runtime Development and changes no test file, so re-running the suite would re-derive a fact IR-075 §7 already independently re-executed and disclosed (**556 passed, 1 failed, 5 skipped, 2 warnings**, same known failure) — that figure is cited, not re-run, consistent with GOV-013's own precedent of treating full-suite re-execution as the ET's/IR's evidence, not the GOV cycle's own; (c) direct read of both modified files confirms every hunk lands inside metadata/constraint-bullet/revision-row (Catalog) or the GOV-008 section only (Matrix).

## 8. Validation Results

All commands run in the repository's pre-existing `.venv`. No package installed, upgraded, or removed.

| Check | Result |
|---|---|
| `git status --porcelain` (before this record's own write) | Exactly the expected change set (§3) plus the pre-existing `wheelhouse/` |
| `git diff --name-only -- desktop_app tests adr pyproject.toml desktop_app.spec` | Empty — confirmed no Runtime, test, ADR, RCR, or packaging-spec file was touched |
| `git diff --check` | Clean, exit 0 |
| `.venv\Scripts\python.exe -m pip check` | `No broken requirements found.` |
| `grep -n pyinstaller pyproject.toml` | No match |

No known-failure reconciliation is required here: this cycle touches no test file, so the one pre-existing, disclosed baseline failure (`tests/test_desktop_app_shell_validation_workflow.py::test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1`) is neither newly triggered nor newly resolved by this record — it remains exactly the state IR-075 §7 most recently confirmed.

## 9. Documentation drift check

**No underclaim remains** for REQ-12212: the Catalog and Matrix now state "implemented at source level (engineering-complete), release-unverified," matching exactly what IR-075 §10 determined the evidence supports — no more, no less. **No overclaim was introduced**: REQ-12213 stays "partially implemented" (not advanced further); REQ-12214..12217 stay "not implemented"; RB-1..RB-11 stay standing; RB-12 stays "not fully discharged"; no checksum, Windows 11 Smoke Test, offline security review, SBOM, signing, or v0.3.0 Release Gate claim exists anywhere in either registry. GOV-013's closure is recorded exactly as IR-073 determined it — "Approved with Observation," not silently upgraded to an unqualified approval. IR-073's Finding G-1 is corrected in place (wording only); IR-073's Finding G-2 (test-suite hygiene) is **not** addressed by this record — it names no follow-up ET/GOV item and is left exactly as IR-073 recorded it, a disclosed, non-blocking observation this Work Order was not authorized to resolve.

## 10. Final status

```
Complete — independent review pending
```

GOV-014 is **not Closed**. Closure requires an organization-independent review (a future IR, following the GOV-009..GOV-013 / IR-...-073/075 precedent) — this Work Order does not authorize it.

## 11. ET-063 Readiness Assessment

Checked independently against the reconciled registries and the Repository state, exactly as GOV-013 §11 checked ET-062 readiness before it existed:

- Catalog and Matrix now agree with HEAD through ET-062 — no known documentation underclaim remains for REQ-12212.
- ET-062 is recorded **Closed** in both registries; GOV-013 is recorded **Closed** in both registries.
- REQ-12213, REQ-12214..12217 remain partially implemented / not implemented; release blocking remains **Yes** — the release boundary is intact and unweakened; ET-062's packaging evidence discharges no RB item.
- **This record does not start, create, scope, derive, or prepare ET-063, a Windows 11 Smoke Test, a Security/SBOM record, or any Runtime, ADR, or RCR change — all explicitly forbidden to this Work Order and not attempted.**

**Verdict: this record stops here, as instructed. No readiness recommendation for ET-063 is offered — that determination is out of this Work Order's scope by explicit prohibition, not merely deferred.**

## Traceability

GOV-014 (this record); GOV-014 Work Order (**Proposed — not authorized for execution**, unedited); Closure Evidence (`tasks/GOV-014-et-062-and-gov-013-closure-evidence.md`); trigger: IR-075 §10, IR-073 Finding G-1; **ET-062 (Closed, `fc8c47a4`, IR-074 + IR-075)**; **GOV-013 (Closed, `6121f96b`, IR-073)**; IR-075 (organization-independent, `8231ee79`, sealed, unedited); IR-074 (session-level, unedited); IR-073 (organization-independent, `fe2c7cf5`, sealed, unedited); DOC-004 **v1.15.0 → v1.16.0**; `spec/governance/traceability-matrix.md` (GOV-008 section reconciled); GOV-013 Closed (IR-073) — the precedent this repeats; ET-063 (**not authorized, not scoped, not derived, not prepared, not started**); Windows 11 Smoke Test, Security/SBOM record (**not started, not authorized, out of scope**).
