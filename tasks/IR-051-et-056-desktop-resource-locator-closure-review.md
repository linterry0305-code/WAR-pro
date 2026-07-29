# IR-051 - ET-056 Desktop Resource Locator Independent Closure Review

| Field | Value |
|---|---|
| Status | Conditionally Approved |
| Date | 2026-07-29 |
| Scope | Independent closure review of ET-056 as committed in `e524ece55fdec6102fda14524bfa0553d60d54cb`, reviewed from the commit object (not the working tree) |
| Reviewer roles | Independent Architecture Reviewer; Independent Python Reviewer; Test Evidence Reviewer; Governance Reviewer; Release Boundary Reviewer |
| Review mode | Read-only. No product code, test, Work Order, Execution Record, existing Independent Review, ADR, Requirements Catalog, Traceability Matrix, or release document was modified. No commit, push, tag, or GitHub Release was performed. `wheelhouse/` was not entered, read, hashed, or staged. |
| Identifier check | `IR-051` unclaimed anywhere in the Repository at start (`git grep -l "IR-051" HEAD` returned no hit) |

## 1. Repository Baseline

| Check | Observed | Expected | Result |
|---|---|---|---|
| `git rev-parse --show-toplevel` | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` | same | Pass |
| `git branch --show-current` | `main` | — | Pass |
| `git rev-parse HEAD` | `e524ece55fdec6102fda14524bfa0553d60d54cb` | `e524ece…` | Pass |
| `git show -s --format=%P` | `936a61db8e1efa43be42b0e78631070abcaea75a` | `936a61d…` | Pass |
| `git show -s --format=%s` | `feat(desktop): add resource locator` | — | Pass |
| `git status --short` | `?? wheelhouse/` (sole entry) | same | Pass |
| `git rev-parse v0.2.0^{}` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` | same | Pass |
| `git rev-parse origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` | same | Pass |
| `git rev-list --left-right --count origin/main...main` | `0  4` (ahead 4, behind 0) | ahead 4 / behind 0 | Pass |

No deviation. No stop-and-report condition triggered.

## 2. Commit-object File List

`git diff-tree --no-commit-id --name-status -r e524ece…`:

```
A	desktop_app/resource_locator.py
A	tasks/ET-056-desktop-resource-locator-execution-record.md
A	tasks/ET-056-desktop-resource-locator-work-order.md
A	tasks/IR-050-et-056-desktop-resource-locator-review.md
A	tests/test_desktop_app_resource_locator.py
```

`git show --stat`: 5 files changed, 1233 insertions(+), 0 deletions(-) — 263 / 239 / 67 / 194 / 470 lines respectively.

The five formal paths are exactly the five listed in the ET-056 Work Order's Authorized file scope. No sixth path appears.

## 3. Scope Compliance

| Check | Method | Result |
|---|---|---|
| Exactly 5 added files | `git diff-tree --name-status` | Pass — 5 × `A` |
| No `M`, `D`, `R`, `C`, `T` entry | `git diff --name-status --diff-filter=MDRCT 936a61d..e524ece` | Pass — empty |
| `pyproject.toml` unmodified | same diff-filter + path pattern scan of the commit's name list | Pass — absent from the commit |
| `AnalysisService` / `ExportService` unmodified | same | Pass — absent from the commit |
| Runtime engines (`evidence/`, `decision/`, `committee/`, `reports/`, `war_pro/`, `scripts/`, `config/`, `schemas/`) unmodified | same | Pass — absent from the commit |
| No GUI / `tkinter` / `main.py` / `.spec` / `build/` / `dist/` / `.exe` | path-pattern scan of the commit + content scan of every added line | Pass — the only occurrences of `import tkinter`, `import PyInstaller`, `import war_pro`, `os.startfile`, network-module names, and `Path.cwd` in the added lines are **string literals inside the test file's forbidden-token assertion list** and two prose mentions in a docstring/comment; the module's real import set at HEAD is `from __future__ import annotations`, `import sys`, `from enum import Enum`, `from pathlib import Path` |
| No ET-057 Work Order | commit file list + `git grep` | Pass — no ET-057 artifact exists |
| No `wheelhouse/` content | commit file list; `git status --porcelain=v1` before and after | Pass — `?? wheelhouse/` unchanged, nothing staged from it |

