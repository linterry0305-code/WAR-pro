# ET-064 - Requirements Catalog Version-Guard Test Remediation (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/ET-064-requirements-catalog-version-guard-test-remediation-work-order.md` |
| Date | 2026-08-03 |
| Baseline | HEAD `9cae2de6fad05b94cb05db1d4ea12d00cfb51c49` (IR-081) |
| Remediates | `tests/test_desktop_app_shell_validation_workflow.py::test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1` |
| Does **not** touch | Requirements Catalog, Traceability Matrix, production code (`desktop_app/**`), any other test file, ET-061-R1 or any other sealed ET/IR/GOV document, ADR, RCR, `pyproject.toml`, `wheelhouse/` |

## 1. Repository reconstruction — independently re-performed

| Check | Observed | Result |
|---|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` | Match |
| Branch | `main` | Match |
| HEAD before this cycle's own writes | `9cae2de6fad05b94cb05db1d4ea12d00cfb51c49` (IR-081) | Match |
| HEAD parent | `f639a0ef54ffca4d88afe0760eea15daa9274d58` (GOV-017) | Match |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` | — |
| Ahead / behind | 36 / 0 | — |
| Tags | `v0.1.0`, `v0.2.0` | No unexpected tag |
| `git status --short` before this cycle's writes | `?? wheelhouse/` only | Match |
| Staged files | None | Match |
| Unstaged tracked modifications | None | Match |
| `git diff --check` | Clean, exit 0 | Match |
| `tasks/ET-064*`, `tasks/IR-082*` | None existed | Unclaimed |

**No unsafely-attributable tracked modification found. No Stop Condition triggered.**

## 2. Failure reproduction (before any edit)

```
.venv\Scripts\python.exe -m pytest -q tests/test_desktop_app_shell_validation_workflow.py::test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1
```
```
F
FAILED tests/test_desktop_app_shell_validation_workflow.py::test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1
AssertionError: assert '| Version | 1.14.0 |' in '\ufeff# DOC-004 ... v0.3.0 remains **not release-ready**. |\n\n\n\n\n'
  at tests/test_desktop_app_shell_validation_workflow.py:2167
1 failed in 0.25s
```

```
.venv\Scripts\python.exe -m pytest -q
```
`556 passed, 1 failed, 7 skipped, 2 warnings` — the failure above is the only one. No other hidden failure found.

```
.venv\Scripts\python.exe -m pip check
```
`No broken requirements found.`

```
git diff --check
```
Clean, exit 0.

**Catalog current version, independently confirmed:** `| Version | 1.19.0 |` (`spec/04-requirements-catalog.md`, Document Metadata table).

