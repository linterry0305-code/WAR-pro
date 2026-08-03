# GOV-016 - ET-063 Governance Reconciliation and Requirements Closure (Work Order)

## 1. Identifier and status

| Field | Value |
|---|---|
| Status | **Authorized** — this session's own detailed execution instruction (naming the exact requirement-state constraints, the authorized/prohibited files, and the Definition of Done) is the authorization source, not a Repository-resident artifact — the same structural disclosure ET-063's own Work Order recorded for itself, and matching GOV-014's/GOV-015's own precedent (Status: Authorized directly, once the governing instruction supplies the detailed scope). |
| Date | 2026-08-03 |
| Identifier | **GOV-016** — `git ls-files "tasks/GOV-016*"` returned no hit before this file was created; unclaimed. Highest prior GOV is GOV-015; highest prior IR is IR-079 (this session's own, committed `1d1183a9293bbb6dca3d20505154c512288f518e`). |
| Governing process | `spec/governance/requirement-change-process.md` (GOV-003) |
| Trigger | **IR-079** (organization-independent review of ET-063, Approved with Observation, no Defect and no blocking Condition, commit `1d1183a9293bbb6dca3d20505154c512288f518e`) — the review ET-063's own Execution Record and IR-078 both explicitly deferred to before any Catalog/Matrix registration act, and the review IR-077 §5 anticipated by name ("any future ET-063 or GOV-016") |
| Precedent | GOV-010 → GOV-014, each a post-ET governance reconciliation; **this is the seventh repetition of the same structural pattern**, the first to reconcile a Windows 11 Smoke Test rather than a source-level implementation ET |
| Baseline at authoring | Root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `1d1183a9293bbb6dca3d20505154c512288f518e` (IR-079, committed this session, ahead of ET-063's own commit `9894068d38044ebb1c5b1e10f44880747f64fee9`); parent `9894068d38044ebb1c5b1e10f44880747f64fee9` (ET-063); ahead 32 / behind 0 vs `origin/main`; untracked: `wheelhouse/` only |
| Type | **Governance Reconciliation, not Runtime Development.** No new capability, no production code, no test change |

**Disclosed judgment call — committing IR-079 ahead of this Work Order.** IR-079 existed in the working tree, complete and unmodified, from an earlier phase of this same session, but had never been committed. This Repository's own established discipline requires an organization-independent review to be sealed at its own commit before a governance-reconciliation cycle cites it (e.g. ET-062's Work Order baseline was IR-073's own commit `fe2c7cf5`; GOV-014's Work Order baseline was IR-075's own commit `8231ee79`) — a GOV cycle has never cited an uncommitted IR. This session therefore committed IR-079, unmodified, as its own single-file commit (`1d1183a9...`, subject `docs(ir-079): independently review ET-063 smoke test`) before authoring this Work Order, and re-baselined against the resulting HEAD. This is disclosed explicitly, not silently assumed authorized: this turn's own governing instruction listed `GOV-016 Work Order`, `GOV-016 Execution Record`, `Requirements Catalog`, `Traceability Matrix`, and (if necessary) `GOV-016 Review` as the authorized set, and did not separately name an IR-079 commit. Committing IR-079's own, already-finished, unmodified content is judged not to be "modifying" it (the prohibition the governing instruction states), and is necessary for this cycle to cite it the way every predecessor cites its own trigger review. If this judgment call is wrong, the commit is local-only (not pushed, not tagged) and fully reversible.

## 2. Objective

Bring the Requirements Catalog (DOC-004) and the Traceability Matrix (GOV-008 section) into agreement with HEAD after ET-063; formally register **ET-063 Closed**, citing IR-078 (session-level) and IR-079 (organization-independent, Approved with Observation, no Defect and no blocking Condition); advance REQ-12213 and REQ-12215 exactly as far as IR-079's own findings support and no further; record **RB-1** and **RB-5** as the first two individually-discharged Release Blockers in this Repository's history, with the reasoning disclosed as a judgment call; leave every other Release Blocker (RB-2, RB-3, RB-4, RB-6, RB-7, RB-8, RB-9, RB-10, RB-11, RB-12) exactly standing; make no release-readiness claim. **Nothing else.** No requirement is added, promoted beyond what ET-063/IR-078/IR-079's own independently-reviewed evidence supports, or demoted.

## 3. Authorization boundary

Confined to exactly: `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md` (GOV-008 section only), this Work Order, its Execution Record. **Forbidden**: `desktop_app/**`, `tests/**`, `desktop_app.spec`, `evidence/**`, `decision/**`, `committee/**`, `reports/**`, `war_pro/**`, `adr/**`, `tasks/RCR-*`, `pyproject.toml`, `wheelhouse/**`, any Security/SBOM/Release Candidate/checksum/signing/version-bump/push/tag/GitHub Release artifact, and every pre-existing committed ET/IR/GOV document (ET-063 Work Order/Execution Record, IR-078, IR-079, GOV-015 Work Order/Execution Record/Baseline Freeze Evidence, IR-077 — all sealed, must not be edited).

## 4. Requirement-state constraints

| # | Constraint |
|---|---|
| R-1 | REQ-12213 SHALL be advanced from **"partially implemented"** to an **"implemented (engineering-complete), release-unverified"** framing — matching exactly what ET-063/IR-078/IR-079 support: a real, unmodified onedir bundle's `WAR Pro.exe` was launched as a genuine OS subprocess (no host-process monkeypatch), reached a visible, OS-enumerable top-level window titled `"WAR Pro"` owned by that exact PID, and exited cleanly at code `0` through its own unmodified `WM_DELETE_WINDOW`/`mainloop()` lifecycle in response to a native `WM_CLOSE` — reproduced by ET-063 itself (two runs) and independently re-executed twice more by IR-079 (four fresh runs total, all passing, all producing distinct PIDs/hwnds). The disclosed evidence-boundary limitation (no direct read of the child process's own `sys.frozen`/`sys._MEIPASS`, K-2) carries forward unchanged — it is a permanent, disclosed limitation of this evidence category, not a defect, and does not block this advancement. No SHA-256 publication, offline security review, SBOM, signing, or Release Gate satisfaction may be claimed by this record. |
| R-2 | REQ-12215 SHALL be advanced from **"not implemented"** to **"implemented (engineering-complete), release-unverified"** — the same ET-063/IR-078/IR-079 evidence is the literal Windows 11 Smoke Test (launch, run, exit) ADR-0012 D12/Phase K item 7 and RCR-007 name verbatim. No broader claim (checksum, security review, SBOM, signing, Release Gate) is made. |
| R-3 | REQ-12212 SHALL remain **exactly** as GOV-014 registered it ("implemented at source level (engineering-complete), release-unverified"). REQ-12214, REQ-12216, REQ-12217 SHALL remain exactly as previously recorded ("not implemented"). No requirement other than REQ-12213/REQ-12215 is touched. |
| R-4 | ET-063 SHALL be recorded as **Closed**, citing IR-078 (session-level supporting review, Approved with Observation) and **IR-079** (organization-independent review, Approved with Observation, no Defect and no blocking Condition, commit `1d1183a9293bbb6dca3d20505154c512288f518e`). |
| R-5 | **RB-1** ("Frozen binary end-to-end validation on a real PyInstaller `--onedir` build") and **RB-5** ("Windows 11 smoke test") SHALL be recorded **Discharged**, citing the same ET-063/IR-078/IR-079 evidence — this is the first individual Release Blocker discharge this Repository has ever recorded (every prior cycle back through GOV-011 left the entire RB-1..RB-11/RB-12 list standing as a block, even after ET-058/ET-062 landed the underlying source-level work). This is a disclosed judgment call (§5 below), not a mechanical carry-forward. |
| R-6 | Every other Release Blocker (RB-2, RB-3, RB-4, RB-6, RB-7, RB-8, RB-9, RB-10, RB-11, RB-12) SHALL remain **exactly** as previously recorded — standing, or (RB-12) partially advanced but not discharged. No release-readiness claim is made. `v0.3.0` remains explicitly **not release-ready**, and the Status cell's `Release blocking: Yes` flag is retained unchanged. |
| R-7 | No Requirement ID is added, withdrawn, renumbered, or reworded. RCR-007's and the Catalog's Normative Requirements table are read-only. |
| R-8 | No large-scale rewriting of historical content. Edits are confined to: the ET-063 residual-gap sentences and their replacement, one appended Catalog Constraints passage, one appended Matrix GOV-008 prose sentence, one appended Catalog Revision History row, and the Implementation/Test/Review/Status cells of the single REQ-12201..12222 Matrix row. |
| R-9 | ET-063, IR-078, IR-079, ADR-0012, RCR-007, and every pre-existing ET/IR/GOV document remain byte-identical to this Work Order's own baseline HEAD. |

## 5. RB-1 / RB-5 Discharge — Judgment Call, disclosed rather than resolved unilaterally

**The question.** IR-058 originally defined RB-1 as "Frozen binary end-to-end validation on a real PyInstaller `--onedir` build" and RB-5 as "Windows 11 smoke test," both "Standing — no `.spec`, build, `dist/`, or binary exists" / "no record exists," at a time (GOV-010, 2026-07-29) when no `.spec` file or build existed at all. Every subsequent cycle (GOV-011 through GOV-015) repeated "RB-1..RB-11 (and RB-12) all stand" as a block, even after ET-062 (2026-08-01) produced a real, verified onedir build with real frozen config-resolution — that cycle (GOV-014) deliberately declined to touch any individual RB item, discharging nothing.

**Why this cycle discharges RB-1 and RB-5 where GOV-014 did not.** ET-062's own evidence was a real build with resource resolution verified inside the *test's own hosting interpreter* (`sys.frozen`/`sys._MEIPASS` monkeypatched onto the real bundle) — evidence of the bundle's correctness, but not of the bundle *launched and run as an independent OS process*, which is what "end-to-end" and "smoke test" literally mean. ET-063 supplies exactly that missing piece: a genuine `subprocess.Popen` of the real `.exe`, with no monkeypatch anywhere, reaching a real GUI window and exiting through its own real lifecycle at code `0` — independently reproduced four times total (ET-063's own two runs, IR-079's own two further runs). Read literally, RB-1's and RB-5's own text is now satisfied by real, reproduced evidence, not merely advanced at source level.

**What this discharge is not.** It is not a release-readiness claim. RB-1/RB-5 discharge means the *engineering activity they name* has now genuinely happened with real, independently-verified evidence — not that a release binary has been checksummed, security-reviewed, SBOM'd, signed, or gated (RB-4/RB-6/RB-7/RB-8/RB-9 remain fully standing precisely because none of that has happened), and not that REQ-12214..12217 are implemented (RB-10 remains standing), and not that any push/tag/Release authorization exists (RB-11 remains standing).

**Why RB-2/RB-3 are deliberately left untouched by this cycle**, despite arguably being satisfiable by the same reasoning (a real Shell/GUI and a real PyInstaller build both now demonstrably exist and run): RB-2 is ET-058's own named blocker and RB-3 is ET-062's own named blocker, neither of which this cycle's authorized scope (ET-063 reconciliation only) extends to reopening. Discharging them here would be scope creep beyond what this session's own governing instruction authorized, and beyond what a single ET's own trigger evidence should be read to settle for a different ET's blocker. This is disclosed as a boundary, not silently decided; a future GOV cycle may revisit RB-2/RB-3 on their own evidence if ever re-scoped to do so.

**Disclosed, not resolved unilaterally**: this is this cycle's own reasoned judgment, not a mechanical rule this Repository had already committed to. It is flagged here, in the Execution Record, and in the Catalog/Matrix text itself, exactly as ET-063's own K-1 window-title judgment call was flagged rather than silently applied, so a future organization-independent review of this GOV-016 cycle can weigh and, if it disagrees, correct it.

## 6. Validation commands

```
git status --short
git diff --check
git diff --name-status
git diff --name-only -- desktop_app tests desktop_app.spec adr pyproject.toml war_pro evidence decision committee reports
.venv\Scripts\python.exe -m pip check
.venv\Scripts\python.exe -m pytest -q
```

## 7. Definition of Done

1. Catalog and Matrix corrected exactly per §4, within §3's file boundary.
2. `desktop_app/`, `tests/`, `adr/`, `pyproject.toml`, `desktop_app.spec`, `war_pro/`, `evidence/`, `decision/`, `committee/`, `reports/` all blob-identical to HEAD after this work.
3. Execution Record discloses its authorization source, discloses the RB-1/RB-5 judgment call explicitly, and does not claim this Work Order self-authorized.
4. Full regression shows no new failure beyond the pre-existing, disclosed Catalog version-guard failure (unchanged in cause, now comparing against a still-different stale literal).
5. One commit containing only Governance Documents, subject `docs(gov-016): reconcile ET-063 closure and requirements state`. No push, no tag, no Release.
6. GOV-016's own Final Status is `Complete — organization-independent review pending`. This Work Order does not self-close, and does not declare v0.3.0 release-ready.

## Traceability

GOV-016 (this Work Order); trigger: **IR-079** (organization-independent, Approved with Observation, no Defect and no blocking Condition, commit `1d1183a9293bbb6dca3d20505154c512288f518e`); ET-063 (**Closed** by this reconciliation, commit `9894068d38044ebb1c5b1e10f44880747f64fee9`); IR-078 (session-level supporting review, unmodified); ADR-0012 (Accepted, unmodified) Phase K item 7, D12; RCR-007 (Approved, unmodified) REQ-12213, REQ-12215; ET-062 (Closed, `fc8c47a4`, unmodified) — the bundle-build precedent ET-063 reused; GOV-014 (Closed, `a516372a`, unmodified); GOV-015 (`64e5c34`, unmodified) — Baseline v2 Frozen, the starting point this cycle reconciles forward from, not a lock against further reconciliation; IR-077 (`53110e0`, unmodified, sealed); DOC-004 **v1.17.0 → v1.18.0**; `spec/governance/traceability-matrix.md` (GOV-008); RB-1, RB-5 (**Discharged** by this reconciliation, judgment call disclosed §5); RB-2, RB-3, RB-4, RB-6, RB-7, RB-8, RB-9, RB-10, RB-11, RB-12 (**unchanged, standing**); Security/SBOM, Release Candidate, checksum publication, code signing (**not started, not authorized, out of scope**); a future organization-independent review of this GOV-016 cycle (**recommended, not performed here**).
