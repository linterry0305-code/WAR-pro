# ET-064 - Requirements Catalog Version-Guard Test Remediation (Work Order)

## 1. Identifier and status

| Field | Value |
|---|---|
| Status | **Authorized** — this session's own governing instruction is the authorization source: it names the exact defect (a long-standing failing test hardcoding a stale Catalog version string), the exact remediation boundary (`tests/test_desktop_app_shell_validation_workflow.py` only, plus this ET-064 Work Order/Execution Record and a session-level review), and an explicit Prohibited list. Not a Repository-resident artifact. |
| Date | 2026-08-03 |
| Identifier | **ET-064** — `git ls-files "tasks/ET-064*"` returned no hit before this file was created; unclaimed. Highest prior ET is ET-063 (`9894068d38044ebb1c5b1e10f44880747f64fee9`). |
| Governing process | `spec/governance/requirement-change-process.md` (GOV-003) |
| Trigger | A pre-existing, disclosed, non-blocking test failure carried forward and independently re-confirmed by IR-080 §14 (Finding 3, Informational) and IR-081 §14/§15 (Informational 2): `tests/test_desktop_app_shell_validation_workflow.py::test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1` fails because it asserts `"| Version | 1.14.0 |"` is present in the Requirements Catalog, which is now at `1.19.0`. |
| Baseline at authoring | Root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `9cae2de6fad05b94cb05db1d4ea12d00cfb51c49` (IR-081); parent `f639a0ef54ffca4d88afe0760eea15daa9274d58` (GOV-017); ahead 36 / behind 0 vs `origin/main`; untracked: `wheelhouse/` only; `git status --short` and `git diff --check` both clean before this cycle's own writes. |
| Type | **Test Remediation, not Requirement Reconciliation, not Runtime Development.** No production code, no Catalog/Matrix content change, no Requirement ID touched, no REQ state advanced. |

## 2. Objective

Repair exactly one long-standing, disclosed, non-blocking test defect: the ET-061-R1-era governance version-guard test in `tests/test_desktop_app_shell_validation_workflow.py` asserts a snapshot of the Repository's present-day state (a fixed Catalog version string and fixed "not implemented" text) instead of the invariant it was actually designed to prove — that ET-061-R1's own commit did not modify the Requirements Catalog or the Traceability Matrix. Restore full-regression green without weakening, deleting, or skipping the test, and without touching the Catalog or Matrix.

**Nothing else.** No Catalog/Matrix content change, no new feature, no Security review, no SBOM, no Release Candidate, no push/tag/Release, no broader refactor of `test_desktop_app_shell_validation_workflow.py`, no fix for unrelated warnings/skips, no reopening of ET-061-R1.

## 3. Authorization boundary

Confined to exactly: `tests/test_desktop_app_shell_validation_workflow.py`, this Work Order, its Execution Record, and one session-level review record (IR-082), consistent with this Repository's own established two-tier review discipline for every prior ET (ET-061 → IR-068; ET-061-R1 → IR-071; ET-062 → IR-074; ET-063 → IR-078). **Forbidden**: `desktop_app/**`, any other file under `tests/**`, `desktop_app.spec`, `evidence/**`, `decision/**`, `committee/**`, `reports/**`, `war_pro/**`, `adr/**`, `tasks/RCR-*`, `pyproject.toml`, `wheelhouse/**`, `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, any Security/SBOM/Release Candidate/checksum/signing/version-bump/push/tag/GitHub Release artifact, and every pre-existing committed ET/IR/GOV document — explicitly including ET-061-R1 Work Order/Execution Record, IR-070, IR-071, IR-072, GOV-013, IR-073, GOV-016, IR-080, GOV-017, IR-081 — all sealed, must not be edited. No `git reset`, `rebase`, `amend`, or history rewrite of any kind is authorized.

## 4. Failure reproduction (independently re-run before any edit)

```
.venv\Scripts\python.exe -m pytest -q tests/test_desktop_app_shell_validation_workflow.py::test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1
```
1 failed. `AssertionError: assert '| Version | 1.14.0 |' in '...'` at `tests/test_desktop_app_shell_validation_workflow.py:2167` (pre-edit line number).

```
.venv\Scripts\python.exe -m pytest -q
```
556 passed, 1 failed, 7 skipped, 2 warnings — the single failure is the one above. No other failure found.

```
.venv\Scripts\python.exe -m pip check
```
`No broken requirements found.`

```
git diff --check
```
Clean, exit 0.

Independently confirmed the Catalog's current `Document ID | DOC-004` metadata table reads `| Version | 1.19.0 |`. Independently confirmed the test's other two assertions (`"REQ-12212, and REQ-12214..12217 remain **not implemented**"` in both the Catalog and the Matrix) are **also** absent from the current files — the failure is not limited to the version string alone; all three literal-snapshot assertions in the function are stale.

## 5. ET-061-R1 commit-object reconstruction

Independently re-derived, not accepted from any prior document's prose:

