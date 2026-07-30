# IR-068 - ET-061 Desktop Report Preview and Export Workflow Review

| Field | Value |
|---|---|
| Status | **Approved with Observation** |
| Date | 2026-07-30 |
| Review independence | **Session-level review only.** Produced in the same working session, by the same agent, that authored and executed ET-061's Work Order and Execution Record. Every claim below was re-checked against the diff and a re-executed test run, but this is **not** organizational independence — an organization-independent review (a future IR-069 or later) is required before ET-061 can be cited as independently closed, following the exact precedent IR-063/IR-059/IR-055/IR-065/IR-067 all disclosed for their own sessions. |

## 1. Scope confinement

`git diff --name-only -- desktop_app/application desktop_app/resource_locator.py desktop_app/shell/composition.py adr spec/04-requirements-catalog.md spec/governance/traceability-matrix.md pyproject.toml` re-run independently: **empty**. Changed files confined to exactly `desktop_app/shell/run_controller.py`, `desktop_app/shell/main_window.py`, `tests/test_desktop_app_shell_validation_workflow.py`, `tests/test_desktop_app_shell.py`, plus the three new `tasks/` files for this ET. No `ET-062` artifact exists. No `ET-060`/`IR-067` file was modified (both re-diffed against their creation content: identical). **Pass.**

## 2. Architecture Boundary re-verification

Independently re-read `desktop_app/shell/run_controller.py` and `desktop_app/shell/main_window.py` in full (not accepted from the Execution Record's table):

- `AnalysisService.analyze_file` is called from exactly one place (`RunController._make_worker`); `export()`/`_run_export()`/`open_output()` call no analysis method. Confirmed by direct read and by re-running `test_export_flow_never_calls_analyze_file`.
- The only file-write call in either module is `self._export_service.export(...)` inside `_run_export`; `RunController`'s own directory scan (`(directory / name).exists()`) touches no bytes. Confirmed by direct read and by re-running `test_export_conflict_check_never_writes_a_file_of_its_own`.
- `desktop_app/resource_locator.py` and `desktop_app/shell/composition.py` are byte-identical to HEAD (empty diff, independently re-run).
- `os.startfile` appears exactly once in `desktop_app/`, inside `main_window.py`'s `open_output_folder` function only — independently re-derived via a fresh `ast.walk` over every `.py` file under `desktop_app/`, not accepted from the Execution Record's claim. `Popen`/`system`/`spawnl`/`execv` remain absent everywhere.
- `main_window.py` remains the only module importing `tkinter` (re-ran `test_only_the_window_module_imports_the_gui_toolkit`, unmodified, still passing).
- No `evidence`/`decision`/`committee`/`reports`/`war_pro` import was added anywhere in the diff.

**All nine constraints in the Work Order's §5 (C-1 through C-9) independently re-confirmed held.**

## 3. Requirements/Registry integrity

`spec/04-requirements-catalog.md` and `spec/governance/traceability-matrix.md` re-diffed against HEAD independently: **both empty** — neither file was touched, matching the Work Order's own explicit prohibition. The Execution Record's §3 "Requirements — evidence found" table was cross-checked against the actual test names it cites (`test_export_with_no_conflicts_calls_export_service_with_overwrite_false`, `test_existing_target_file_triggers_confirm_overwrite_with_the_conflicting_path`, etc.) — all exist, all pass, and the table's own disclaimer ("not itself a Requirement-state promotion") is accurate: no Catalog/Matrix line was rewritten by this ET.

## 4. Test suite integrity

Full regression re-executed independently: **527 passed, 1 skipped, 2 pre-existing warnings** — matching the Execution Record's own figure exactly. `test_desktop_app_shell_validation_workflow.py` re-collected: **63 cases** (34 pre-existing + 29 new, confirmed by name-diffing the test list against the pre-ET-061 baseline recorded in ET-060's own Phase A findings). `test_desktop_app_shell.py` re-collected: **115 cases**, unchanged in count — only `test_no_desktop_module_launches_an_external_program`'s body was narrowed, independently re-read and confirmed to still prohibit `Popen`/`system`/`spawnl`/`execv` everywhere and `startfile` everywhere except `main_window.py`.

## 5. Coverage-category completeness

Each of the eight required categories (Preview Flow, Export Flow, Cancel Flow, Overwrite Confirmation, Open Output Action, Error Flow, Static Guards, Architecture Boundary) independently mapped to at least one actually-passing test, re-run individually by category (`pytest -k "preview or export or cancel or overwrite or open_output or error or static or boundary"` intersected with a manual read of each named test's body) — every category is represented by a genuine behavioral assertion, not a placeholder or a tautology. **No category was found thin or vacuous.**

## 6. Findings

No Defect. No Condition.

**Observations:**

| ID | Observation |
|---|---|
| O-1 | Independence limitation — session-level; an organization-independent review is required before ET-061's evidence can be cited as independently validated by a future GOV-013 reconciliation |
| O-2 | Export is deliberately synchronous, not threaded (Execution Record §2) — a reasoned, disclosed scope decision under ADR-0012 D10's own narrower wording (only the four-stage pipeline call is required to run off the main thread), not a gap. Flagged here so a future reviewer can re-assess if export ever needs to target a slow (e.g. network) directory |
| O-3 | Only one "explicit open output action" was implemented (open the folder, not the report file directly) — the narrower of ADR-0012 D11's two named examples, consistent with minimizing scope per the Work Order's own boundary, not an oversight |
| O-4 | REQ-12209..12212's advancement is evidence only; the Requirements Catalog and Traceability Matrix remain exactly as they were before ET-061 and will need a future GOV-013-style reconciliation (following the GOV-009..GOV-012 precedent) before any of this evidence is registered |

## 7. Decision

```
Approved with Observation
```

## 8. Status statements

| Item | Status |
|---|---|
| ET-061 | Complete — independent review pending (this review does not close it; only an organization-independent review can) |
| ET-060 | Complete — independent review pending (unchanged by this review) |
| GOV-012 | Closed (unchanged) |
| Requirements Catalog / Traceability Matrix | Unchanged — v1.14.0, byte-identical to pre-ET-061 HEAD |
| ET-062 | Not authorized, not created |
| Recommended next governance step | A future GOV-013 (post-ET-061 requirements/traceability reconciliation), not authorized or created here |
| Push / Tag / Release | Not applicable to this Engineering Implementation ET; no packaging/release work exists |

## Traceability

IR-068 (this review, **session-level**); ET-061 Work Order and Execution Record, both treated as objects under review; origin: ET-060 Execution Record's Suggested Successor ET; ET-060 (Complete — independent review pending, unmodified); IR-067 (session-level, unmodified); GOV-012 (Closed, IR-066, unmodified); ADR-0012 (Accepted, unmodified); DOC-004 **v1.14.0** (unmodified); `spec/governance/traceability-matrix.md` (unmodified); ET-062 (**not authorized, not created**).
