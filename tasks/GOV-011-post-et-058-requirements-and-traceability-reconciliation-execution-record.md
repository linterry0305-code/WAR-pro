# GOV-011 - Post-ET-058 Requirements and Traceability Reconciliation (Execution Record)

| Field | Value |
|---|---|
| Status | **Complete — independent review pending** |
| Date | 2026-07-30 |
| Work order | `tasks/GOV-011-post-et-058-requirements-and-traceability-reconciliation-work-order.md` |
| Review | `tasks/IR-061-gov-011-post-et-058-reconciliation-review.md` — **session-level**, not organizationally independent (§20 D-1, §14) |
| Discharges | IR-060 **O-11** (registry staleness after ET-058) |
| Does **not** discharge | Any release blocker; IR-058 **RB-1..RB-11** and IR-060 **RB-12** all stand. Nothing about ADR-0012 phases 4–9 |

## 1. Repository baseline (verified before any modification)

| Check | Observed | Expected | Result |
|---|---|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` | same | **Match** |
| Branch | `main` | `main` | **Match** |
| HEAD | `c051d9cf7553ca0efc155059b00cb8278e09b725` | same | **Match** |
| Parent | `fd03b4e8de5e2c6b46b94613a4c87abf78ef735a` | same | **Match** |
| Subject | `docs(ir-060): close et-058 independent review` | same | **Match** |
| `git status --short` | `?? tasks/GOV-011-…-work-order.md`, `?? wheelhouse/` | same | **Match** |
| `v0.2.0^{}` / `origin/main` | both `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` | same | **Match** |
| ahead / behind | ahead 13, behind 0 | same | **Match** |
| Tag at HEAD | none | none | **Match** |

No deviation; no stop condition triggered. No baseline value was corrected by this role.

## 2. Authorization

**The Work Order was authored with Status `Proposed — not authorized for execution` and was, by its own terms, not self-authorizing.** Its Status field states: "This document confers no execution authority on itself. No Catalog edit, Matrix edit, Execution Record, or review has been created by it, and none may be created until a separate, explicit authorization instruction is issued."

**Execution authority for this record is the GOV-011 execution instruction issued on 2026-07-30**, which audited the Work Order against twelve required controls and, on their all being present, declared itself the formal external execution authorization. That instruction is the authorization source. **The Work Order did not acquire authority retroactively.**

As with GOV-010 and ET-058, that authorizing instruction is **not a Repository-resident artifact**: an auditor working from the Repository alone can confirm that the Work Order disclaims self-authorization and that this record names an external authorization, but cannot confirm the instruction's issuance or contents. This is the structural limitation IR-058 recorded as **O-2** and IR-060 restated as its own **O-2**, named here rather than left implicit.

### Work Order control audit (twelve controls)

Verified by reading the Work Order in full from disk (350 lines), not from any summary.

| # | Required control | Result |
|---|---|---|
| 1 | Identifier is `GOV-011` | Pass — H1 and §1 metadata; `GOV-011` had no other occurrence in the tree |
| 2 | Title is *Post-ET-058 Requirements and Traceability Reconciliation* | Pass — H1 |
| 3 | Status is `Proposed — not authorized for execution` | Pass — §1 |
| 4 | Scope limited to Catalog reconciliation, Matrix reconciliation, ET-058 evidence registration, test evidence, review evidence, observation disposition, Execution Record, session-level review | Pass — §2, §6, §7, §10, §11, §12, §13, §15, §19, §20 |
| 5 | Prohibits normative-text change, Requirement ID change, ADR/RCR change, ET-058/IR-059/IR-060 rewrite, production-code change, test change, `pyproject.toml` change, packaging/binary/release work, ET-059, push/tag/Release, `wheelhouse/`, unrelated hygiene cleanup, revision-history re-ordering, Matrix redesign | Pass — §4, §6, §7, §8, §16, §22, §23, §24, §25 |
| 6 | REQ-12213 must remain `Partially implemented` | Pass — §9 R-4 |
| 7 | REQ-12214..12217 must remain `Not implemented` | Pass — §9 R-6, §14 |
| 8 | Release blocking must remain `Yes` | Pass — §14 |
| 9 | ET-059 must remain `Not authorized` | Pass — §24 |
| 10 | Requires a session-level review | Pass — §15, §20 |
| 11 | Requires a subsequent organization-independent review | Pass — §21, naming `IR-062` |
| 12 | Work Order's original `Proposed` status must not be retroactively rewritten | Pass — §19 item 3 states the GOV-010 convention is preferred and that either choice must be disclosed |

No control was missing. Execution proceeded.

## 3. Work Order status transition

| Question | Answer |
|---|---|
| Status at authoring | `Proposed — not authorized for execution` |
| Status in the committed blob | **Unchanged** — `Proposed — not authorized for execution` |
| Was the Status row edited after authoring? | **No.** It was **not** rewritten to `Executed`, `Authorized`, or any other value |
| Was any other part of the Work Order edited? | **No.** The Work Order was found substantively correct and was committed byte-for-byte as authored |
| Where is the executed state recorded? | Here, in this Execution Record, and in IR-061 |
| Is the transition auditable? | Partially. Because no row was edited, the committed blob is the authored document and carries no unverifiable "only this row changed" claim. What a later reviewer still cannot verify from the Repository is the *external* authorization itself (§2), nor that the untracked blob was byte-identical before staging — the limitation IR-058 recorded as **O-1**. GOV-010's convention is followed deliberately |

## 4. Scope

Executed: reconciliation of the two authoritative governance registries with HEAD after ET-058, plus this record and IR-061. **Not** executed, not prepared, not authorized: any product-code or test change, any normative-requirement change, any Requirement ID change, any ADR or RCR change, any edit to a committed ET/IR/GOV document, any packaging or release work, ET-059, push, tag, GitHub Release, or `wheelhouse/` operation.

## 5. Authoritative evidence (re-derived, not inherited)

Every fact below was rebuilt in this session from the Repository and the commit objects.

| Source | How verified |
|---|---|
| `adr/ADR-0012-…md` (**Accepted**) | Read in full (79 lines). D3 names Tkinter and rejects PySide6/PyQt/wxPython/Kivy/Electron/web/WebView; D7 fixes resource resolution; D9 fail-closed; Phase K sequence item 3 is the Desktop Shell. **Blob unchanged** |
| `tasks/RCR-007-…md` (**Approved**) | Read in full (76 lines). REQ-12201..12222 normative text confirmed as the authority over any registry summary. **Blob unchanged** |
| `spec/04-requirements-catalog.md` | Read in full (88 lines at HEAD). Object of §6–§7 |
| `spec/governance/traceability-matrix.md` | Read in full (407 lines at HEAD). Object of §11–§13 |
| ET-058 Work Order (414 lines), ET-058 Execution Record (351 lines), IR-059 (276 lines), IR-060 (693 lines) | Read as **objects under review**, not as sources of truth |
| ET-058 commit `fd03b4e8de5e2c6b46b94613a4c87abf78ef735a` | `git diff-tree --name-status -r` → **nine paths, all `A`**; `git show --stat` → **9 files changed, 2402 insertions(+), 0 deletions** |
| IR-060 commit `c051d9cf7553ca0efc155059b00cb8278e09b725` | `git diff-tree --name-status -r` → **one path, `A tasks/IR-060-…md`**; **1 file changed, 693 insertions(+)** |
| `desktop_app/__main__.py` (15 lines) | Read in full. Docstring, one import, one `if __name__ == "__main__": raise SystemExit(main())` |
| `desktop_app/shell/__init__.py` (26 lines) | Read in full. Docstring and re-exports only |
| `desktop_app/shell/composition.py` (121 lines) | Read in full. `build_services()`, `ApplicationServices`, `main()`, one `try`/`except` |
| `desktop_app/shell/main_window.py` (124 lines) | Read in full. Sole GUI-toolkit importer; `create_root`, `build_placeholder_content`, `report_startup_error`, `MainWindow` |
| `tests/test_desktop_app_shell.py` (722 lines, 37 test functions) | Read in full |
| `tests/test_desktop_app_shell_startup_errors.py` (355 lines, 14 test functions) | Read in full |
| `desktop_app/resource_locator.py`, `application/analysis_service.py`, `application/export_service.py` | Read in full; **blobs byte-identical** across the ET-058 commit |
| `tests/test_desktop_app_analysis_service.py` (137 lines, 9 functions → 11 cases); `tests/test_desktop_app_analysis_service_resource_resolution.py` (204 lines, 10 functions → 16 cases) | Read in full |
| `tests/test_desktop_app_export_service.py` (287 lines, 17 functions → 17 cases); `tests/test_desktop_app_resource_locator.py` (470 lines, 35 functions → 42 cases + 1 skip) | **Evidence boundary, disclosed at §20 D-4:** verified by blob identity against HEAD, by re-execution, and by targeted inspection of their `parametrize` sites and the skip site (`:212`), **not** by full line-by-line reading |
| `desktop_app/` inventory | `git ls-files desktop_app` → **nine files: six substantive modules plus three package `__init__.py`** |
| Desktop test inventory | `git ls-files "tests/test_desktop_app*"` → **six modules** |
| Packaging absence | `git ls-files "*.spec" "build/*" "dist/*"` → **empty**; `pip list` shows no PyInstaller, PySide, PyQt, wx, or kivy |
| Resource-resolution single point | `git grep -n "parents\[" -- desktop_app` → only `resource_locator.py:5` (docstring) and `:69` — **unchanged sanctioned single point** |

## 6. Files changed

| File | Action | Diff size |
|---|---|---|
| `spec/04-requirements-catalog.md` | **Modified** | **4 insertions, 3 deletions** — lines 8, 12, 56 replaced; one row inserted at 85 |
| `spec/governance/traceability-matrix.md` | **Modified** | **2 insertions, 2 deletions** — lines 403 and 407 replaced, both inside the GOV-008 section |
| `tasks/GOV-011-…-work-order.md` | **Created** (previously untracked) — **Status row unedited**, content unedited | 350 lines |
| `tasks/GOV-011-…-execution-record.md` | **Created** — this file | — |
| `tasks/IR-061-gov-011-post-et-058-reconciliation-review.md` | **Created** — session-level review | — |

Five paths. **No product code, no test, no ADR, no RCR, no committed ET/IR/GOV document, and no `pyproject.toml` was modified.** `wheelhouse/` was not entered, read, hashed, staged, or committed.

## 7. Catalog version change

| Field | Before | After |
|---|---|---|
| `Version` | `1.12.0` | **`1.13.0`** |
| `Last updated` | `2026-07-29` | **`2026-07-30`** — the actual execution date, matching this commit's date. No backdating |

No other metadata field was touched: Document ID, Status, Owner, Approver, and Related documents are byte-identical.

## 8. Catalog revision entry

**Exactly one row appended**, at line 85, after the existing 1.12.0 row:

> `| 1.13.0 | 2026-07-30 | GOV-011 post-ET-058 reconciliation of REQ-12201..12222 against committed state (ET-058 fd03b4e8, reviewed by IR-059 session-level and IR-060 organization-independent c051d9cf), raised by IR-060 Observation O-11. Registers the Desktop Shell skeleton, the application entry point, and the dependency composition root as implemented at source level, the Tkinter framework boundary as source-level verified with the eight-package dependency closure unchanged, and the ET-058 test evidence (102 + 14 = 116 focused cases; full regression 451 passed, 1 skipped, 2 pre-existing warnings). Records IR-059 as a session-level supporting review, IR-060 as the organization-independent approval, and ET-058 as Closed at source level. Corrects REQ-12201, which HEAD had falsified as "not implemented". REQ-12213 remains partially implemented with frozen binary end-to-end pending; REQ-12214..12217 remain not implemented; the release boundary is unchanged and v0.3.0 remains not release-ready. No requirement is added, withdrawn, renumbered, re-scoped, or reworded; no implementation, GUI, packaging, or release authorization is granted. |`

**No existing revision row was edited, reordered, renumbered, or removed.** Verified by segment comparison: lines 68–84 of the Catalog are **byte-identical** to HEAD. The pre-existing 1.9.0 mis-ordering (the 1.9.0 row sitting before 1.7.0) **stands untouched** (§19 H-1).

## 9. Normative integrity verification

Verified by comparing HEAD's blob against the working tree segment by segment, not by reading a `--stat` summary.

| # | Check | Method | Result |
|---|---|---|---|
| 1 | Normative Requirements table byte-for-byte unchanged | Catalog lines **19–42** compared against `git show HEAD:` | **Identical** |
| 2 | Purpose and Scope unchanged | lines 15–18 | **Identical** |
| 3 | Informative Notes and the non-Desktop Constraints unchanged | lines 44–55 and 57–58 | **Identical** |
| 4 | Acceptance Criteria unchanged | lines 59–63 (within the 59–67 block compared) | **Identical** |
| 5 | Traceability section unchanged | lines 64–67 | **Identical** |
| 6 | Requirement ID set unchanged | full `REQ-\d{5}` extraction, HEAD vs working tree, symmetric difference | **No ID removed; no ID introduced outside an already-registered range** |
| 7 | Requirement ordering unchanged | implied by check 1 — the registry table is the ordering authority and is byte-identical | **Unchanged** |
| 8 | Scope wording unchanged | RCR-007 blob hash compared against `HEAD:` | **Identical** |
| 9 | Changed line inventory | `git diff -U0` hunk headers: `@@ -8 +8 @@`, `@@ -12 +12 @@`, `@@ -56 +56 @@`, `@@ -84,0 +85 @@` | **Exactly four locations** |
| 10 | Line count | 88 → **89** (one appended row) | **As expected** |

**On check 6, stated precisely:** eight identifiers — REQ-12202, REQ-12203, REQ-12204, REQ-12206, REQ-12207, REQ-12218, REQ-12219, REQ-12220 — now appear *by name* in the Catalog for the first time. **None is a new Requirement ID.** All eight lie inside `REQ-12201..12222`, the range the Normative Requirements table already registers (line 42, byte-identical) and RCR-007 already defines. What changed is that the evidence bullet classifies individual members of an already-registered range, which is exactly what Work Order §9 requires in place of a range-level claim, and the same pattern GOV-009 and GOV-010 already used for REQ-12201/12205/12208/12209/12210/12211/12212/12213/12214..12217/12221/12222. **No identifier outside REQ-12201..12222 was added, and no identifier was removed or renumbered.**

**This reconciliation registered evidence; it did not rewrite a requirement.**

## 10. Requirement-state reconciliation

Recorded in both registries at exactly these levels and no higher.

| Category | Requirements | Registered wording |
|---|---|---|
| **Implemented at source level** | REQ-12201, REQ-12202, REQ-12203, REQ-12204, REQ-12219, REQ-12220, REQ-12222 | `implemented at source level`, each test-guarded over every `desktop_app/` source. Explicitly **not** release verified, **not** binary verified, **not** end-to-end complete |
| **Partially advanced** | REQ-12206, REQ-12207 | Orchestration seam wired and injected; startup-level halt exists. **No pipeline run is triggered and no per-stage halt presentation exists** |
| **Partially advanced** | REQ-12213 | See the sub-state table below |
| **Preserved prohibition** | REQ-12218 | Preserved and test-guarded — **recorded as a prohibition, not as a product capability** |
| **Not implemented** | REQ-12205, REQ-12208, REQ-12212, REQ-12214, REQ-12215, REQ-12216, REQ-12217, REQ-12221, and REQ-12210's user-confirmation surface | Unchanged from the pre-ET-058 state; **none was promoted** |
| **Write-side only** | REQ-12209, REQ-12211 | Write-side mechanics in ET-055; no export interaction exists. **Not satisfied** |

### REQ-12213 sub-states, preserved explicitly

| Element | State |
|---|---|
| Resource Locator component | **Implemented** (`desktop_app/resource_locator.py`, ET-056) |
| `AnalysisService` integration | **Implemented** (ET-057) |
| Desktop Shell composition preserves the single resolution path | **Yes** — the Shell constructs `AnalysisService()` with no `config_dir`, builds no second `ResourceLocator`, and computes no `parents[N]`, working-directory, or executable-directory fallback |
| Component and integration tests | **Verified** |
| Frozen simulation seam | **Verified** — by controlled `sys.frozen` / `sys._MEIPASS` simulation |
| Frozen binary end-to-end | **Pending** — no `.spec`, no build, no binary; the simulation is **not** a binary end-to-end demonstration |
| **Overall** | **`Partially implemented`** |

### REQ-12201 correction

Both registries previously listed REQ-12201 among the requirements that "remain not implemented". That was correct before ET-058, when no GUI existed at all. At HEAD it is **false**: GUI code exists, it imports Tkinter and only Tkinter, `main_window.py` is the sole GUI-toolkit importer in the Repository, no prohibited toolkit appears anywhere in `desktop_app/`, and the ADR-0008 / RCR-001 closure is unchanged at exactly eight packages with `pyproject.toml` byte-identical. REQ-12201 is therefore recorded as **implemented at source level**, with no GUI capability, workflow, packaging, or release claim attached.

## 11. Matrix implementation evidence

Registered in the GOV-008 section's prose (line 403) and the REQ-12201..12222 row's Object(s) and Implementation cells (line 407):

- `desktop_app/shell/main_window.py`, `desktop_app/shell/composition.py`, `desktop_app/shell/__init__.py`, `desktop_app/__main__.py`, plus the ET-058 Work Order and Execution Record;
- **Tkinter-only Shell skeleton** — a minimal `MainWindow`: title plus one static placeholder label, no interactive control; the sole module in the Repository importing a GUI toolkit;
- **thin `python -m desktop_app` entry point** — only executable statement is a `__name__` guard raising `SystemExit(main())`; stable exit codes `0` clean run / `1` startup failure;
- **composition root** — one `build_services()` returning a frozen `ApplicationServices` pair;
- **`AnalysisService` / `ExportService` injection** — exactly one of each per startup, injected into the window by identity;
- **import inertness** — importing `desktop_app.shell`, `.composition`, `.main_window`, or `desktop_app.__main__` creates no Tk root, no widget and no service, resolves no resource, writes nothing, and does not execute `main()`;
- **no auto-analysis** — startup calls neither `analyze` nor `analyze_file`;
- **no auto-export** — startup calls no `export` and writes no file;
- **startup fail-closed seam** — enumerated `STARTUP_FAILURES`, no bare or `Exception` catch-all, non-zero code, the exception's own message on `stderr`, no event loop entered, no fallback configuration, an already-created root destroyed exactly once;
- the ADR-0012 D7 single-resolution-point sentence, retained and re-confirmed at HEAD;
- an explicit **"This is source-level implementation only"** statement, plus the counts corrected to six substantive production modules (three package `__init__.py` besides) and six Desktop test modules.

## 12. Matrix test evidence

Registered in the row's Test cell:

| Item | Registered value |
|---|---|
| `tests/test_desktop_app_shell.py` | **102 passed** from **37 test functions**, with the explicit qualification that most of that case count comes from **parametrized static guards** spanning every `desktop_app/` source, so 102 is **not** 102 independent behavioural proofs (IR-060 **O-9**) |
| `tests/test_desktop_app_shell_startup_errors.py` | **14 passed** from **14 test functions** |
| ET-058 focused total | **116 passed** |
| `tests/test_desktop_app_analysis_service.py` | **11 passed** — unchanged |
| `…_analysis_service_resource_resolution.py` | **16 passed** — unchanged |
| `tests/test_desktop_app_export_service.py` | **17 passed** — unchanged |
| `tests/test_desktop_app_resource_locator.py` | **42 passed, 1 skipped** — unchanged |
| Full regression | **451 passed, 1 skipped, 2 warnings** — 335 + 116, by addition only, no existing test's outcome changed and no existing test file modified |
| Skip | the single pre-existing `tests/test_desktop_app_resource_locator.py:212` symlink case, *symlink creation not permitted in this environment* — retained as **counted as skipped, never as passed** |
| Warnings | the same **2** pre-existing `jsonschema.RefResolver` deprecations from `tests/test_knowledge_repository_runtime.py:7` |
| Headless discipline | no test creates a real Tk root or enters a real event loop |
| Coverage boundary | `build_placeholder_content`'s two `ttk` statements are **not directly covered by the repository test suite**. IR-060's fake-`ttk` and real-toolkit verification is registered as **review evidence and explicitly not as test-suite coverage** |

## 13. Matrix review evidence

Registered in the row's Review and Status cells:

| Item | Registered role |
|---|---|
| ET-058 Work Order, ET-058 Execution Record | Governance artifacts of commit `fd03b4e8` |
| ET-058 commit | `fd03b4e8de5e2c6b46b94613a4c87abf78ef735a` |
| **IR-059** | **`Session-level supporting review`** — Approved with Observation, produced in the same session by the same agent that authored the Work Order and wrote the implementation and tests; **not organizationally independent, by its own disclosure**. It is **not** recorded as an independent review anywhere |
| **IR-060** | **`Organization-independent approval`** — Approved with Observation, no defect and no condition, commit `c051d9cf7553ca0efc155059b00cb8278e09b725`, which discharged ET-058 Work Order §21 and Definition of Done item 9 |
| **ET-058** | **`Closed at source level`** |
| ET-054 | Existing "no Independent Review — evidence boundary, not inferred as approved" statement **retained verbatim and not updated** |

## 14. Observation disposition (IR-060 O-1..O-14)

| ID | Disposition | Where recorded |
|---|---|---|
| **O-1** | **Discharged** — organization-independent review satisfied by IR-060 | Matrix Review and Status cells; §13 here |
| **O-11** | **Discharged** — registry staleness reconciled by GOV-011 | Both registries; this record |
| **O-9** | **Registered as an evidence limitation** — most of the 102 shell cases are parametrized static guards | Matrix Test cell; §12 here |
| **O-10** | **Registered as an evidence limitation and a release blocker** — startup fatal errors currently reach only `stderr`, so a windowed PyInstaller build, having no console, would show the fail-closed message to nobody. Carried as **RB-12** | Matrix Status cell (RB-12 named); §21 here |
| **O-12** | **Registered as a known, uncorrected historical inaccuracy** — the ET-058 Execution Record gives `main_window.py` as 125 lines; it is **124** (`git show --stat` reports `124 +`, and an independent line count agrees). **The ET-058 Execution Record was NOT edited.** Disclosed here only, in a new governance record, as the instruction requires. Immaterial: no control, count, requirement state, or decision depended on it | §14 here only — deliberately **not** written into the Matrix, which is not the place for a source-file line count |
| **O-2** | **Backlog / out of scope** — authorization provenance is structural. **No ET or GOV document was back-written to add provenance it never had** | §2 here names the same limitation for GOV-011 itself |
| **O-3** | **Backlog** for the next UI stage; the coverage boundary is registered per §12 | Matrix Test cell records the boundary; the fix is not attempted |
| **O-4** | **Backlog** — test hygiene (positional `GUI_STARTUP_ERRORS[0]`). **No test was edited** | This record |
| **O-5** | **Backlog / no action** — four factory seams on `main()`. **No production code was edited** | This record |
| **O-5a** | **Backlog** — static-guard scope narrower than ET-058 Work Order §15 T5's wording. **The ET-058 Execution Record was NOT edited to add this disclosure** | This record |
| **O-6** | **Backlog / no action** — `main()` co-located in `composition.py` | This record |
| **O-7** | **Backlog** — three near-tautological assertions. **No test was edited** | This record |
| **O-8** | **Backlog** — AST guards blind to dynamic import / dynamic attribute access | This record |
| **O-13** | **Backlog** — top-level `import tkinter` makes the Shell unimportable on a Tk-less build | This record |
| **O-14** | **No change required** — the pre-existing symlink skip is already correctly recorded as skipped | Matrix Test cell, retained unchanged |

Five observations touched this reconciliation (O-1, O-9, O-10, O-11, O-12). **The remaining nine are carried forward unclosed as backlog.** GOV-011 was not used to fix production code, tests, or any historical document.

## 15. Release-boundary preservation

Every item below is preserved, unweakened, in the reconciled registries:

| Item | Registered state |
|---|---|
| Complete user workflow | **Does not exist** |
| File selection workflow | **Does not exist** |
| Complete validation presentation | **Does not exist** |
| Complete error presentation | **Does not exist** — only a startup fatal-error seam |
| Report preview interaction | **Does not exist** |
| Export interaction UI | **Does not exist** |
| `.spec` file | **Does not exist** |
| Packaged executable / build / `dist/` | **Does not exist**; no packaging tool installed |
| Frozen binary end-to-end | **Pending** |
| SHA-256 checksum | **Does not exist** |
| Windows 11 smoke test | **Not performed** |
| Offline security review | **Not performed** |
| SBOM | **Does not exist** |
| Unsigned-binary / SmartScreen disclosure | **Does not exist** |
| v0.3.0 Release Gate | **Does not exist** |
| REQ-12214..REQ-12217 | **Not implemented** |
| **Release blocking** | **`Yes`** |

## 16. Validation results

Every command re-executed in this session with `.venv\Scripts\python.exe`; no count copied from any record.

| Check | Expected | **Observed** | Result |
|---|---|---|---|
| `tests/test_desktop_app_shell.py` | 102 passed | **102 passed** | Pass |
| `tests/test_desktop_app_shell_startup_errors.py` | 14 passed | **14 passed** | Pass |
| ET-058 focused total | 116 passed | **116 passed** | Pass |
| `tests/test_desktop_app_analysis_service.py` | 11 passed | **11 passed** | Pass — unchanged |
| `…_analysis_service_resource_resolution.py` | 16 passed | **16 passed** | Pass — unchanged |
| `tests/test_desktop_app_export_service.py` | 17 passed | **17 passed** | Pass — unchanged |
| `tests/test_desktop_app_resource_locator.py` | 42 passed, 1 skipped | **42 passed, 1 skipped** | Pass — unchanged |
| Full regression | 451 passed, 1 skipped | **451 passed, 1 skipped, 2 warnings** | Pass |
| Skip | the same single pre-existing skip | **1** — `tests/test_desktop_app_resource_locator.py:212`, *symlink creation not permitted in this environment* | Pass — no new skip |
| Warnings | the same 2 pre-existing | **2**, both `jsonschema.RefResolver` from `tests/test_knowledge_repository_runtime.py:7` | Pass — no new warning |
| `python -m pip check` | clean | **`No broken requirements found.`** | Pass |
| `git diff --check` | exit 0 | **exit 0** | Pass |
| `git diff --numstat` | only the two registries | **`4 3 spec/04-requirements-catalog.md`**, **`2 2 spec/governance/traceability-matrix.md`** | Pass |
| Product code / tests modified | none | **`git diff --name-only -- desktop_app tests`** → empty | Pass |
| Sealed documents | unchanged | ET-058 Work Order, ET-058 Execution Record, IR-059, IR-060, ADR-0012, RCR-007, `pyproject.toml` — **all blob-identical to HEAD** | Pass |

**No document number was altered to match a test result, and no test was altered to match a document.** The counts are what the suite produced.

## 17. Factually incorrect statements corrected

Five statements that HEAD had falsified. The superseded wording is preserved here, as the Matrix's reconciliation sentence promises, so the correction is auditable without reproducing a false claim in a live registry.

| # | Location | Superseded wording | Corrected to |
|---|---|---|---|
| 1 | Matrix GOV-008 prose | "`desktop_app/` exists with three modules and four test modules, the fourth being `tests/test_desktop_app_analysis_service_resource_resolution.py`, added by ET-057 for the Resource Locator integration seam." | Six substantive production modules, enumerated, plus three package `__init__.py` files; **six** Desktop test modules, the fifth and sixth named and attributed to ET-058 |
| 2 | Matrix GOV-008 prose | "No GUI, Desktop Shell, `main.py`, PyInstaller `.spec` file, build, or binary exists, and no packaging tool has been installed." | A Desktop Shell skeleton, a `MainWindow`, a composition root, and a working `python -m desktop_app` entry point now exist at source level, and Tkinter is the source-level verified toolkit. **The still-true half is retained**: no `.spec`, no build, no `dist/`, no binary, no packaging tool installed |
| 3 | Matrix row, Implementation cell | "GUI, Desktop Shell, packaging, and release work not started" | Shell skeleton, entry point, and composition root implemented at source level, with the ET-058 properties enumerated; **packaging and release work not started** retained; no complete workflow, file selection, validation presentation, error presentation, preview, or export interaction exists |
| 4 | Matrix row, Test cell | "full regression 335 passed, 1 skipped, 2 pre-existing `jsonschema.RefResolver` deprecation warnings" | **451 passed, 1 skipped, 2 pre-existing warnings**, with the 335 + 116 arithmetic and "by addition only" stated |
| 5 | Catalog constraint bullet **and** Matrix row Status cell | "REQ-12210's user-confirmation surface, REQ-12201, REQ-12205, REQ-12208, REQ-12212, REQ-12214..12217, REQ-12221, and REQ-12222 remain **not implemented**" | REQ-12201 and REQ-12222 removed from that list and recorded as **implemented at source level**; the remainder retained verbatim in substance and **not** promoted |

`git grep` over the two registries after reconciliation returns **no hit** for any of the five superseded formulations.

## 18. Stale evidence reconciled

| # | Stale item | Reconciled to |
|---|---|---|
| 1 | Catalog "As of commit `eece362…` (ET-057)" anchor | Re-anchored to ET-058 `fd03b4e8…`, with IR-059 and IR-060 named and the ET-057 anchor retained as the state it builds on |
| 2 | Catalog clause (a) — three components only | Extended with the Shell skeleton, entry point, and composition root, plus the Tkinter boundary and the unchanged eight-package closure |
| 3 | Catalog clause (b) — four test modules, five reviews | Extended with both ET-058 modules, their counts, the 116 focused total, and IR-059 / IR-060 |
| 4 | Catalog clause (c) — silent on the Shell | Extended to state that the Shell **preserves** the single resolution path |
| 5 | Catalog "beyond the separately authorized ET-054/ET-055/ET-056/ET-057 work already committed" | Extended to include **ET-058**, so the enumerated exception list matches the committed set |
| 6 | Catalog metadata version and date | 1.12.0 → **1.13.0**; 2026-07-29 → **2026-07-30** |
| 7 | Matrix Object(s) cell | Four ET-058 production files, plus the ET-058 Work Order and Execution Record, added |
| 8 | Matrix Review cell | IR-059 and IR-060 added with their roles distinguished |
| 9 | Matrix Specification/authority cell | **DOC-004 v1.13.0** and **GOV-011** added |
| 10 | Matrix Status cell | Shell/entry-point/composition-root source-level states, ET-058 closure, the per-requirement classification, and RB-12 added; frozen pending, REQ-12213 partial, and Release blocking Yes all retained |

## 19. Pre-existing hygiene intentionally untouched

| ID | Item | State |
|---|---|---|
| **H-1** | Catalog revision history: the 1.9.0 row is ordered before 1.7.0 | **Untouched.** Lines 68–84 byte-identical. A separate, separately authorized hygiene item |
| **H-2** | Matrix metadata `Version 1.0.0` against a latest revision row of `2.8.0` (IR-058 **O-4**) — now stale by a further governance item | **Untouched.** The Matrix metadata block was not edited and no Matrix revision row was appended, following the GOV-009 and GOV-010 convention exactly |
| **H-3** | Mojibake / encoding artifacts in both documents' headings and several status cells | **Untouched** |
| **H-4** | Unrelated historical inconsistencies elsewhere in the Matrix; the ET-054 evidence boundary; all non-Desktop governance sections | **Untouched.** Only Matrix lines 403 and 407 changed |

Each is named rather than fixed. Repairing any of them here would have been the scope drift Work Order §25 **S-11** makes a stop condition.

## 20. Deviations

**Four, each disclosed at the point it occurs and cross-referenced here.** This record does not declare "None" while describing departures elsewhere.

| # | Deviation | Disclosure |
|---|---|---|
| **D-1** | **IR-061's filename differs from Work Order §15.** The Work Order authorized `tasks/IR-061-gov-011-post-et-058-requirements-and-traceability-reconciliation-review.md`; the external authorizing instruction's Phase D and Phase K both specify the shorter `tasks/IR-061-gov-011-post-et-058-reconciliation-review.md`. The authorizing instruction is the execution authority, so its path was used. Same identifier, same document, same role — only the slug is shorter | §6, §K |
| **D-2** | **REQ-12222 is recorded as "implemented at source level", not as "preserved prohibition, source-level verified".** Work Order §9 **R-2** preferred the latter and required any different conclusion to be disclosed rather than silently applied; the authorizing instruction's Phase E4 lists REQ-12222 among the *Directly Implemented at Source Level* set with the mandated qualifier `Implemented at source level`. The instruction was followed. The two formulations are substantively identical — no `webbrowser`, `subprocess`, or `os.startfile` launch exists in any owned code path, and the absence is test-guarded over every `desktop_app/` source — and no user-facing capability is claimed either way. REQ-12218 remains recorded as a **preserved prohibition**, per both documents | §10 |
| **D-3** | **The Matrix reconciliation sentence was rewritten mid-execution.** Its first form quoted all five superseded statements verbatim, which left `git grep` hits for "three modules and four test modules", "no GUI, Desktop Shell", "335 passed", and "REQ-12201 not implemented" inside a live registry. Following the GOV-010 precedent — where the registries themselves returned no hit and retired wording survived only in `tasks/` records — the sentence now *describes* the five corrections and points to this Execution Record, which holds the verbatim superseded wording at §17. Both registries now return no hit for any of the five | §17 |
| **D-4** | **Two of the four pre-existing Desktop test modules were not read line by line.** `tests/test_desktop_app_export_service.py` (287 lines) and `tests/test_desktop_app_resource_locator.py` (470 lines) were verified by blob identity against HEAD, by re-execution (17 passed; 42 passed + 1 skipped), and by targeted inspection of their `parametrize` sites and the skip site at `:212`, rather than by full reading. Both are byte-identical to the state IR-049/IR-050/IR-051/IR-055/IR-056 reviewed, neither is an object of this reconciliation, and every figure registered about them was re-executed. Stated as an evidence boundary rather than presented as a full read | §5 |

None of the four widened scope, weakened a control, touched a forbidden file, or promoted any requirement state.

## 21. Release blockers

GOV-011 discharges **none**. It is a documentation reconciliation and cannot advance a release.

| ID | State after GOV-011 |
|---|---|
| **RB-1** — frozen binary end-to-end unproven | **Standing** |
| **RB-2** — no Desktop Shell, GUI, or entry point | **Advanced at source level only, not discharged.** Registered as such in both registries |
| **RB-3** — no PyInstaller `.spec`, build, `dist/`, or binary | **Standing** — `git ls-files` confirms empty |
| **RB-4** — no published SHA-256 checksum | **Standing** |
| **RB-5** — no Windows 11 smoke test | **Standing** |
| **RB-6** — no offline security review | **Standing** |
| **RB-7** — no SBOM | **Standing** |
| **RB-8** — no unsigned-binary / SmartScreen disclosure | **Standing** |
| **RB-9** — no v0.3.0 Release Gate | **Standing** |
| **RB-10** — REQ-12214..REQ-12217 not implemented | **Standing** |
| **RB-11** — no push, tag, or Release authorization | **Standing.** `main` is ahead 14 / behind 0 after this commit; `origin/main` remains at `v0.2.0` (`e8e906e`) |
| **RB-12** — no GUI-visible fatal-error surface (IR-060 **O-10**) | **Standing.** Registered in the Matrix Status cell |

**Desktop v0.3.0 remains not release-ready.**

## 22. Final status

```
Complete — independent review pending
```

GOV-011 is **not Closed**. All authorized reconciliation is executed inside the §15 file boundary of the Work Order; the two registries agree with HEAD; the normative requirement text, Acceptance Criteria, and Requirement ID registry are byte-identical; the full suite is 451 passed / 1 skipped / 2 warnings with no existing test's outcome changed. Work Order Definition of Done item 9 — a review stating its independence truthfully — is satisfied only at **session level** (§20 D-1; IR-061 is produced in the same session by the same agent that authored the Work Order and performed this execution). **Closure requires `IR-062`, an organization-independent review by a separate party, which is not authorized here.**

**No push, no tag, no GitHub Release. No amend, squash, or rebase of any existing commit. `wheelhouse/` untouched. ET-059 not authorized, not scoped, not derived, and not started.**

## Traceability

GOV-011 (this record); GOV-011 Work Order (**Proposed — not authorized for execution**, unedited, 350 lines); IR-061 (**session-level** review); IR-062 (required for organization-independent closure — **not authorized here**); trigger IR-060 **O-11**; ET-058 (**Closed at source level**, commit `fd03b4e8de5e2c6b46b94613a4c87abf78ef735a`) with its Work Order and Execution Record, both **sealed and unedited**; IR-059 (**session-level supporting review**, sealed); IR-060 (**organization-independent approval**, commit `c051d9cf7553ca0efc155059b00cb8278e09b725`, sealed); ADR-0012 (**Accepted**, unmodified) **D1/D2/D3/D6/D7/D8/D9/D10/D11** and Phase K item 3; RCR-007 (**Approved**, unmodified) REQ-12201..12222 — normative text byte-identical; DOC-004 **v1.12.0 → v1.13.0** (Catalog, reconciled); `spec/governance/traceability-matrix.md` (GOV-001, reconciled — GOV-008 section only, metadata and revision history untouched); GOV-008 (Complete, IR-048); GOV-009 (Closed, IR-052/IR-053/IR-054); GOV-010 (**Closed**, IR-057 session-level, IR-058 organization-independent) — the precedent this repeats; ET-054 (**evidence boundary**, statement retained verbatim); ET-055 (`936a61d`, IR-049); ET-056 (`e524ece`, IR-050, IR-051); ET-057 (**Closed**, `eece362`, IR-055, IR-056); IR-056 **O-4**/**O-5**; IR-058 **O-1**/**O-2**/**O-4** and **RB-1..RB-11**; IR-060 **O-1..O-14** and **RB-12**; ET-059 (**not authorized, not scoped, not derived, not prepared, not started**); EDS-ET-001, EDS-LC-001, EDS-TRACE-001, EDS-RUNTIME-001, EDS-IR-001.