| Check | Independent finding |
|---|---|
| ET-061-R1 commit identity | `git log --oneline --all \| grep -i et-061` → `5f2c4c4 fix(desktop): preserve export state and correct ET-061 evidence`. Full SHA via `git rev-parse 5f2c4c4` → `5f2c4c43eec99f18f4c0fda40515f2146909d17d`. Cross-checked against the sealed IR-072 §"Object under review" / "HEAD (full SHA)" — matches exactly. |
| ET-061-R1 parent | `git rev-parse 5f2c4c4~1` → `61c7c469e49b786d87e97bb1c522e6335201c985`. Cross-checked against IR-072 "HEAD parent" — matches exactly. |
| Files changed by the ET-061-R1 commit itself | `git diff-tree --no-commit-id --name-status -r 5f2c4c4`: `desktop_app/shell/main_window.py` (M), `desktop_app/shell/run_controller.py` (M), ET-061-R1 WO/ER (A), ET-061 Execution Record (M, Correction Addendum only), IR-071 (A), `tests/test_desktop_app_shell_validation_workflow.py` (M). |
| Does the ET-061-R1 commit touch the Catalog or the Matrix? | **No.** `git diff-tree --no-commit-id --name-only -r 5f2c4c4 \| grep -iE "catalog\|matrix"` returns no match. Independently confirmed by the commit's own message: "AnalysisService, ExportService, ResourceLocator, composition.py, ADR-0012, RCR-007, the Requirements Catalog and the Traceability Matrix are all unmodified." |
| What did ET-061-R1's own Work Order require? | C-G4 (verbatim): "The Requirements Catalog and Traceability Matrix must be **byte-identical** before and after." Not "must remain at version 1.14.0 forever." |
| What did ET-061-R1's own Execution Record verify? | A-9: "Catalog and Matrix byte-identical" — verified via `git hash-object`, blob hashes `842bbaf...` (Catalog) and `2fdbfdd...` (Matrix), each confirmed unchanged **relative to that cycle's own pre-commit baseline**, not pinned to any specific future value. |

**This cycle's own determination: the historical invariant is commit-scoped (ET-061-R1's own commit left these two files untouched), not version-pinned. The failing test encoded the accidental value that happened to be true at that moment, not the actual rule.**

## 6. Original test intent vs. current (incorrect) implementation

| | Original governance intent | Current (broken) implementation |
|---|---|---|
| What should be proven | ET-061-R1's own commit did not modify the Requirements Catalog or the Traceability Matrix; ET-061-R1's authorized-file boundary (C-G4) was not breached. | The Repository's present-day Catalog and Matrix files still equal their 2026-07-30 ET-061-R1-era content, forever. |
| Subject under test | Two specific, immutable Git commit objects (`61c7c469...` and `5f2c4c43...`). | The current working-tree files on disk, read via `Path.read_text`. |
| Expected lifetime | Valid indefinitely — commit objects never change. | Breaks on every legitimate future Catalog/Matrix update (as it in fact did, at GOV-013, and would again at every GOV-0XX cycle since). |
| Correct failure mode | Fails only if ET-061-R1's own commit is ever shown (by a future, incorrect reading) to have touched these files — which cannot happen, since the commit is immutable. | Fails on schedule, every time governance legitimately advances the Catalog/Matrix version — a false positive on the very cycles the Repository's own process (GOV-003) authorizes. |

## 7. Chosen remediation design

