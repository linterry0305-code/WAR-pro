# GOV-026 — RB-2 (Desktop Shell / GUI / Entry Point / Composition Root) Reconciliation Disposition — Work Order

## 1. Identifier and Status

| Field | Value |
|---|---|
| Document ID | GOV-026 |
| Type | Governance Work Order |
| Status | Authorized |
| Cycle | RB-2 reconciliation disposition |
| Date | 2026-08-10 |
| Baseline at authoring | HEAD `3b3c0a5b913e8289de5fc74e37d69d7a515b4e4d` (IR-113 commit) |
| Authoring session | Same session as this Work Order's Execution Record and IR-114 (session-level, not organization-independent — disclosed explicitly, §20) |

## 2. Objective

Reconsider Release Blocker **RB-2** ("Desktop Shell / GUI / entry point / composition root") against its own literal criterion (IR-058 §23), using already-committed, already-independently-reviewed **ET-058** evidence (IR-059 session-level, **IR-060** organization-independent), corroborated only where proper by **ET-063**/IR-078/**IR-079**'s real frozen-process evidence. Record a formal disposition — Discharged, Discharged with Qualification, Standing, or Not Ratified — consistent with this Repository's own established literal-satisfaction discharge doctrine (GOV-016 → RB-1/RB-5; GOV-019 → RB-8; GOV-020 → RB-6; GOV-024 → RB-7; GOV-025 → RB-3).

This is a **governance reconciliation / release-blocker disposition cycle**. It is explicitly **not**: desktop engineering, GUI remediation, RB-12 remediation, packaging work, or release publication.

## 3. Authorization Boundary

Explicitly triggered by GOV-016 Work Order §5's own disclosed boundary: *"a future GOV cycle may revisit RB-2/RB-3 on their own evidence if ever re-scoped to do so."* GOV-025 already exercised this boundary for RB-3 (`tasks/GOV-025-...`). This cycle is the parallel act for RB-2.

This cycle SHALL NOT:
- Modify `desktop_app/**`, any test file, `desktop_app.spec`, or `pyproject.toml`.
- Run engineering implementation, PyInstaller, or any rebuild.
- Modify `tasks/RR-002-*`, ET-058, IR-059, IR-060, ET-063, IR-078, or IR-079.
- Change any Requirement's recorded status.
- Change any Release Blocker other than RB-2.
- Authorize, imply, or perform any publication, `git push`, tag, or GitHub Release.
- Create an organization-independent review (this session may create only a session-level IR, disclosed as such).

## 4. Repository Reconstruction Gate

Performed fresh before this Work Order's authoring (results recorded in the Execution Record §1): root, branch, HEAD SHA/subject/parent, `origin/main` ahead/behind, local/remote tags, working-tree status, `git diff` / `git diff --cached` / `git diff --check`, highest GOV/IR/ET document IDs, document-ID collision scan.

## 5. RB-2 Criterion Reconstruction

Verbatim, `tasks/IR-058-gov-010-independent-governance-closure-review.md:400`:

> `| **RB-2** | **Desktop Shell / GUI / entry point / composition root** | **Standing** — no `main.py`, `__main__.py`, `tkinter` GUI, console script, or `[project.scripts]` exists |`

RB-2's literal criterion is an **existence** criterion: does a Desktop Shell, a Tkinter GUI, an application entry point, and a dependency composition root exist in the Repository. On its own literal text it is **not** a criterion about user workflow, validation presentation, preview, export interaction, packaging, or a launched binary — those are RB-1's, RB-3's, RB-9's, RB-10's, and RB-12's own separate subject matter, and must not be imported into RB-2's own criterion (§14).

## 6. ET-058 Evidence

From `tasks/ET-058-...-work-order.md` and `tasks/ET-058-...-execution-record.md`:

- `desktop_app/shell/composition.py` (121 lines) — the composition root: one function (`build_services()`) constructing `AnalysisService` and `ExportService` exactly once, called from `main()` only, never at import.
- `desktop_app/shell/main_window.py` (124 lines) — the Tkinter GUI; the sole module in the Repository importing a GUI toolkit. `Tk()` appears only inside `create_root()`; `mainloop()` only inside `MainWindow.start()`.
- `desktop_app/__main__.py` (15 lines) — the entry point, invoked as `python -m desktop_app`; `SystemExit(main())` inside a `__name__` guard; no console script, no `gui_scripts`, no `pyproject.toml` change.
- `desktop_app/shell/__init__.py` — package docstring and explicit re-exports only; no side effect.
- **Import inertness**: AST-scanned; no reference to `ResourceLocator`, `parents`, `cwd`, `getcwd`, `_MEIPASS`, `frozen`, or `executable`; no module-level call besides the `__main__` guard.
- **Fail-closed startup seam**: on startup failure, no window is constructed, `mainloop` is never entered, no fallback config directory is substituted, no repository-root path leaks into the reported message.
- **Tests**: `tests/test_desktop_app_shell.py` (102 passed), `tests/test_desktop_app_shell_startup_errors.py` (14 passed) — 116/116 passed; full regression 451 passed, 1 skipped, 2 pre-existing warnings.
- ET-058's own Execution Record explicitly recorded ET-058 as `Complete — independent review pending`, requiring a separate-party organization-independent review before closure — supplied by IR-060 (§7 below).

## 7. IR-059 / IR-060 Authority

- **IR-059** (`tasks/IR-059-...md`) — explicitly session-level, disclosed as not organizationally independent (its own Observation O-1: *"Independence limitation... IR-060 — a separate-party, organization-independent review — is required before ET-058 may be recorded as Closed."*). Decision: **Approved with Observation**.
- **IR-060** (`tasks/IR-060-...md`) — organization-independent: *"Different working session, different agent instance; no participation in authoring, authorizing, executing, testing, recording, reviewing, or committing ET-058."* Wrote an independent verification harness that arms every prohibited startup behaviour before the first shell import: **11/11 independent checks passed**. Launched the entry point as a real process twice, forced headless from outside the Repository (forced-failure run: `stderr` message, no repository-root path, exit code `1`; real-services run: exit code `0`). Independently constructed a real `Tk` root and a real `ttk.Label`. Decision: **Approved with Observation**; Defects: **None**; Conditions: **None**. §33/§34: *"Organization-independent review satisfied."* Commit reviewed: `fd03b4e8de5e2c6b46b94613a4c87abf78ef735a`; IR-060's own commit: `c051d9cf7553ca0efc155059b00cb8278e09b725`.
- IR-060 §24: *"Closed at source level, by this organization-independent review. Closure covers exactly: Desktop Shell skeleton, application entry point, dependency composition root, startup import inertness, startup fail-closed seam, headless startup verification, and Tkinter framework use. It covers nothing about user workflow, validation or error presentation, preview, export interaction, packaging, frozen binary, or release readiness."*

## 8. IR-060's Own RB-2 Commentary — Informative, Not Controlling

IR-060's own RB status table (line 585) separately describes RB-2 as *"advanced at source level only, not discharged,"* reasoning from a broader notion of RB-2 that additionally requires user workflow, preview, and export interaction — elements absent from IR-058 §23's own literal text (§5 above). This Repository's own established doctrine treats a triggering ET/IR record's own conservative self-description as informative, not dispositive, of a later GOV cycle's own disposition: GOV-016 discharged RB-1 despite ET-063's own Execution Record stating *"this record only supplies the engineering evidence a future GOV cycle may cite for RB-1/RB-5"* — i.e. GOV-016 exercised independent literal-criterion judgment rather than mechanically adopting the triggering record's own narrower self-description. This cycle applies the same discipline to RB-2 against IR-060.

## 9. ET-063 / IR-078 / IR-079 Supplementary Role

ET-063's real onedir `WAR Pro.exe` OS-subprocess launch (PID `23656`), exact-PID GUI-window match (title `"WAR Pro"`), and clean `WM_CLOSE`-triggered exit (code `0`) — session-reviewed by IR-078 (explicitly session-level, explicitly *"NOT organization-independent"*), independently re-executed twice more by **IR-079** (organization-independent, Approved with Observation, no Defect, no Condition, commit `1d1183a9293bbb6dca3d20505154c512288f518e`) — is **corroborating evidence only**: it demonstrates that the same Shell/composition-root path ET-058 built also runs, for real, in a frozen OS-process context. Neither ET-063's Execution Record, IR-078, nor IR-079 mentions RB-2 by ID or claims to satisfy it; all three frame their own scope around RB-1/RB-5 and REQ-12213/REQ-12215 only. RB-2's literal criterion (§5) is already fully met by ET-058/IR-060 alone, at source level, without needing ET-063 — ET-063 is cited here only as corroboration, exactly as GOV-025 cited it for RB-3.

## 10. GOV-016 Scope-Boundary Assessment

GOV-016 Work Order §5 (verbatim): *"RB-2 is ET-058's own named blocker and RB-3 is ET-062's own named blocker, neither of which this cycle's authorized scope (ET-063 reconciliation only) extends to reopening. Discharging them here would be scope creep beyond what this session's own governing instruction authorized... This is disclosed as a boundary, not silently decided; a future GOV cycle may revisit RB-2/RB-3 on their own evidence if ever re-scoped to do so."* This was an **authorized-scope** reason (GOV-016's own cycle was authorized only to reconcile ET-063), not a merits finding that RB-2's underlying evidence was insufficient — GOV-016 itself acknowledged *"a real Shell/GUI and a real PyInstaller build both now demonstrably exist and run."* This cycle is explicitly re-scoped to reach RB-2's own merits, exactly as GOV-025 was re-scoped to reach RB-3's.

## 11. Criterion-to-Evidence Matrix

| RB-2 Criterion element | Primary evidence | Review authority | Status |
|---|---|---|---|
| Desktop Shell exists | `desktop_app/shell/main_window.py` (124 lines), `MainWindow` class | IR-060, 11/11 independent checks | Met |
| GUI (Tkinter) exists | `Tk()`/`ttk` construction in `main_window.py`; sole toolkit-importing module in the Repository | IR-060, independently constructed a real `Tk` root | Met |
| Application entry point exists | `desktop_app/__main__.py`, `python -m desktop_app`, stable exit codes `0`/`1` | IR-060, two real process launches (forced-failure exit `1`; real-services exit `0`) | Met |
| Dependency composition root exists | `desktop_app/shell/composition.py`, single `build_services()` call site | IR-060, no duplicate construction found | Met |
| *(Supplementary)* real-process launch | ET-063 subprocess PID `23656` | IR-079, re-executed twice more | Met — corroborating only |
| *(Supplementary)* real GUI window | ET-063 exact-PID `EnumWindows` match, title `"WAR Pro"` | IR-079 | Met — corroborating only |
| *(Supplementary)* clean exit | ET-063 `WM_CLOSE` → exit code `0` | IR-079 | Met — corroborating only |

All four literal criterion elements: **Met**.

## 12. Core Governance Question

*Do ET-058 and its organization-independent review evidence satisfy RB-2's own literal criterion sufficiently for discharge?*

**Yes**, per §11 — every literal element of RB-2's IR-058 §23 text is independently confirmed with no Defect and no Condition. ET-063/IR-079 corroborate only (§9); they are not necessary to this conclusion.

## 13. RB-12 Relationship

RB-12 (IR-060 §31/§32, *"No GUI-visible fatal-error surface,"* a pre-root `stderr`-only startup failure) was raised by **IR-060 itself** as a **new, separate** blocker, explicitly stated to require resolution *"by the packaging or error-presentation phase before any Desktop release — **not** before ET-058's source-level closure"* (IR-060, line 595). No document in the Repository treats RB-12 as a prerequisite for RB-2's discharge; every enumeration from GOV-011 onward lists them as independent standing blockers side by side, never as a dependency chain. RB-12 remains Standing and unaffected by this cycle.

## 14. Qualification (if Discharged)

Limited exactly to: *"Desktop Shell, GUI (Tkinter), application entry point, and dependency composition root exist at source level and are independently validated (ET-058, commit `fd03b4e8de5e2c6b46b94613a4c87abf78ef735a`; IR-060, organization-independent, Approved with Observation, no Defect, no Condition), corroborated at the real-OS-process tier by ET-063/IR-079's genuine subprocess launch, GUI-readiness, and clean exit."*

Does **not** cover and must not be read to imply:
- The full Import→Analysis→Committee→Report→Preview→Export workflow driven inside the frozen process (RB-1's own separately-discharged, separately-qualified domain, GOV-016/GOV-017).
- Validation/error-presentation completeness beyond the root-exists-only startup dialog (RB-12, Standing).
- The packaging/build chain (RB-3, separately Discharged, GOV-025).
- Checksum publication (RB-4, Standing).
- SBOM (RB-7, separately Discharged, GOV-024).
- Offline security review (RB-6, separately Discharged, GOV-020).
- Unsigned-binary disclosure (RB-8, separately Discharged, GOV-019).
- Release Gate discharge (RB-9, Standing).
- Push/tag/GitHub Release authorization (RB-11, Standing).
- Overall v0.3.0 release readiness (RR-002, sealed, Not Ready).

## 15. Requirement State Preservation

REQ-12201, REQ-12202, REQ-12203, REQ-12204, REQ-12219, REQ-12220, and REQ-12222 are already recorded "implemented at source level" by GOV-011 and later cycles. This cycle changes **no** Requirement status.

## 16. Catalog / Matrix Append-Only Rule

Mirroring GOV-025's own precedent exactly:
- `spec/04-requirements-catalog.md`: one appended Revision History row (1.25.0 → 1.26.0) and a metadata `Version`/`Last updated` bump. No edit to the Constraints bullet (GOV-025 made none either).
- `spec/governance/traceability-matrix.md`: one appended clause at the end of the GOV-008 narrative paragraph, and one appended clause at the end of the REQ-12201..12222 row's Status cell. No existing Standing history is deleted, rewritten, or reordered.

## 17. Other-RB / No-Rebuild / Release-Readiness Rules

Only RB-2 may change. Preserved exactly: RB-1 Discharged (qualified, GOV-016/GOV-017); RB-3 Discharged (qualified, GOV-025); RB-4 Standing; RB-5 Discharged (GOV-016); RB-6 Discharged (qualified, GOV-020); RB-7 Discharged (qualified, GOV-024); RB-8 Discharged (GOV-019); RB-9 Standing; RB-10 Standing; RB-11 Standing; RB-12 Standing. No code, test, `.spec`, or dependency file is touched. `tasks/RR-002-*` (sealed historical snapshot, Not Ready) is not edited. v0.3.0 remains **not release-ready**; **Release blocking: Yes**.

## 18. Acceptance Criteria

1. RB-2 literal criterion reconstructed unambiguously (§5). 2. ET-058 evidence directly satisfies all literal elements (§11). 3. IR-060 organization-independent authority valid (§7). 4. No unresolved Defect blocks the claim (IR-060: Defects None, Conditions None). 5. ET-063 used only as corroboration (§9). 6. RB-12 shown independent (§13). 7. No new engineering performed. 8. Qualification accurate and bounded (§14). 9. No Requirement status changed (§15). 10. Catalog/Matrix append-only (§16). 11. Only RB-2 changes (§17). 12. Release readiness remains Not Ready (§17).

## 19. Stop Conditions

Stop immediately if: RB-2's literal criterion is found unmet by fresh re-reading; IR-060 is found to carry an unresolved blocking Defect or Condition; RB-12 is found to be a genuine prerequisite; discharge is found to require new code; a Catalog/Matrix material contradiction is found; unexplained repository drift is found; a document-ID collision is found; an unexpected v0.3.0 tag/Release/publication-state drift is found.

## 20. Review Plan

This Work Order and its Execution Record are authored same-session — **not** organizationally independent. A session-level IR (**IR-114**, next available ID) is created disclosing that non-independence explicitly, per this Repository's established two-tier pattern (compare GOV-025 → IR-112 session-level → IR-113 organization-independent). An organization-independent review of this GOV-026 cycle remains **pending**, to be performed by a separate future session; it is not created here.

## 21. Commit Rule

If disposition completes and no Stop Condition triggers: one local commit containing only this Work Order, its Execution Record, IR-114, and the Catalog/Matrix append-only edits. No push, no tag.

## Traceability

IR-058 §23 (RB-2 origin) · ET-058 Work Order/Execution Record · IR-059 · IR-060 · GOV-016 Work Order/Execution Record §5 · ET-063 Execution Record · IR-078 · IR-079 · GOV-025 (RB-3 precedent) · `spec/04-requirements-catalog.md` · `spec/governance/traceability-matrix.md` · `tasks/RR-002-v0.3.0-release-readiness-review.md`
