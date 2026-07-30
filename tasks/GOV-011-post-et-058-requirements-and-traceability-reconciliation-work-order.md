# GOV-011 - Post-ET-058 Requirements and Traceability Reconciliation (Work Order)

## 1. Identifier and status

| Field | Value |
|---|---|
| Status | **Proposed — not authorized for execution.** This document confers no execution authority on itself. No Catalog edit, Matrix edit, Execution Record, or review has been created by it, and none may be created until a separate, explicit authorization instruction is issued |
| Date | 2026-07-30 |
| Identifier | **GOV-011** |
| Identifier basis | `GOV-001`..`GOV-010` are all claimed (`git grep -oh "GOV-[0-9][0-9][0-9]" -- tasks spec adr` returns exactly that set). `GOV-011` returns **no hit anywhere in the tree**. No post-ET-058 reconciliation Work Order exists |
| Governing process | `spec/governance/requirement-change-process.md` (GOV-003); EDS-001 (`EDS-TRACE-001`, `EDS-ET-001`, `EDS-IR-001`, `EDS-LC-001`) |
| Trigger | IR-060 **O-11** (registry staleness after ET-058), raised by the organization-independent closure review of ET-058 |
| Precedent | ET-054/055/056 → GOV-009 (IR-052/053/054); ET-057 → GOV-010 (IR-057 session-level, IR-058 organization-independent). **This is the third repetition of the same structural pattern, deliberately repeated rather than pre-empted, because an executing role must not edit the registry that judges it** |
| Baseline at authoring | Root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `c051d9cf7553ca0efc155059b00cb8278e09b725`; Parent `fd03b4e8de5e2c6b46b94613a4c87abf78ef735a`; Subject `docs(ir-060): close et-058 independent review`; `git status --short` = `?? wheelhouse/` plus this untracked Work Order; `v0.2.0^{}` = `origin/main` = `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; ahead 13 / behind 0; no tag at HEAD |
| Next review identifiers | **IR-061** (session-level) and **IR-062** (organization-independent) — both return no hit anywhere in the tree |
| Open governance work | None blocking. GOV-008 Complete (IR-048); GOV-009 Closed (IR-054); GOV-010 Closed (IR-057 session-level, IR-058 organization-independent). No governance item is open that this work would collide with |

## 2. Objective

Bring the two authoritative governance registries — the Requirements Catalog (`spec/04-requirements-catalog.md`, DOC-004 v1.12.0) and the Traceability Matrix (`spec/governance/traceability-matrix.md`, GOV-001) — back into agreement with HEAD after ET-058, and record the disposition of IR-060's observations.

**This is a registry reconciliation and nothing else.** It implements no capability, closes no requirement, completes no Desktop workflow, authorizes no packaging or release, and confers nothing on any later ET. Its entire product is: statements that HEAD has falsified are corrected, evidence that exists at HEAD is registered, and everything still genuinely incomplete stays recorded as incomplete.

## 3. Trigger and evidence boundary

| Item | Value |
|---|---|
| Triggering finding | IR-060 **O-11**: "DOC-004 v1.12.0 and the Traceability Matrix … do not record `desktop_app/shell/`, `desktop_app/__main__.py`, or the two new test modules. The registries are stale with respect to the tree" |
| Implementation under reconciliation | **ET-058**, commit `fd03b4e8de5e2c6b46b94613a4c87abf78ef735a`, subject `feat(desktop): add shell skeleton and application entry point` |
| Session-level supporting review | **IR-059** (`tasks/IR-059-…-review.md`), committed inside the ET-058 commit; **session-level only, not organizationally independent, by its own disclosure** |
| Organization-independent approval | **IR-060** (`tasks/IR-060-…-review.md`), commit `c051d9cf7553ca0efc155059b00cb8278e09b725`, subject `docs(ir-060): close et-058 independent review`. Decision **Approved with Observation**, no Defect, no Condition |
| ET-058 formal status | **Closed** at source level, by IR-060 |
| Evidence boundary | Every fact written into any record produced under this Work Order **SHALL** be re-derived, in the executing session, from the Repository at HEAD, the commit objects, and re-executed validation. **No count, hash, path, status, or requirement state may be copied from this Work Order, from IR-060, from IR-059, or from the ET-058 Execution Record.** Those four documents are inputs to be verified, not sources of truth |

## 4. Authorization boundary

This Work Order authorizes **no** implementation. Specifically it does not authorize, prepare, scope, derive, or imply:

- any change to product code, tests, `pyproject.toml`, or any dependency;
- any GUI, Shell, validation-presentation, preview, or export-interaction work;
- any packaging, `.spec` file, build, `dist/`, binary, checksum, smoke test, security review, SBOM, or unsigned-binary disclosure;
- any new ADR or RCR, or any amendment to ADR-0012 (**Accepted**) or RCR-007 (**Approved**);
- any normative requirement text, identifier, numbering, scope, or acceptance-semantic change;
- any edit to a committed ET, IR, or GOV document;
- **ET-059 or any later ET** (§24);
- any push, tag, or GitHub Release (§23);
- any `wheelhouse/` entry, read, hash, stage, or commit.

**No new architecture decision is required.** ADR-0012 **D3** already decided Tkinter; ET-058 executed an already-Accepted decision within an already-Approved requirement baseline. This work records what was executed; it decides nothing.

## 5. Authoritative sources

The executing role SHALL read each of the following in full, from disk at HEAD, before writing any reconciliation text:

| # | Source | Role |
|---|---|---|
| 1 | `adr/ADR-0012-windows-desktop-mvp-architecture.md` (**Accepted**) | Architecture authority — **read-only** |
| 2 | `tasks/RCR-007-windows-desktop-mvp-authorization.md` (**Approved**) | Normative requirement text for REQ-12201..12222 — **read-only, authoritative over any registry summary** |
| 3 | `spec/04-requirements-catalog.md` (DOC-004 **v1.12.0**) | Object under reconciliation |
| 4 | `spec/governance/traceability-matrix.md` (GOV-001) | Object under reconciliation |
| 5 | `tasks/ET-058-…-work-order.md` | Object under review, not a source of truth |
| 6 | `tasks/ET-058-…-execution-record.md` | Object under review, not a source of truth |
| 7 | `tasks/IR-059-…-review.md` | Session-level supporting evidence only |
| 8 | `tasks/IR-060-…-review.md` | Organization-independent approval; the trigger |
| 9 | ET-058 commit object `fd03b4e8…` and IR-060 commit object `c051d9cf…` | Primary evidence |
| 10 | `desktop_app/__main__.py`, `desktop_app/shell/__init__.py`, `desktop_app/shell/composition.py`, `desktop_app/shell/main_window.py` | Implementation evidence |
| 11 | `desktop_app/resource_locator.py`, `desktop_app/application/analysis_service.py`, `desktop_app/application/export_service.py` | Pre-existing implementation — must be confirmed **unchanged** |
| 12 | `tests/test_desktop_app_shell.py`, `tests/test_desktop_app_shell_startup_errors.py` | New test evidence |
| 13 | The four pre-existing `tests/test_desktop_app_*` modules | Must be confirmed **unchanged** |

Where a registry summary and RCR-007's normative text disagree, **RCR-007 wins and the registry is corrected** — never the reverse.

## 6. Catalog changes allowed

Confined to `spec/04-requirements-catalog.md`. **Exactly these, and nothing else:**

| # | Allowed change |
|---|---|
| C-1 | `Version` **1.12.0 → 1.13.0** (single minor increment, matching the GOV-009 1.11.0 and GOV-010 1.12.0 precedent) |
| C-2 | `Last updated` → the executing session's actual date. It **SHALL** match the reconciliation commit's date; no backdating |
| C-3 | **Exactly one appended** revision-history row for 1.13.0. No existing row may be edited, reordered, renumbered, or removed |
| C-4 | Update the REQ-12201..12222 constraint bullet's "As of commit" anchor from ET-057 `eece362…` to **ET-058 `fd03b4e8…`**, adding IR-059 (session-level) and IR-060 (organization-independent, `c051d9cf…`) as its review anchors |
| C-5 | Extend clause **(a)** to record the Desktop Shell skeleton, the application entry point, and the dependency composition root as **implemented at source level**, naming `desktop_app/shell/__init__.py`, `desktop_app/shell/composition.py`, `desktop_app/shell/main_window.py`, and `desktop_app/__main__.py` |
| C-6 | Extend clause **(b)** to record the two new test modules and their counts, and to add IR-059 and IR-060 to the review list |
| C-7 | Add a statement that **Tkinter is the source-level verified GUI toolkit** and that the ADR-0008 / RCR-001 eight-package dependency closure is **unchanged** |
| C-8 | Correct the requirement-state sentence so that **REQ-12201** is no longer listed as "not implemented" (§9 R-1), and so that **REQ-12222**'s state is stated at exactly the level §9 R-2 permits |
| C-9 | Extend the "authorizes no GUI code … beyond the separately authorized ET-054/ET-055/ET-056/ET-057 work already committed" clause to include **ET-058**, so the enumerated exception list matches the committed set |
| C-10 | Leave clause **(c)** (consumer integration discharged) and clause **(d)** (frozen runtime end-to-end **not completed**) substantively as they are; (d) **SHALL** remain not completed |

**Forbidden inside the Catalog:** any change to the Normative Requirements table; any requirement ID addition, removal, or renumbering; any rewording of a requirement's meaning; a full revision-history rewrite or re-ordering; a fix to the pre-existing 1.9.0 revision-row mis-ordering (§8 H-1); a fix to the document's pre-existing heading encoding artifacts (§8 H-3).

## 7. Matrix changes allowed

Confined to `spec/governance/traceability-matrix.md`, and to the **GOV-008 section only** (its prose paragraph and the single REQ-12201..12222 row). **Exactly these:**

| # | Allowed change |
|---|---|
| M-1 | Correct the prose "**`desktop_app/` exists with three modules and four test modules**" to the state at HEAD: **six substantive production modules** (`resource_locator.py`, `application/analysis_service.py`, `application/export_service.py`, `shell/composition.py`, `shell/main_window.py`, `__main__.py`) plus three package `__init__.py` files, and **six** Desktop test modules. The executing role SHALL re-derive these counts from `git ls-files desktop_app` and `git ls-files "tests/test_desktop_app*"`, not from this Work Order |
| M-2 | Correct the prose "**No GUI, Desktop Shell, `main.py`, PyInstaller `.spec` file, build, or binary exists**". A GUI and a Desktop Shell now exist at skeleton level and `python -m desktop_app` is a working entry point. The replacement text SHALL keep, unchanged in substance, the still-true half: **no `.spec` file, no build, no `dist/`, no binary, and no packaging tool installed** |
| M-3 | Add ET-058 to the prose list of separately authorized and committed implementation work, with commit `fd03b4e8…`, and record that GOV-011 is the reconciliation raised by IR-060 O-11 |
| M-4 | **Object(s)** cell: add the four ET-058 production files, the ET-058 Work Order, and the ET-058 Execution Record |
| M-5 | **Implementation** cell: correct "**GUI, Desktop Shell, packaging, and release work not started**". Record the Shell skeleton, entry point, and composition root as implemented at source level; keep **packaging and release work not started**; keep the ADR-0012 D7 single-resolution-point sentence, which HEAD still confirms; keep frozen runtime end-to-end **pending** |
| M-6 | **Test** cell: add the two ET-058 modules with their counts and update the full-regression figure from **335 passed, 1 skipped** to the re-executed figure. Per §11 the 102-case figure SHALL be qualified as including parametrized static guards |
| M-7 | **Review** cell: add **IR-059** (marked session-level supporting review, not organizationally independent) and **IR-060** (marked organization-independent approval, Approved with Observation, no defect, no condition, commit `c051d9cf…`). The existing "ET-054 has no Independent Review — evidence boundary" statement SHALL be retained verbatim |
| M-8 | **Status** cell: add Desktop Shell skeleton / entry point / composition root **implemented at source level** and ET-058 **Closed**; retain the range-row guard sentence with REQ-12201 corrected per §9 R-1; retain **frozen binary end-to-end pending**, **overall REQ-12213 partially implemented**, and **Release blocking: Yes** |
| M-9 | **Specification / decision authority** cell: add **DOC-004 v1.13.0** and **GOV-011** alongside the existing citations |

**Forbidden inside the Matrix:** any redesign, re-sectioning, or column change; any edit to a section other than GOV-008; any edit to the metadata block (its `Version 1.0.0` is pre-existing hygiene — §8 H-2); any append to the Matrix revision history (GOV-009 and GOV-010 both appended none — that convention is preserved); any fix to pre-existing encoding artifacts (§8 H-3).

## 8. Normative integrity controls

| # | Control |
|---|---|
| N-1 | RCR-007's Normative Requirements table is **read-only**. `git diff` SHALL show no line of it |
| N-2 | The Catalog's Normative Requirements table is **read-only**. `git diff` SHALL show no line of it |
| N-3 | No requirement is added, withdrawn, renumbered, re-scoped, reworded, promoted, or retired. Only **registered state and evidence** change |
| N-4 | ADR-0012 remains **Accepted** and unmodified; RCR-007 remains **Approved** and unmodified |
| N-5 | No committed ET, IR, or GOV document is edited. **The ET-058 Work Order, ET-058 Execution Record, IR-059, and IR-060 are sealed** |
| N-6 | No backdated or retrospective artifact is created |
| N-7 | Pre-existing hygiene stays untouched, named rather than fixed: **H-1** the Catalog's revision-history 1.9.0 row ordered before 1.7.0; **H-2** the Matrix's metadata `Version 1.0.0` against a latest revision row of `2.8.0` (IR-058 **O-4**, now stale by a further governance item); **H-3** mojibake/encoding artifacts in both documents' headings and several status cells. Each is a separate, separately authorized hygiene item and **SHALL NOT** be repaired here |

## 9. Requirement-state constraints

| # | Constraint |
|---|---|
| R-1 | **REQ-12201 SHALL be corrected from "not implemented".** ET-058 created GUI code that uses Tkinter and only Tkinter, test-guarded over every `desktop_app` source, with the eight-package closure unchanged. Both registries currently list REQ-12201 as "not implemented", which HEAD falsifies. It SHALL be recorded at **source level only** — the toolkit decision is implemented and verified; **no** complete GUI capability, workflow, packaging, or release is thereby claimed |
| R-2 | **REQ-12222** SHALL be recorded as a **preserved prohibition, source-level verified**: the Shell contains no `webbrowser`, `subprocess`, `os.startfile`, or equivalent launch at all, guarded by test over every `desktop_app` source. It SHALL NOT be recorded as a satisfied user-facing capability. If the executing role concludes "not implemented" remains the more accurate wording, that conclusion SHALL be stated and justified as a disclosed deviation rather than silently applied |
| R-3 | **REQ-12206** and **REQ-12207** SHALL be recorded as **partially advanced** — the orchestration seam is wired and injected and a startup-level halt exists; no pipeline run is triggered and per-stage halt presentation does not exist |
| R-4 | **REQ-12213** SHALL remain exactly `Partially implemented`. Frozen binary end-to-end remains **Pending** |
| R-5 | **REQ-12205, REQ-12208, REQ-12209, REQ-12210, REQ-12211, REQ-12212, REQ-12221** SHALL remain **not satisfied / not implemented** |
| R-6 | **REQ-12214, REQ-12215, REQ-12216, REQ-12217** SHALL remain **Not implemented** and SHALL NOT be advanced |
| R-7 | **REQ-12218** SHALL remain a **preserved prohibition** |
| R-8 | **REQ-12202, REQ-12203, REQ-12204, REQ-12219, REQ-12220** SHALL be recorded as **directly implemented and test-guarded at source level** |
| R-9 | No range-level claim for REQ-12201..12222 may be made from a single row or bullet. The range-row guard sentence SHALL be retained and kept accurate |
| R-10 | No record may describe a `sys.frozen` / `sys._MEIPASS` simulation as a frozen **binary** end-to-end demonstration |
| R-11 | No record may state or imply that REQ-12201..12222 is complete, that any requirement is satisfied/verified/closed beyond the above, or that Desktop v0.3.0 is release-ready |

## 10. ET-058 evidence registration

The following SHALL be registered, each re-verified against the commit object:

| # | Evidence |
|---|---|
| E-1 | ET-058 implementation commit `fd03b4e8de5e2c6b46b94613a4c87abf78ef735a`, parent `756b6d16…`, **nine added paths, all `A`, 2402 insertions, 0 deletions** |
| E-2 | `desktop_app/shell/__init__.py`, `desktop_app/shell/composition.py`, `desktop_app/shell/main_window.py`, `desktop_app/__main__.py` |
| E-3 | ET-058 Work Order and ET-058 Execution Record as governance artifacts of that commit |
| E-4 | **Desktop Shell skeleton** — a minimal Tkinter window: title, one static placeholder, no interactive control |
| E-5 | **Application entry point** — `python -m desktop_app`; a thin `__main__.py` whose only executable statement is a `__name__` guard raising `SystemExit(main())`; stable exit codes `0` success / `1` startup failure, verified at process level by IR-060 |
| E-6 | **Dependency composition root** — one `build_services()` returning a frozen `ApplicationServices` pair; exactly one `AnalysisService` and one `ExportService` per startup, injected by identity |
| E-7 | **Tkinter source-level verification** — `main_window.py` is the only module in the Repository importing a GUI toolkit; no prohibited toolkit anywhere; **`pyproject.toml` unchanged at exactly eight packages** |
| E-8 | **Import inertness** — importing `desktop_app.shell`, `.composition`, `.main_window`, and `desktop_app.__main__` creates no root, no widget, no service, resolves no resource, writes nothing, and does not run `main()` |
| E-9 | **Startup fail-closed seam** — enumerated `STARTUP_FAILURES`, no catch-all; failure yields a non-zero code, no window, no event loop, no fallback config, the exception's own message on `stderr`, and exactly one `root.destroy()` where a root existed |
| E-10 | **No second resource resolver** — no `ResourceLocator` construction, no `parents[N]`, no CWD or executable-directory guess in Shell code; the Locator's sanctioned single point at `desktop_app/resource_locator.py:69` is unchanged |
| E-11 | **Three pre-existing Desktop production modules and all pre-existing test files byte-identical** across the ET-058 commit |

Registration is at **source level**. Nothing in E-1..E-11 may be recorded as a completed user workflow or as release progress.

## 11. Test evidence registration

Every figure SHALL come from a run re-executed in the executing session with `.venv\Scripts\python.exe`.

| # | Evidence |
|---|---|
| T-1 | `tests/test_desktop_app_shell.py` — **102 cases** (37 test functions). Registered **with the qualification** that the majority of the case count comes from parametrized static guards spanning every `desktop_app` source, so "102" is not 102 independent behavioural proofs (IR-060 **O-9**) |
| T-2 | `tests/test_desktop_app_shell_startup_errors.py` — **14 cases** (14 test functions) |
| T-3 | ET-058 focused total — **116** |
| T-4 | The four pre-existing Desktop suites **unchanged**: 11; 16; 17; 42 passed + 1 skipped |
| T-5 | Full regression — the re-executed figure, expected **451 passed, 1 skipped, 2 warnings** (335 + 116, by addition only). If the observed figure differs, that is a **stop-and-investigate** condition (§25), not a number to re-baseline |
| T-6 | The single skip — `tests/test_desktop_app_resource_locator.py:212`, *symlink creation not permitted in this environment* — recorded as **skipped, never as passed**. Pre-existing and unrelated to ET-058 (IR-060 **O-14**) |
| T-7 | The two warnings — pre-existing `jsonschema.RefResolver` deprecations from `tests/test_knowledge_repository_runtime.py:7`. No new warning |
| T-8 | `python -m pip check` → `No broken requirements found.`; `git diff --check` exit 0 |
| T-9 | **Headless discipline** — no test creates a real `Tk` root or enters a real event loop; the whole startup sequence is driven through injected factory seams |
| T-10 | **Coverage boundary, registered honestly** — `build_placeholder_content`'s two real `ttk` statements are exercised by no test. IR-060 executed that path against a real Tk/ttk 8.6 root and found it correct, so it carries no known defect; it remains **uncovered by the suite** and SHALL be registered as such, not as covered |

## 12. Review evidence registration

| # | Evidence |
|---|---|
| V-1 | **IR-059** — ET-058 review, Decision `Approved with Observation`, no defect, no condition. **Session-level supporting review only; the same agent authored the Work Order, wrote the implementation and tests, and wrote the review.** SHALL be registered with that limitation explicit and SHALL NOT be registered as independent |
| V-2 | **IR-060** — ET-058 **organization-independent** product and governance closure review, commit `c051d9cf7553ca0efc155059b00cb8278e09b725`. Decision `Approved with Observation`; **Defects None, Conditions None**; organization-independent review **Satisfied**, discharging ET-058 Work Order §21 and Definition of Done item 9 |
| V-3 | **ET-058 formal status: `Closed`** at source level, by IR-060 |
| V-4 | The existing statement that **ET-054 has no Independent Review — an evidence boundary, not inferred approval** — SHALL be retained verbatim |
| V-5 | IR-060 raised **RB-12** in addition to IR-058's RB-1..RB-11. All twelve SHALL be registered as **standing**, with RB-2 recorded as *advanced at source level only, not discharged* |

## 13. Observation disposition

IR-060's fourteen observations SHALL each receive a recorded disposition. **No observation may be effected by editing a committed document.**

| ID | Subject | Required disposition |
|---|---|---|
| **O-1** | Independence satisfied | **Discharged by IR-060.** Register IR-060 as the organization-independent approval (§12 V-2). No further action |
| **O-2** | Authorization source outside the Repository | **Backlog — structural, out of this scope.** Carry forward unclosed. **Do not** back-write any ET/GOV document to add provenance it never had |
| **O-3** | Placeholder `ttk` path uncovered by the suite | **Backlog for the next UI stage**, and register the coverage boundary per §11 T-10. IR-060 already de-risked it by real-toolkit execution; that is evidence, not coverage |
| **O-4** | Positional `GUI_STARTUP_ERRORS[0]` in three tests | **Backlog — test hygiene.** Not a registry item. No test edit here |
| **O-5** | Four factory seams on `main()` | **Backlog / no action.** Not a registry item |
| **O-5a** | Static-guard scope narrower than Work Order §15 T5 wording | **Backlog — test hygiene**, one-line `parametrize` widening for a future stage. Not a registry item. **The ET-058 Execution Record SHALL NOT be edited to add this disclosure** |
| **O-6** | `main()` co-located in `composition.py` | **Backlog / no action.** Not a registry item |
| **O-7** | Three near-tautological assertions | **Backlog — test hygiene.** Not a registry item |
| **O-8** | AST guards blind to dynamic import / dynamic attribute access | **Backlog.** Not a registry item |
| **O-9** | 102-case figure is mostly parametrized guards | **Reflect in the Matrix** per §11 T-1, so the count cannot be misread as independent behavioural evidence |
| **O-10** | Startup errors reported only on `stderr`; a windowed build has no console | **Reflect as a release-boundary item** — this is **RB-12** (§12 V-5, §14). Packaging/error-presentation work, not fixable here |
| **O-11** | Registry staleness | **The trigger. Discharged by this Work Order's execution** |
| **O-12** | ET-058 Execution Record gives `main_window.py` as 125 lines; it is 124 | **Recorded as a known, uncorrected historical inaccuracy.** The Execution Record is sealed (§8 N-5) and **SHALL NOT** be edited. Registering the correct figure in the reconciliation record is sufficient; the discrepancy is immaterial |
| **O-13** | Top-level `import tkinter` makes the Shell unimportable on a Tk-less build | **Backlog — CI/environment consideration.** Not a registry item |
| **O-14** | Pre-existing symlink skip | **Already correctly recorded** in the Matrix. Retain as-is (§11 T-6). No change |

**Scope discipline:** only O-1, O-9, O-10, O-11, and O-12 touch this reconciliation. **The remaining nine SHALL be carried forward as backlog, not cleaned up here.** This Work Order is not an opportunity to discharge unrelated observations, and any attempt to widen it into general governance hygiene is a stop condition (§25).

## 14. Release-boundary preservation

Every one of the following SHALL be preserved, unweakened, in both registries:

| Item | Required state |
|---|---|
| Complete user workflow | **Not complete** |
| File selection / Raw Records input | **Not implemented** |
| Validation presentation | **Not implemented** |
| Complete error presentation | **Not implemented** — only a startup fatal-error seam exists |
| Report preview | **Not implemented** |
| Export interaction UI | **Not implemented** — the write-side service exists (ET-055); no interaction does |
| Packaging | **Not started.** No `.spec`, no `build/`, no `dist/`, no binary, no packaging tool installed |
| Frozen binary end-to-end | **Pending** |
| SHA-256 checksum | **Not produced** |
| Windows 11 smoke test | **Not performed** |
| Offline security review | **Not performed** |
| SBOM | **Not produced** |
| Unsigned-binary / SmartScreen disclosure | **Not written** |
| v0.3.0 Release Gate | **Does not exist** |
| RB-1..RB-12 | **All standing**; RB-2 advanced at source level only |
| Desktop v0.3.0 | **Not release-ready** |
| Release blocking | **Yes** |

## 15. Authorized files

| File | Action |
|---|---|
| `spec/04-requirements-catalog.md` | **Modify** — §6 only |
| `spec/governance/traceability-matrix.md` | **Modify** — §7 only |
| `tasks/GOV-011-post-et-058-requirements-and-traceability-reconciliation-work-order.md` | This file |
| `tasks/GOV-011-post-et-058-requirements-and-traceability-reconciliation-execution-record.md` | **Create** at execution time (§19) |
| `tasks/IR-061-gov-011-post-et-058-requirements-and-traceability-reconciliation-review.md` | **Create** — session-level review (§20) |

Five paths, no more. `IR-062` (§21) is a **separate, later, separately authorized** review and is **not** authorized by this Work Order.

## 16. Forbidden files

`desktop_app/**` (every file, including all four ET-058 files); `tests/**` (every file); `evidence/**`; `decision/**`; `committee/**`; `reports/**`; `war_pro/**`; `scripts/**`; `config/**`; `schemas/**`; `templates/**`; `examples/**`; `pyproject.toml`; `requirements-et026.txt`; `wheelhouse/**`; **every** `adr/**` file including `ADR-0012`; **every** `RCR-*` file including `RCR-007`; every `spec/**` file **other than** the two named in §15 — in particular `spec/02-engineering-standards.md` and every `EDS` document; and **every pre-existing `tasks/**` document without exception**, specifically `tasks/ET-054-evidence-boundary.md`, `tasks/ET-055-*`, `tasks/ET-056-*`, `tasks/ET-057-*`, `tasks/ET-058-*`, `tasks/GOV-008-*`, `tasks/GOV-009-*`, `tasks/GOV-010-*`, and `tasks/IR-048-*` through `tasks/IR-060-*`. No `.spec`, `build/`, `dist/`, or binary artifact may be created anywhere.

## 17. Validation commands

| # | Command | Expected |
|---|---|---|
| 1 | `git rev-parse --show-toplevel`, `git branch --show-current`, `git rev-parse HEAD`, `git show -s --format="%H%n%P%n%s" HEAD` | Baseline per §1, re-verified before any edit |
| 2 | `git ls-files desktop_app` | Nine files — six substantive modules plus three package `__init__.py` |
| 3 | `git ls-files "tests/test_desktop_app*"` | Six modules |
| 4 | `git ls-files "*.spec" "build/*" "dist/*"` | **Empty** |
| 5 | `git grep -n "parents\[" -- desktop_app` | Only `resource_locator.py:5` (docstring) and `:69` — the sanctioned single point |
| 6 | `git grep -n "PySide\|PyQt\|wxPython\|Kivy\|Electron\|WebView\|customtkinter" -- desktop_app pyproject.toml` | Only the `main_window.py` docstring recording ADR-0012 D3's rejections |
| 7 | `.venv\Scripts\python.exe -m pytest tests/test_desktop_app_shell.py -q -rs` | 102 passed |
| 8 | `.venv\Scripts\python.exe -m pytest tests/test_desktop_app_shell_startup_errors.py -q -rs` | 14 passed |
| 9 | Each of the four pre-existing Desktop suites | 11; 16; 17; 42 passed + 1 skipped — **unchanged** |
| 10 | `.venv\Scripts\python.exe -m pytest -q -rs` | 451 passed, 1 skipped, 2 warnings |
| 11 | `.venv\Scripts\python.exe -m pip check` | `No broken requirements found.` |
| 12 | `git diff --name-status` | Exactly the §15 paths; no path from §16 |
| 13 | `git diff --check` | exit 0 |
| 14 | `git diff -- spec/04-requirements-catalog.md` | No line of the Normative Requirements table; exactly one added revision row; no existing row edited or reordered |
| 15 | `git diff -- spec/governance/traceability-matrix.md` | Changes confined to the GOV-008 section; metadata block untouched; revision history untouched |
| 16 | `git grep -n "three modules and four test modules"` | **No hit** after reconciliation |
| 17 | `git grep -n "GUI, Desktop Shell, packaging, and release work not started"` | **No hit** after reconciliation |
| 18 | `git grep -n "335 passed" -- spec` | **No hit** after reconciliation |
| 19 | `git grep -n "ET-058\|IR-059\|IR-060" -- spec` | Hits in both reconciled registries |
| 20 | `git status --short` | `?? wheelhouse/` plus only the §15 paths |

Every count written into any record **SHALL** come from a re-executed run in the executing session.

## 18. Definition of Done

1. §6's C-1..C-10 and §7's M-1..M-9 applied exactly, within §15's five paths, with no additional edit, reflow, or "while I was here" change.
2. Every §17 check holds, with counts re-executed in the executing session.
3. No statement falsified by HEAD survives in either registry; §17 checks 16–18 return no hit.
4. Every statement in §14 is preserved unweakened.
5. §9's R-1..R-11 all hold; RCR-007 and the Catalog's Normative Requirements table are byte-identical.
6. §13's disposition table is reproduced in the Execution Record with an outcome for each of O-1..O-14, and the nine backlog items are carried forward **unclosed**.
7. Every deviation from §6–§14 is disclosed **at the point it occurs**, in a Deviations section that cross-references each disclosure rather than declaring "None" while describing one elsewhere.
8. The Execution Record discloses its authorization source and does **not** claim this Work Order self-authorized (§19).
9. **IR-061 is produced and states its own independence status truthfully.** If it is session-level, GOV-011 remains `Complete — independent review pending` and **IR-062** is required for closure (§21).
10. One commit. No push, no tag, no GitHub Release.
11. Pre-existing hygiene H-1, H-2, H-3 remain untouched and are named in the Execution Record as separate, unauthorized-here items.

## 19. Execution Record requirement

`tasks/GOV-011-…-execution-record.md` SHALL be created at execution time and SHALL contain:

1. The verified Repository baseline **before** any modification (root, branch, HEAD, parent, subject, `git status --short`, `v0.2.0^{}`, `origin/main`, ahead/behind, tag state).
2. The **authorization source**, stated explicitly, together with the fact that this Work Order was authored `Proposed — not authorized for execution` and did **not** acquire authority retroactively. If that authorization is an external instruction, the record SHALL say so plainly rather than implying Repository-verifiable provenance (IR-058 **O-2**, IR-060 **O-2**).
3. Whether this Work Order's Status row was edited, and where the executed state is recorded. The GOV-010 convention — leave the authored blob unedited, record execution in the Execution Record — is **preferred**; either choice SHALL be disclosed, not left to inference.
4. The complete list of changed files with actions, matching the commit object.
5. C-1..C-10 and M-1..M-9 item-by-item disposition.
6. The full requirement-state table per §9, with **no** range-level claim.
7. Re-executed validation results for every §17 command: focused counts, full regression, skip, warnings, `pip check`, `git diff --check`, `git diff --name-status`, working-tree state.
8. A Deviations section per Definition of Done item 7.
9. The §13 observation-disposition table with an outcome for each of O-1..O-14.
10. Explicit statements that no product code or test changed, no requirement text changed, no ADR or RCR changed, no committed ET/IR/GOV document was edited, no packaging or release artifact was created, and **ET-059 is not authorized**.
11. The pre-existing hygiene items H-1/H-2/H-3 named as **not fixed here**.
12. Final Status `Complete — independent review pending`. **It may not record GOV-011 as Closed**; closure requires an independent review.

## 20. Session-level review requirement

`tasks/IR-061-…-review.md` SHALL verify every §17 check and every §18 item directly against the Repository and the commit objects, treating this Work Order and the Execution Record as **objects under review rather than sources of truth**; SHALL re-execute the full suite rather than accept any reported count; SHALL confirm that RCR-007's and the Catalog's normative tables are unchanged; SHALL confirm no committed ET/IR/GOV document was edited and no backdated artifact created; SHALL confirm no over-claim of any requirement; and SHALL record ET-059 as **Not authorized** and Push/Tag/Release as **Not ready**.

## 21. Organization-independent review requirement

IR-061 SHALL state its own independence status plainly — session-level or organization-independent — claiming no more than is true. **If IR-061 is session-level, GOV-011 remains `Complete — independent review pending` and a further organization-independent review (`IR-062`) by a separate party is required for closure**, following the IR-055 → IR-056, IR-057 → IR-058, and IR-059 → IR-060 precedent. An author does not become independent of their own work by reviewing it. **IR-062 is not authorized by this Work Order.**

## 22. Commit boundary

One commit containing exactly the §15 paths. Suggested subject: `docs(gov-011): reconcile et-058 requirements evidence`.

Each path is staged **individually**; `git add -A` and `git add .` are prohibited. **No push. No tag. No GitHub Release. No `wheelhouse/` entry, read, hash, stage, or commit. No amend, squash, or rebase of any existing commit.**

## 23. Push / Tag / Release prohibition

**No push. No tag. No GitHub Release.** `main` is ahead 13 / behind 0 of `origin/main`, which remains at `v0.2.0` (`e8e906ec94ffb15f0606f0400c67a2b3685e8c35`). No push authorization exists anywhere in the Repository, and this Work Order grants none. **RB-1..RB-12 all stand.** Completing this reconciliation discharges **none** of them — it is a documentation reconciliation and cannot advance a release, and no record produced under it may imply otherwise.

## 24. ET-059 prohibition

**ET-059 is not authorized, not scoped, not derived, not prepared, and not started.** The identifier appears in the tree only as a prohibition, in the ET-058 Work Order, the ET-058 Execution Record, IR-059, and IR-060. This Work Order creates no ET-059 Work Order and no preparation of one, and nothing in it may be read as authorizing, scoping, or implying any subsequent ET — including ADR-0012 phase 4 (Validation and Error Presentation), phase 5 (Report Preview and Export), phase 6 (PyInstaller Packaging), or any later phase. **Registry reconciliation is not implementation authorization.**

## 25. Stop conditions

Execution SHALL **stop and report** — not improvise, not proceed, not adjust an expectation — if any of the following occurs:

| # | Stop condition |
|---|---|
| S-1 | The Phase-A baseline does not match §1 |
| S-2 | Any focused or full-regression count differs from §17, or any existing test's outcome changes. **This is a stop-and-investigate condition, never a number to re-baseline** |
| S-3 | A new skip or a new warning appears |
| S-4 | `pip check` is not clean, or `git diff --check` is not exit 0 |
| S-5 | Reconciliation would require changing normative requirement text, adding/removing/renumbering a requirement ID, or amending ADR-0012 or RCR-007 → **raise an RCR or ADR instead of proceeding** |
| S-6 | Reconciliation would require editing a committed ET, IR, or GOV document |
| S-7 | Reconciliation would require a product-code or test change |
| S-8 | Any correction would promote REQ-12213 beyond `Partially implemented`, or advance REQ-12214..12217, or weaken any §14 item |
| S-9 | A statement in either registry is found that cannot be reconciled without a new architecture decision |
| S-10 | `GOV-011`, `IR-061`, or `IR-062` is found to be already claimed |
| S-11 | The scope drifts toward general governance hygiene, pre-existing items H-1/H-2/H-3, a full revision-history re-ordering, a Matrix redesign, or discharge of the nine backlog observations in §13 |
| S-12 | Any instruction is encountered to push, tag, create a Release, touch `wheelhouse/`, or begin ET-059 |

## Traceability

GOV-011 (this Work Order, **Proposed — not authorized for execution**); trigger IR-060 **O-11**; ET-058 (**Closed** at source level, commit `fd03b4e8de5e2c6b46b94613a4c87abf78ef735a`) with its Work Order and Execution Record; IR-059 (**session-level supporting review**); IR-060 (**organization-independent approval**, commit `c051d9cf7553ca0efc155059b00cb8278e09b725`); ADR-0012 (**Accepted**, unmodified) **D1/D2/D3/D6/D7/D8/D9/D10/D11** and Phase K item 3; RCR-007 (**Approved**, unmodified) REQ-12201..12222; DOC-004 **v1.12.0 → v1.13.0** (Catalog, the object of §6); `spec/governance/traceability-matrix.md` (GOV-001, the object of §7); GOV-008 (Complete, IR-048); GOV-009 (Closed, IR-052/IR-053/IR-054); GOV-010 (**Closed**, IR-057 session-level, IR-058 organization-independent) — the precedent this repeats; ET-054 (**evidence boundary** — no Independent Review exists); ET-055 (`936a61d`, IR-049); ET-056 (`e524ece`, IR-050, IR-051); ET-057 (**Closed**, `eece362`, IR-055, IR-056); IR-058 **O-2**/**O-4** and **RB-1..RB-11**; IR-060 **O-1..O-14** and **RB-12**; GOV-011 Execution Record (planned); IR-061 (planned session-level review); IR-062 (**required for organization-independent closure if IR-061 is session-level — not authorized here**); ET-059 (**not authorized, not scoped, not derived, not prepared, not started**); EDS-ET-001, EDS-LC-001, EDS-TRACE-001, EDS-RUNTIME-001, EDS-IR-001.