Replace the three snapshot-content assertions with two commit-object-scoped checks, both operating on the immutable pair `ET_061_R1_PARENT = 61c7c469e49b786d87e97bb1c522e6335201c985` / `ET_061_R1_COMMIT = 5f2c4c43eec99f18f4c0fda40515f2146909d17d` (both hardcoded as module-level constants, both independently re-derived in §5 above, both cross-checked against the sealed IR-072's own "Object under review" / "HEAD" / "HEAD parent" fields — not invented, not taken from working-tree state):

1. **Byte-identity check** — for each of the Requirements Catalog and the Traceability Matrix, `git rev-parse <rev>:<path>` (a read-only blob-SHA lookup that never touches the working tree or the index) is run once against `ET_061_R1_PARENT` and once against `ET_061_R1_COMMIT`; the two blob SHAs must match. This is the direct, immutable equivalent of ET-061-R1's own A-9 `git hash-object` check, but expressed against fixed historical revisions instead of "current working tree vs. some remembered value."
2. **No-forward-reference check** — for each file, `git show <ET_061_R1_COMMIT>:<path>` (read-only) retrieves the file's text *as it existed at that commit*, and asserts the literal string `"ET-061-R1"` is absent from that historical text. This preserves the original function's second sub-check (which also silently broke the same way — the current, present-day Catalog and Matrix legitimately mention "ET-061-R1" many times, added by GOV-016/GOV-017's later reconciliation text), but re-scopes it to the same immutable commit instead of the present-day file.

Both checks use only `subprocess.run(["git", ...], cwd=ROOT, capture_output=True, text=True)` with an explicit `assert result.returncode == 0` and a message including `stderr`, so a Git-level failure (missing object, corrupted repo, etc.) fails loudly and specifically rather than silently passing or producing an opaque error.

No new test file was created. A small, disclosed, test-only helper pair (`_git_blob_sha`, `_git_show_text`) was added directly inside `tests/test_desktop_app_shell_validation_workflow.py`, next to the existing `_et_061_execution_record` governance helper in the same "Governance evidence integrity" section — this Repository's test suite has no pre-existing git-invoking abstraction to reuse (independently confirmed: `grep -r "subprocess\|git diff\|git show\|hash-object" tests/` finds no such helper anywhere), and the check is inherently commit-object-based, so a minimal in-file helper is the smallest change that correctly expresses the invariant without introducing a new file.

The test function's own name, `test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1`, was **kept unchanged**: it already accurately describes the corrected implementation ("untouched by ET-061-R1" — i.e., by ET-061-R1's own commit), and the exact identifier is cited verbatim across 19 sealed governance documents (IR-073 through IR-081) as the disclosed name of this known failure; renaming it would not improve clarity enough to justify breaking that historical cross-reference trail. The docstring was rewritten to state the corrected invariant explicitly.

## 8. Why version-bump replacement was rejected

Changing `"| Version | 1.14.0 |"` to `"| Version | 1.19.0 |"` (or the two "not implemented" strings to their current text) was considered and rejected: it would make the test pass today but fail again at the very next legitimate Catalog/Matrix version bump (GOV-018 onward), reproducing the identical defect one version later. It would also continue testing the wrong thing — the Repository's present-day state, which GOV-003 explicitly authorizes future GOV cycles to change — rather than ET-061-R1's own, permanently fixed, commit-scoped behavior. A version-bump fix is not a remediation of the root cause; it is a deferral of the same failure to the next governance cycle.

## 9. Prohibited outcomes (explicit, per governing instruction)

Deletion, `skip`/`xfail`, a vacuous always-true assertion, mocking Git evidence instead of querying real commit objects, editing the Catalog or Matrix to fit the test, editing ET-061-R1's sealed documents, or any Git history rewrite — none of these was performed. §7 above documents the actual fix applied.

## 10. Validation commands

```
git status --short
git diff --check
.venv\Scripts\python.exe -m pytest -q tests/test_desktop_app_shell_validation_workflow.py::test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1
.venv\Scripts\python.exe -m pytest -q tests/test_desktop_app_shell_validation_workflow.py
.venv\Scripts\python.exe -m pytest -q
.venv\Scripts\python.exe -m pip check
```

## 11. Definition of Done

1. Failure independently reproduced before any edit (§4).
2. ET-061-R1 commit and parent independently re-derived and cross-checked against the sealed IR-072 (§5).
3. Root cause documented as commit-scoped-vs-version-pinned, not "stale string" alone (§6).
4. Remediation implemented as commit-object-scoped assertions, not a version-string swap (§7–§8).
5. Target test passes; `tests/test_desktop_app_shell_validation_workflow.py` in full passes; full regression shows the identical passed/skipped/warning count plus one, and zero failures.
6. `pip check` and `git diff --check` both clean.
7. Only `tests/test_desktop_app_shell_validation_workflow.py` modified; Catalog, Matrix, production code, and every sealed ET/IR/GOV document byte-identical to HEAD after this work.
8. A session-level review (IR-082) independently checks the fix is not a disguised hardcoded value, genuinely tests the ET-061-R1 commit boundary, does not depend on current HEAD, cannot false-positive on missing Git metadata, and does not block future legitimate Catalog/Matrix updates.
9. No release-readiness claim made.
10. At most one local commit, containing only this Work Order, its Execution Record, IR-082, and the test file, subject `test(et-064): repair ET-061-R1 governance boundary assertion`. No push, no tag, no reset, no rebase, no amend, `wheelhouse/` not staged.

## Traceability

ET-064 (this Work Order); trigger: IR-080 §14 Finding 3 (Informational) and IR-081 §14/§15 Informational 2, both citing the same disclosed, pre-existing failure; **ET-061-R1** (`5f2c4c43eec99f18f4c0fda40515f2146909d17d`, unmodified — the commit whose own boundary this cycle tests, not reopened) and its parent `61c7c469e49b786d87e97bb1c522e6335201c985` (ET-061); **IR-072** (organization-independent review of ET-061-R1, unmodified — the sealed source of both cross-checked SHAs); ET-061-R1 Work Order (C-G4, unmodified) and Execution Record (A-9, unmodified); Requirements Catalog (DOC-004 v1.19.0, **unmodified by this cycle**); Traceability Matrix (**unmodified by this cycle**); GOV-013 through GOV-017 (the legitimate reconciliation cycles this remediation stops penalizing, unmodified); Security/SBOM, Release Candidate, checksum publication, code signing, push, tag, GitHub Release (not started, not authorized, out of scope).