**Matrix relevant text, independently confirmed:** the string `"REQ-12212, and REQ-12214..12217 remain **not implemented**"` (the test's second/third assertion target) is absent from both the current Catalog and the current Matrix — `python -c "... 'REQ-12212, and REQ-12214..12217 remain **not implemented**' in text ..."` returns `False` for both files. **All three literal-snapshot assertions in the original test function are stale, not only the version string.**

**Was the failure actually caused by the hardcoded `1.14.0`?** Yes — it is the first of the three assertions and the one that raises, since Python's plain `assert` statements execute sequentially and stop at the first failure.

**Other hidden failures?** None found — full regression before remediation showed exactly one failure.

## 3. ET-061-R1 commit-object reconstruction

See Work Order §5 for the full independent re-derivation. Summary of the two immutable references used by the fix:

| Constant | Value | Cross-check |
|---|---|---|
| `ET_061_R1_COMMIT` | `5f2c4c43eec99f18f4c0fda40515f2146909d17d` | Matches sealed IR-072 "Object under review" / "HEAD (full SHA)" |
| `ET_061_R1_PARENT` | `61c7c469e49b786d87e97bb1c522e6335201c985` | Matches sealed IR-072 "HEAD parent" |

`git diff-tree --no-commit-id --name-only -r 5f2c4c4 | grep -iE "catalog|matrix"` — no match, independently confirmed the ET-061-R1 commit itself never touches either file.

## 4. Remediation applied

`tests/test_desktop_app_shell_validation_workflow.py`:

1. Added `import subprocess` to the module's import block.
2. Added two module-level constants, `ET_061_R1_COMMIT` and `ET_061_R1_PARENT`, with a comment citing IR-072 as the sealed source both SHAs were cross-checked against.
3. Added two small, disclosed, test-only, read-only helpers next to the existing `_et_061_execution_record` governance helper:
   - `_git_blob_sha(rev, path)` — `git rev-parse <rev>:<path>`, asserts `returncode == 0` with a message including `stderr`.
   - `_git_show_text(rev, path)` — `git show <rev>:<path>`, same failure-mode discipline.
4. Rewrote `test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1`'s body (name unchanged — see Work Order §7 for why) to:
   - Compare `_git_blob_sha(ET_061_R1_PARENT, path)` against `_git_blob_sha(ET_061_R1_COMMIT, path)` for both the Catalog and the Matrix, asserting equality with a message naming the file, the two blob SHAs, and the governing C-G4/A-9 clauses.
   - Assert `"ET-061-R1"` is absent from `_git_show_text(ET_061_R1_COMMIT, path)` for both files (the historical text at that exact commit, not the present-day file).
   - Extended docstring stating the corrected invariant and why it will not break on future legitimate Catalog/Matrix updates.

No Catalog, Matrix, production code, or sealed document was edited. No new file was created beyond this Work Order, this Execution Record, and the session-level review (IR-082, §7 below).

## 5. Files changed

| File | Action |
|---|---|
| `tests/test_desktop_app_shell_validation_workflow.py` | Modified — `import subprocess` added; two constants and two helpers added; one test function's body and docstring rewritten; name unchanged |
| `tasks/ET-064-...-work-order.md` | Created |
| `tasks/ET-064-...-execution-record.md` | Created (this file) |
| `tasks/IR-082-...md` | Created (session-level review, §7) |

`git diff --name-only` (post-edit, pre-commit) → `tests/test_desktop_app_shell_validation_workflow.py` only. No Catalog, Matrix, `desktop_app/**`, ADR, RCR, or `pyproject.toml` entry appears.

## 6. Validation commands and results (after remediation)

```
.venv\Scripts\python.exe -m pytest -q tests/test_desktop_app_shell_validation_workflow.py::test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1
```
`1 passed in 0.34s`

```
.venv\Scripts\python.exe -m pytest -q tests/test_desktop_app_shell_validation_workflow.py
```
`88 passed in 0.62s` — same case count as before remediation (88 cases in this module both before and after; the fixed function was already counted, its body changed, not its presence).

```
.venv\Scripts\python.exe -m pytest -q
```
`557 passed, 7 skipped, 2 warnings in 2.25s` — **0 failed.** Before: 556 passed / 1 failed / 7 skipped / 2 warnings. After: 557 passed / 0 failed / 7 skipped / 2 warnings. The delta is exactly +1 passed / -1 failed; no other count moved. **No new failure introduced.**

```
.venv\Scripts\python.exe -m pip check
```
`No broken requirements found.`

```
git diff --check
```
Clean, exit 0 (a benign `LF will be replaced by CRLF` autocrlf notice on the modified test file is a warning, not an error, and does not affect the exit code).

```
git status --short
```
` M tests/test_desktop_app_shell_validation_workflow.py`, `?? tasks/ET-064-...-work-order.md`, `?? tasks/ET-064-...-execution-record.md`, `?? tasks/IR-082-...md` (pre-commit), plus pre-existing `?? wheelhouse/`.

## 7. Session-level review (IR-082)

Performed within this session, independently of the implementation steps above (§7 of this record summarizes; full record is `tasks/IR-082-et-064-requirements-catalog-version-guard-test-remediation-session-level-review.md`). Explicitly disclosed as **session-level**, not organization-independent — this session both implemented and reviewed the fix.

Checklist and result (full reasoning in IR-082):

| Question | Result |
|---|---|
| Is the fix merely another hardcoded value? | **No** — hardcoded values are now two immutable *commit SHAs* (never subject to legitimate future change), not a mutable version string. |
| Does it genuinely test the ET-061-R1 commit boundary? | **Yes** — directly compares blob SHAs between the commit and its parent for both files. |
| Does it depend on current HEAD? | **No** — both revisions are fixed SHAs, never `HEAD` or a relative ref. |
| Can it false-positive if Git metadata is missing? | **No** — every subprocess call asserts `returncode == 0` with an explicit message; a missing object fails loudly. |
| Does it block future legitimate Catalog/Matrix updates? | **No** — it never reads the present-day Catalog/Matrix content, only two fixed historical blobs. |
| Were any out-of-scope files touched? | **No** — `git diff --name-only` confirms only the one authorized test file. |
| Any release-readiness overclaim? | **No** — none made anywhere in ET-064's own documents. |

**No Defect found. No further correction required before closing this cycle.**

## 8. Remaining warnings／skips

Unchanged by this cycle — 7 skipped, 2 warnings, identical in nature and count to the pre-remediation baseline (§2 above): the 2 warnings are the pre-existing `jsonschema.RefResolver` `DeprecationWarning` in `tests/test_knowledge_repository_runtime.py`; the 7 skips are pre-existing, opt-in-gated cases unrelated to this remediation (e.g. `ET062_RUN_PYINSTALLER_BUILD`-gated real-build tests). This cycle does not investigate or alter either.

## 9. Release-readiness boundary

This cycle makes **no** release-readiness claim. It does not claim v0.3.0 is release-ready, does not claim any Release Blocker is discharged, does not claim Catalog governance is complete, and does not claim Security review or SBOM work has occurred. This is a test-infrastructure repair only: it removes a false, schedule-driven failure from full regression without changing any Requirement, Release Blocker, or governance document's substantive content.

## 10. Final status

```
Complete
```

## Traceability

ET-064 (this record); ET-064 Work Order (Authorized, unedited); trigger: IR-080 §14 Finding 3, IR-081 §14/§15 Informational 2 (both unmodified); **ET-061-R1** (`5f2c4c43eec99f18f4c0fda40515f2146909d17d`, unmodified) and parent `61c7c469e49b786d87e97bb1c522e6335201c985` (ET-061, unmodified); **IR-072** (unmodified, the sealed cross-check source for both SHAs); Requirements Catalog (DOC-004 v1.19.0, **unmodified by this cycle**); Traceability Matrix (**unmodified by this cycle**); IR-082 (session-level review of this cycle, no Defect found); Security/SBOM, Release Candidate, checksum publication, code signing, push, tag, GitHub Release (not started, not authorized, out of scope).