**Scope compliance: Pass, without qualification.** The commit is a pure addition confined to its authorized paths.

## 4. Work Order Adequacy

The Work Order's Authorized file scope covers 5 of 5 committed paths — it is *sufficient* for the change that was made, and nothing was implemented outside it.

It is **not conformant to EDS-ET-001**, which states every ET SHALL contain eleven fields and whose acceptance criterion is "All eleven fields are present."

| EDS-ET-001 field | Present in ET-056 Work Order? |
|---|---|
| 1 Background | Partial — header table + Purpose |
| 2 Objective | Present — Purpose |
| 3 Architecture Boundary | Partial — "Scope boundary carried forward from ADR-0012 D7" + prohibitions |
| 4 Required Work | Partial — implied by Purpose and the file-scope table; no explicit section |
| 5 Deliverables | Present — Authorized file scope |
| 6 Definition of Done | **Absent** |
| 7 Runtime Boundary | **Absent from the Work Order** (present in the Execution Record) |
| 8 Backward Compatibility statement | **Absent** |
| 9 Architecture Impact statement | **Absent** (ET-022..ET-028 filed these as separate `*-architecture-impact-assessment.md` documents; ET-054..ET-056 filed none) |
| 10 Validation plan | **Absent** (results, not a plan, appear in the Execution Record) |
| 11 Regression plan | **Absent** (same) |

This is **systemic drift, not an ET-056 invention**: `tasks/ET-055-desktop-export-service-work-order.md` has only four sections (Purpose, Authorized file scope, Explicit prohibitions, Traceability) and is likewise non-conformant, and ET-054 filed no Work Order at all. It is recorded here because IR-051 is a closure review and the deficiency is verifiable against a `SHALL` rule — see Condition C2.

**Reverse-rationalisation assessment:** no evidence of a Work Order written to fit an already-built implementation was found. Positive indicators: the Work Order records a pre-work baseline (HEAD/Parent/status/tag/ahead-behind) that matches the actual parent commit `936a61d…`; it records an identifier check whose stated result ("`ET-056`'s only pre-existing occurrence is the 'no ET-056' prohibition inside the ET-055 Work Order") I independently reproduced with `git grep -l "ET-056" HEAD`; and its authorized file list is *narrower* than what an after-the-fact justification would need to be — it excludes `desktop_app/__init__.py`, which the implementation then genuinely did not touch (no `M` entry exists in the commit at all). A retrofitted scope statement typically widens to cover what was done; this one constrains and was met exactly.

## 5. Governance Sequence Findings

| # | Question | Finding |
|---|---|---|
| 1 | Prior authorization basis | **Present.** ADR-0012 Consequences names "Resource Locator" as the second item of the Phase K implementation sequence and states such work is authorized by separate implementation Work Orders. RCR-007 (Approved) registers REQ-12213, the requirement ET-056 implements. GOV-008 (Complete, IR-048 Approved with Observation) is the registration vehicle. The immediate authorization is the ET-056 governing instruction itself. |
| 2 | Work Order scope covers all actual changes | **Yes** — 5 of 5 paths, exactly. |
| 3 | Reverse-rationalisation | **Not found** — see §4. |
| 4 | Execution Record maps to acceptance criteria item by item | **Partially, by necessity.** The Work Order states no Definition of Done and no acceptance-criteria list (EDS-ET-001 fields 6/10/11 are absent), so an item-by-item mapping to acceptance criteria is not possible. The Execution Record does map completely to what the Work Order *did* state: every authorized path, every explicit prohibition, and the declared ADR-0012 D7 scope boundary each have a corresponding, evidenced section. |
| 5 | IR-050 produced by the same implementation session | **Yes.** IR-050 is committed inside `e524ece…`, the same commit as the code it reviews, and was authored in the same working session by the same agent under a "distinct role" claim. |
| 6 | IR-050 is a genuine Independent Review | **Methodologically yes, organizationally no** — see §11. |
| 7 | Is IR-051 needed as formal independent approval | **Yes.** IR-051 supplies the organizationally separate review pass, with independent re-execution of every reported result. |
| 8 | REQ / ADR / GOV traceability complete | **Complete at the document level, stale at the registry level** — see §12 and Condition C1. |
| 9 | Unregistered architecture decision introduced | **No.** ET-056 adds no dependency (`pyproject.toml` untouched; ADR-0008/RCR-001's eight-package closure intact — `pip check` clean), no Contract, no Schema, no external interface, no network or process capability. Resolving a path is not packaging a directory: no directory was added to v0.3.0's packaging scope. |
| 10 | New ADR / RCR / GOV registration required | **No new ADR or RCR.** A **GOV registration action is required** to correct the now-false implementation status recorded in the Requirements Catalog and Traceability Matrix (Condition C1), and a governance decision is required on the EDS-ET-001 Work Order format drift (Condition C2). |

## 6. Architecture Findings

Reviewed `desktop_app/resource_locator.py` at HEAD in full.

| Element | Finding |
|---|---|
| `ResourceLocator`, `ResourceError`, `RuntimeMode`, `is_frozen` | All present, all exercised by tests. `ResourceError` mirrors `ExportError`'s `(message, *, path=None)` shape rather than inventing a parallel taxonomy — contract-consistent with ET-055. |
| Source-checkout resolution | Module-level `Path(__file__).resolve().parents[1]`, computed once at import. Deterministic; no per-call filesystem walk. |
| Editable-install resolution | **Argued, not tested** — an editable install leaves `desktop_app/` in the source tree, so the `__file__` derivation is the identical code path. The reasoning is sound and no separate branch exists that could diverge. It also cannot currently be tested: `pyproject.toml` declares no `[build-system]`, so this project is not installable at all today (tests run via `pythonpath = ["."]`). Recorded as Observation O-5, not a defect. |
| `sys._MEIPASS` → executable directory → `<exe dir>/_internal` | Candidates de-duplicated in order, each accepted only if it contains `config/`. Covers PyInstaller 5.x (resources beside the exe) and 6.x (`_internal/`) onedir layouts. |
| Candidate ordering | In a real PyInstaller frozen process `sys._MEIPASS` is always set, so it wins and the fallbacks are inert. Where `_MEIPASS` is absent (a different freezer, or a damaged build), exe-dir is tried before `_internal`. For a genuine 6.x layout this is still correct, because the exe directory of a 6.x onedir build contains only the executable and `_internal/` — it has no `config/`, so the chain falls through correctly. **No wrong-candidate-priority defect found for either known layout.** |
| Sufficiency of "candidate has `config/`" | **Weaker than the class's own validity rule** — see Defect-class assessment D-1 below (non-blocking). |
| Determinism | No randomness, no time dependence, no ambient environment read (no `os.environ`/`getenv` anywhere — independently grepped), no cache. Repeat-call consistency is tested. |
| CWD independence | `Path.cwd`, `os.getcwd`, `os.chdir` absent from executable code, verified by AST inspection (they appear in no `Attribute` or `Name` node), plus a behavioural `monkeypatch.chdir` test. Correctly *not* a text grep: the docstring legitimately mentions `Path.cwd()` while promising not to call it, which EDS-RUNTIME-001 explicitly permits. |
| No source-tree fallback when frozen | Confirmed by reading `_resolve_frozen_base_path`: the only exits are a qualifying candidate or `ResourceError`. Tested, including an assertion that the Repository root does not appear in the error text. |
| Config / schema / template / generic resolution | Four accessors plus `resource_path`; all route through one validator. |
| Required-config validation | `config_dir()` verifies all four `REQUIRED_CONFIG_FILENAMES` and names the missing ones. I confirmed the precondition is real by reading the consumers: `EvidencePipeline.__init__` loads `source_trust.yaml`, `evidence_lifetime.yaml`, `extraction_rules.yaml`; `DecisionEngine.__init__` loads `decision_weights.yaml`. Consolidating turns up to four late engine `ValueError`s into one early, readable failure. `config_path()` deliberately omits the completeness check — an appropriate split, not an inconsistency. |
| Path normalisation / absolute / `..` / NUL / containment | Single validator `_resolve_within`, order: NUL → empty-or-whitespace → absolute/drive/root anchor → any `..` component → post-`resolve()` containment. |
| Symlink-escape prevention | The containment check is mechanism-independent and unconditional — **independently proven on this host**, see §10. |
| Error consistency | One exception type for the whole module; no mixed `ValueError`/`ResourceError` surface for callers to untangle. |
| Network access | None. AST-verified import closure is exactly `{__future__, sys, enum, pathlib}`. |
| Write behaviour | None. Independently grepped for `open(`, `write_text`, `mkdir`, `unlink`, `rmdir`, `replace` — zero hits. Only `is_dir()`, `is_file()`, `resolve()`, `is_relative_to()` and path joining are used. |
| Hidden build-tooling dependency | None. No `PyInstaller` import, no `.spec`, no build hook, no packaging-time import. The `_internal` literal is a plain string in a fallback list. |
| `is_within_resource_root()` | Pure predicate: `Path(path).resolve().is_relative_to(self._base_path)`. It writes nothing, refuses nothing on the caller's behalf, and **does not alter the ExportService boundary** — `export_service.py` is byte-identical at HEAD (absent from the commit) and does not import `resource_locator`; independently confirmed, the only importer of `resource_locator` anywhere in the tree is the ET-056 test file. Placing the read-side check here rather than inside `ExportService` respects the "do not modify ExportService" prohibition while making REQ-12211 checkable by the future Shell. |
| Over-binding to PyInstaller 6 / future frozen runtimes | **Acceptable.** `sys.frozen`/`sys._MEIPASS` are the generic freezer conventions; `_internal` is a gated fallback, not a requirement. An unrecognised future layout fails closed with the searched paths listed, rather than resolving to something wrong. |

**Material architecture finding (A-1): REQ-12213 is not yet satisfied end to end.** No production code imports the Locator — the only importer in the tree is its own test module. `desktop_app/application/analysis_service.py:28` still computes `_REPO_ROOT = Path(__file__).resolve().parents[2]` as its default config root, which is precisely the pattern ADR-0012 D7 identifies as breaking under a frozen build. ET-056 delivers the *capability*; REQ-12213 closes only when the Desktop Shell actually constructs `AnalysisService(config_dir=locator.config_dir())` (or the default is otherwise removed from the frozen path). ET-056 was explicitly prohibited from modifying `AnalysisService`, so this is **not an ET-056 defect** — and ET-056's own Execution Record does not claim REQ-12213 closure, listing it as "primary" traceability only. It is carried forward as Required Follow-up F-1, and it is a **release-gate** matter: a v0.3.0 binary built before F-1 lands would fail to find `config/` at runtime.

## 7. Frozen Runtime Resolution Findings

- Resolution order and gating are as documented; both known PyInstaller onedir layouts resolve correctly (§6).
- **D-1 (non-blocking, design-tightening):** candidate *selection* accepts any directory containing a `config/` **directory**, while the class's own definition of a usable config root is `config/` **plus all four required files**. A decoy — an empty or partial `config/` beside the executable — would therefore be selected and would then fail at `config_dir()` rather than causing the next candidate to be tried. Behaviour remains fail-closed (a wrong-but-incomplete root produces `ResourceError`, never silent wrong data), so this is a robustness gap, not a correctness defect. The residual case not caught by any current check is a *complete but foreign* four-file `config/` set beside the executable — plausible only if a user unzips the app into a directory that already contains a matching `config/`. Recommended future tightening: apply the same completeness rule during candidate selection, or require a build-stamp marker file. Not required for ET-056 closure.
- Frozen simulation is by monkeypatching `sys.frozen`, `sys._MEIPASS`, `sys.executable` against synthetic directory layouts. This is the correct and only available method here (this Work Order prohibits creating a `.spec` or running a build), the module's own code runs unmocked, and no record claims a real binary was produced or launched. **F-2:** the first real PyInstaller `--onedir` build remains the only evidence that can confirm the assumed layout against the PyInstaller version actually used.

## 8. Fail-closed Security Findings

| Vector | Guard | Independently verified |
|---|---|---|
| Upward traversal (`../x`, `a/../../x`, `..`) | explicit `".." in parts` rejection | Yes — 4 parametrised cases pass |
| Absolute path / drive or root anchor | `is_absolute()` / `drive` / `root` rejection | Yes |
| Empty or whitespace-only name | explicit rejection | Yes — 3 cases |
| NUL injection | explicit rejection | Yes |
| Reparse-point escape (symlink / junction) | post-`resolve()` containment (`is_relative_to`) | **Yes — proven on this host, see §10** |
| Missing resource returned as a usable path | `is_file()` / `is_dir()` gate on every accessor | Yes — one test asserts it across all four accessors |
| Frozen build with no packaged resources | construction-time `ResourceError`, no source-tree fallback | Yes |
| Incomplete required-config set | `config_dir()` completeness check naming the missing files | Yes |
| Silent creation / repair of missing resources | none exists — module performs no write operation | Yes — token grep + a listing-snapshot test around a mixed success/failure call sequence |

No fail-closed weakness was found. Every rejection path raises the module's single error type and returns no path.

## 9. Test Evidence

Independently re-executed with the Repository's own interpreter; nothing was modified to make anything pass.

| Command | Result | Matches ET-056 record |
|---|---|---|
| `python -m pytest tests/test_desktop_app_resource_locator.py -q -rs` | **42 passed, 1 skipped** | Yes |
| `python -m pytest -q -rs` (full regression) | **319 passed, 1 skipped, 2 warnings** | Yes |
| `python -m pip check` | `No broken requirements found.` | Yes |
| `git diff --check` | exit 0, no output | Yes |
| `pytest --collect-only -q` | 43 collected ids / 35 distinct test functions | Yes |

The 2 warnings are the pre-existing `jsonschema.RefResolver` deprecations raised at import of `tests/test_knowledge_repository_runtime.py` — present before ET-056, unrelated to it. Arithmetic reconciles: 277 (ET-055 baseline) + 42 = 319.

Coverage of the required matrix:

| Required coverage | Present | Note |
|---|---|---|
| Source checkout | Yes | root derivation + mode + `is_frozen()` |
| Editable install | **No dedicated test** | Same code path by construction; not currently installable (no `[build-system]`) — Observation O-5 |
| `sys._MEIPASS` | Yes | |
| Executable directory | Yes | |
| `_internal` | Yes | |
| Candidate priority | Yes | `_MEIPASS` wins over a *also-valid* exe-dir layout |
| Frozen never falls back to source tree | Yes | asserts the Repository root is absent from the error |
| Missing config | Yes | |
| Incomplete required config | Yes | asserts the missing filename appears in the message |
| Missing schema / template | Yes | including the ADR-0012 D7 case: schemas absent, `config_dir()` still works |
| Absolute path | Yes | |
| `..` | Yes | 4 shapes |
| NUL | Yes | |
| Empty path | Yes | 3 shapes |
| File/directory type mismatch | Yes | `base_path` pointing at a file; directory accessors vs `is_dir()`; file accessors vs `is_file()` |
| Containment | Yes (positive branch) + §10 (negative branch) | |
| Platform coupling / over-mocking | **None found** | No `sys.platform`/`os.name` branch, no machine-specific path literal, no `unittest.mock`/`patch`. The only monkeypatching is of `sys.frozen`/`sys._MEIPASS`/`sys.executable` — the three attributes PyInstaller itself sets — so the module under test executes its real logic. |

## 10. Symlink Observation Assessment

The repository's `test_symlink_escaping_the_resource_root_is_rejected` skips on this Windows 11 host because symlink creation is not permitted without Developer Mode or elevation. **No system setting was changed, Developer Mode was not enabled, and no administrator privilege was requested or used for this review.**

**Correction to IR-050's reasoning.** IR-050 states the escape guard "on this host is proven by the four `..` traversal cases and the containment assertion." That conflates two distinct branches: the `..` cases are rejected by the *syntactic* check and never reach the containment comparison, and the containment assertion test only exercises its *passing* branch. On this host, the containment **rejection** branch was therefore genuinely unexercised by the repository's suite. IR-050 is not modified by this review; the correction is recorded here.

**Independent read-only verification performed.** A Windows directory junction (`mklink /J`) is an equivalent reparse-point escape that requires no elevation and no Developer Mode. Outside the Repository entirely — in a scratch directory, importing the committed module unmodified — I built a resource root with a complete `config/`, placed a junction inside `config/` pointing to an outside directory holding `escaped.yaml`, and called `config_path("junction/escaped.yaml")`:

```
junction resolves to -> ...\containment_probe\outside\escaped.yaml
PASS escape rejected: ResourceError | Resource name escapes its resource root,
                      got: junction/escaped.yaml: ...\outside\escaped.yaml
```

A control case in the same run (`config_path("real_subdir/inside.yaml")`, a genuine nested directory) resolved successfully, confirming the rejection was caused by the escape and not by the nested-path form. `Path.resolve()` followed the junction, and the `is_relative_to` containment check rejected it. The probe files and the junction were removed afterwards (junction unlinked with `rmdir` *before* any recursive delete, with the target verified intact); nothing in the Repository was touched at any point.

**Assessment:**

- Acceptance-critical security evidence? **The guarantee is; this particular test is not.** The guarantee is now backed by executed evidence on this host via an equivalent mechanism.
- Equivalent coverage exists? **Yes** — the junction verification above exercises the same single code path (`resolved.is_relative_to(root.resolve())`), which is mechanism-independent.
- Provable by read-only analysis? **Yes**, and it was also proven by execution.
- Maintain as Observation? **Yes** — Observation O-1, **non-blocking**.
- Re-run in a symlink-capable environment? **Yes, when one exists** (POSIX CI runner, or a Developer-Mode Windows runner) — Required Follow-up F-3. Not a condition on ET-056.
- May ET-056 close before that re-run? **Yes** on this evidence. The skip is an environment permission limitation, not a program failure, it is disclosed accurately (not counted as a pass) in the ET-056 Execution Record, and the underlying guard is now demonstrated.

## 11. IR-050 Independence Assessment

| Dimension | Assessment |
|---|---|
| Organizational independence | **Not satisfied.** IR-050 was authored in the same working session, by the same agent, as the implementation, and is committed inside the same commit as the code it reviews. A "distinct role" claim is a role assertion, not separation of author. |
| Methodological soundness | **Satisfied.** Its checks are concrete, re-runnable, and cite commands. I independently re-ran the material ones — `git status --short`, `git diff --stat` over the untouched modules, the forbidden-token greps, the read-only token grep, the full and focused suites — and every result reproduces. |
| Accuracy | **Accurate with one flaw:** the symlink/containment conflation corrected in §10. Its disclosures are honest: it discloses the skip, discloses that frozen behaviour is simulated rather than built, and does not overstate any guarantee. |
| Sufficiency as the sole approval for closure | **Insufficient on independence grounds alone**, which is why IR-051 exists. This does **not** invalidate its findings, and it is expressly **not** a reason to reject a correct implementation. |

## 12. Requirements / ADR / GOV Traceability

Document-level chain is complete and consistent: REQ-12213 (primary) / REQ-12211 (read-side) / REQ-12202-12204, 12212 → RCR-007 (Approved) → ADR-0012 D7/D8 (Accepted) → GOV-008 (Complete) → ET-056 Work Order → ET-056 Execution Record → IR-050 → IR-051. Every cited document exists in the tree; `REQ-12213` is cited in exactly the RCR and the four ET-056/IR artifacts.

**Registry-level status is stale and now factually false (Finding G-1).** At HEAD:

- `spec/governance/traceability-matrix.md`, row `REQ-12201..12222`: implementation column reads *"Not yet created — no `desktop_app/`, GUI code, `.spec` file, or binary exists"*, status *"Not started / Not started"*, review *IR-048*.
- `spec/04-requirements-catalog.md`: *"REQ-12201..12222 is an **authorized requirement baseline with implementation not started**."*

Three commits (`d6035e1` ET-054, `936a61d` ET-055, `e524ece` ET-056) have since created `desktop_app/` with three modules and three test files. EDS-TRACE-001 states: *"The Traceability Matrix SHALL be updated before IR submission with the current state, implementation/test location, and review identifier."* That did not happen for ET-054, ET-055, or ET-056, and per EDS-IR-001 *"Missing evidence is a Hold, not an inferred pass."*

Attribution is important: this drift **began before ET-056** and ET-056's Work Order explicitly declared the Matrix and Catalog out of scope. ET-056 did not cause it — but it is now the third increment of a governance record that misstates repository state, and this is a closure review, so it must be resolved rather than inherited again by ET-057.

## 13. Defects

**Blocking defects in the implementation: none.** No incorrect behaviour, no fail-closed weakness, no boundary violation, no unauthorized change, no unreproducible test claim was found in `desktop_app/resource_locator.py` or its test module.

| ID | Class | Description | Severity |
|---|---|---|---|
| G-1 | Governance record | Traceability Matrix and Requirements Catalog still record "implementation not started / no `desktop_app/` exists" (§12), contrary to EDS-TRACE-001's update rule | Must-fix before any release/push that presents the governance record as current — **Condition C1** |
| G-2 | Governance process | ET-056 Work Order omits 6 of EDS-ET-001's 11 mandatory fields (§4); same drift in ET-055 | Must-resolve as a standard-vs-practice decision — **Condition C2** |
| D-1 | Design robustness | Frozen candidate selection uses a weaker rule (`config/` exists) than the class's own validity rule (`config/` + four files) (§7) | Non-blocking; fail-closed today |

## 14. Observations

| ID | Observation | Blocking |
|---|---|---|
| O-1 | Symlink-escape test skips on this host; the guarantee is nonetheless proven here via an equivalent junction-based escape (§10) | No |
| O-2 | Frozen behaviour is simulated, not built; the first real onedir build remains the only confirmation of the actual layout | No |
| O-3 | `ResourceLocator` is not re-exported from any `__init__.py`; callers must use the module path. Deliberate (avoids modifying an existing file) and disclosed | No |
| O-4 | IR-050 is methodologically sound but not organizationally independent, and contains one reasoning flaw corrected in §10 | No |
| O-5 | "Editable install" support is argued, not tested, and is currently untestable — `pyproject.toml` declares no `[build-system]`, so the project is not installable at all | No |
| O-6 | The Desktop layer's Python API (`AnalysisService`, `ExportService`, `ResourceLocator`) appears in no Interface Catalog entry. The interface-versioning policy scopes itself to logical interfaces in that catalog, so this is not a violation — but if the Desktop layer is intended to be a governed interface surface, that is a decision no document has yet made | No |

## 15. Required Follow-up

| ID | Action | Owner / vehicle |
|---|---|---|
| F-1 | Make the Desktop Shell construct `AnalysisService(config_dir=locator.config_dir())` so REQ-12213 is satisfied end to end; `analysis_service.py:28`'s `parents[2]` default must not remain reachable in a frozen build | Desktop Shell ET (ET-057 or later) — **release-blocking for v0.3.0** |
| F-2 | Confirm the real `_MEIPASS` / `_internal` layout against the PyInstaller version actually used | PyInstaller Packaging ET |
| F-3 | Re-run the symlink-escape test on a POSIX or Developer-Mode Windows runner and record the result | Future verification-environment work |
| F-4 | Consider tightening frozen candidate selection to the four-file completeness rule, or adding a build-stamp marker (D-1) | PyInstaller Packaging ET |
| F-5 | Decide whether the Desktop layer's Python API belongs in the Interface Catalog (O-6) | Governance |

## 16. IR-051 Decision

```
Conditionally Approved
```

Dimension-by-dimension, so the decision is not misread as a judgement on the code:

| Dimension | Verdict |
|---|---|
| Implementation correctness | **Approved.** No defect found; every reported test result independently reproduced; the one unexercised guard branch independently proven (§10). |
| Architecture compliance | **Approved with Observation.** ADR-0012 D1/D6/D7 compliant; no unregistered decision, dependency, or capability. D-1/O-2 are non-blocking; A-1 (REQ-12213 not yet end-to-end) is correctly outside ET-056's authorized scope. |
| Governance compliance | **Conditional.** G-1 (stale Matrix/Catalog vs EDS-TRACE-001) and G-2 (EDS-ET-001 field completeness) are verifiable non-conformances against `SHALL` rules. |
| Test completeness | **Approved.** 43 cases, no platform coupling, no over-mocking, honest skip disclosure. |
| Independent-review sufficiency | **Satisfied by this document.** IR-050 alone was insufficient on independence grounds; IR-051 supplies it and re-verified IR-050's material claims. |
| Release / push readiness | **Not ready** — see §18. |

**Conditions to lift (governance record only — no product code, test, or committed artifact change is required or permitted to satisfy them):**

- **C1** — A separately authorized GOV item updates `spec/governance/traceability-matrix.md` and `spec/04-requirements-catalog.md` to the committed state: `desktop_app/` exists; REQ-12213 partially implemented (capability delivered by ET-056, end-to-end closure pending F-1); implementation and test locations recorded; review identifiers IR-049 / IR-050 / IR-051 recorded. This cannot be done by ET-056 (already committed and immutable) nor by this read-only review.
- **C2** — A governance decision resolves the EDS-ET-001 Work Order format drift: either an addendum bringing ET-055/ET-056 Work Orders' missing fields on record (the `tasks/ET-041-evidence-correction-addendum.md` precedent applies), or an explicit, recorded amendment accepting the ET-047+ Work Order format as the current standard. ET-057 must not repeat the drift unresolved.

Neither condition implies any rework of `desktop_app/resource_locator.py` or its tests. On implementation and test grounds alone this work would be `Approved`.

## 17. ET-056 Closure Recommendation

**Close ET-056 as delivered, subject to C1 and C2.** The commit is a clean, scope-conformant, fully-tested addition that implements what REQ-12213 and ADR-0012 D7 require of a Resource Locator, with no defect found under independent re-execution. Do not reopen, revert, or amend the commit: both outstanding conditions concern governance records external to it, and both are satisfiable by a separate GOV item without touching committed code. Neither the IR-050 independence limitation nor the environment-conditional skip is a reason to withhold closure of a correct implementation.

## 18. Push / Tag / Release Readiness

**Not ready — do not push, tag, or publish.**

| Gate | State |
|---|---|
| Local branch | `main` ahead 4 / behind 0 vs `origin/main`; the four commits are unpushed and no push authorization exists |
| Governance record currency | **Fails** — C1 outstanding (§12) |
| REQ-12213 end-to-end | **Fails** — F-1 outstanding; a v0.3.0 binary built today would not resolve `config/` at runtime (§6, A-1) |
| ADR-0012 D12 binary-asset Release Gate | Not yet defined; explicitly deferred to the v0.3.0 Release Candidate work |
| REQ-12214 SHA-256 checksum | Not produced |
| REQ-12215 Windows 11 smoke test | Not performed (no binary exists) |
| REQ-12216 offline security review of packaging-time dependencies | Not performed |
| REQ-12217 unsigned-binary / SmartScreen disclosure | Not authored |
| Tags | `v0.2.0` still points at `e8e906ec…`, unchanged; no new tag created |

## 19. Files Changed

This review added exactly one file and modified none:

```
?? tasks/IR-051-et-056-desktop-resource-locator-closure-review.md
?? wheelhouse/
```

`git diff --check` → clean. `git diff --stat` → empty (no tracked file modified). Not committed, per instruction.

## 20. Final Repository Status

| Item | Value |
|---|---|
| HEAD | `e524ece55fdec6102fda14524bfa0553d60d54cb` (unchanged by this review) |
| Branch | `main`, ahead 4 / behind 0 vs `origin/main` |
| Working tree | `?? tasks/IR-051-et-056-desktop-resource-locator-closure-review.md`, `?? wheelhouse/` |
| Modified tracked files | None |
| Commits / pushes / tags / releases created | None |
| `wheelhouse/` | Untouched — not entered, read, hashed, staged, or committed |
| ET-057 | Not started, no artifact created |

## Traceability

IR-051 (this review); ET-056; IR-050; ET-055; ET-054; ADR-0012 D1/D6/D7/D8/D12 (Accepted); RCR-007 (Approved); GOV-008 (Complete); IR-048; IR-049; REQ-12211, REQ-12213, REQ-12202, REQ-12203, REQ-12204, REQ-12212, REQ-12214..12217, REQ-12219; EDS-ET-001, EDS-IR-001, EDS-TRACE-001, EDS-RUNTIME-001.
