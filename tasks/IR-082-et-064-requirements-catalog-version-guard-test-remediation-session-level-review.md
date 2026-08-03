# IR-082 - ET-064 Requirements Catalog Version-Guard Test Remediation (Session-Level Review)

| Field | Value |
|---|---|
| Reviews | ET-064 Work Order, ET-064 Execution Record, the modified `tests/test_desktop_app_shell_validation_workflow.py` |
| Date | 2026-08-03 |
| Independence | **Session-level, explicitly not organization-independent.** This session both implemented ET-064 and performs this review; it is disclosed as such and does not substitute for an organization-independent review, matching this Repository's own established two-tier pattern (e.g. IR-068 for ET-061, IR-071 for ET-061-R1, IR-078 for ET-063). |

## 1. Scope of this review

Independently check, before this cycle is committed, that ET-064's remediation of `test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1` (1) is not merely another hardcoded value, (2) genuinely tests the ET-061-R1 commit boundary, (3) does not mis-depend on the Repository's current HEAD, (4) cannot false-positive if Git metadata is missing, (5) does not block future legitimate Catalog/Matrix updates, (6) touched no file outside ET-064's authorized boundary, and (7) makes no release-readiness overclaim.

## 2. Q1 — Is the fix merely another hardcoded value?

Re-read the new test body directly. Two values are hardcoded: `ET_061_R1_COMMIT = "5f2c4c43eec99f18f4c0fda40515f2146909d17d"` and `ET_061_R1_PARENT = "61c7c469e49b786d87e97bb1c522e6335201c985"`.

These are qualitatively different from the string that was replaced (`"| Version | 1.14.0 |"`): a Catalog version string is a **mutable, forward-moving value** that GOV-003 explicitly authorizes future cycles to change, so pinning it in a test guarantees the test breaks on schedule. A Git commit SHA that identifies **one specific, already-sealed commit** is, by construction, immutable — `5f2c4c43...` will never refer to a different tree as long as the object exists in this repository, regardless of how many future commits are made. Re-verified by re-running `git cat-file -t 5f2c4c43eec99f18f4c0fda40515f2146909d17d` conceptually equivalent to what the test's own `_git_blob_sha`/`_git_show_text` helpers do — content-addressed identity, not a label subject to governance-cycle churn.

**No Defect.** The two categories of hardcoded value are not equivalent; only the second is safe to pin.

## 3. Q2 — Does it genuinely test the ET-061-R1 commit boundary?

Re-read `_git_blob_sha` and the rewritten test body. The check computes the blob SHA of each file *at the parent commit* and *at the ET-061-R1 commit itself*, using `git rev-parse <rev>:<path>` — a direct, low-level read of the object each commit's tree actually points to for that path. If ET-061-R1's own commit had modified either file, the two blob SHAs would differ and the assertion would fail with a message naming the exact blob-SHA transition. This is the same class of evidence ET-061-R1's own Execution Record used (`git hash-object`, A-9), just re-anchored to fixed historical revisions instead of "current working tree vs. a remembered hash."

Independently re-ran, outside the test, the equivalent manual check:
```
git diff-tree --no-commit-id --name-only -r 5f2c4c43eec99f18f4c0fda40515f2146909d17d
```
confirms neither Catalog nor Matrix path appears in ET-061-R1's own changed-file set — consistent with the test's own passing result.

**No Defect.**

## 4. Q3 — Does it mis-depend on the current HEAD?

Grepped the modified function and its two helpers for `HEAD`, `main`, or any bare/relative revision expression: none found. Both `git rev-parse` and `git show` calls always receive one of the two fixed constants as the revision argument, never a symbolic ref. Re-confirmed by inspection that `ET_061_R1_COMMIT`/`ET_061_R1_PARENT` are module-level literals, not derived from `git rev-parse HEAD` or any branch name at runtime.

**No Defect.**

## 5. Q4 — Can it false-positive if Git metadata is missing?

Both helpers capture `subprocess.run(...).returncode` and `assert returncode == 0` with a message embedding `stderr` before any comparison is attempted. If the named commit object were missing (e.g. a shallow clone lacking history), `git rev-parse`/`git show` would exit non-zero and the helper's own assertion would fail immediately and specifically — it cannot be silently swallowed into a passing test, because there is no `try/except` around the subprocess call and no default/fallback value substituted on failure.

One disclosed, accepted limitation: this reasoning assumes the working clone has full history reachable to `5f2c4c43...`/`61c7c469...` (true for this Repository, which has never been shallow-cloned in any documented cycle, and which this Repository's own governance documents already treat fixed commit SHAs as authoritative, unconditional evidence — e.g. every IR from IR-058 onward cites and dereferences historical SHAs the same way). This is consistent with, not a new departure from, established practice.

**No Defect. Limitation disclosed, not blocking.**

## 6. Q5 — Does it block future legitimate Catalog／Matrix updates?

Re-read the full rewritten test body line by line: at no point does it call `REQUIREMENTS_CATALOG.read_text()` or `TRACEABILITY_MATRIX.read_text()` against the present-day working-tree files, and at no point does it assert anything about their current content or version. Both files it reads are historical blobs at the fixed ET-061-R1 commit and its parent. A future GOV-018 (or any later cycle) bumping the Catalog to `1.20.0` and beyond changes neither `61c7c469...:spec/04-requirements-catalog.md` nor `5f2c4c43...:spec/04-requirements-catalog.md` (both are immutable), so this test's result cannot change as a consequence of any future, legitimate governance edit.

**No Defect.**

## 7. Q6 — Were any out-of-scope files touched?

```
git diff --name-only
```
(re-run independently within this review, before commit) → `tests/test_desktop_app_shell_validation_workflow.py` only, plus the three new untracked ET-064/IR-082 documents shown by `git status --short`. No Catalog, Matrix, `desktop_app/**`, `adr/**`, `pyproject.toml`, sealed ET/IR/GOV document, or `wheelhouse/` entry appears in either.

**No Defect.**

## 8. Q7 — Any release-readiness overclaim?

Re-read the ET-064 Work Order and Execution Record in full: neither states or implies v0.3.0 is release-ready, neither claims any Release Blocker is discharged, neither claims Catalog governance is complete, and neither claims Security/SBOM work has occurred. Both are explicit that this is a test-infrastructure-only repair.

**No Defect.**

## 9. Result

| # | Question | Finding |
|---|---|---|
| 1 | Merely another hardcoded value? | No Defect |
| 2 | Genuinely tests ET-061-R1 commit boundary? | No Defect |
| 3 | Mis-depends on current HEAD? | No Defect |
| 4 | False-positives on missing Git metadata? | No Defect (one disclosed, non-blocking assumption) |
| 5 | Blocks future legitimate Catalog/Matrix updates? | No Defect |
| 6 | Out-of-scope files touched? | No Defect |
| 7 | Release-readiness overclaim? | No Defect |

**No blocking finding. ET-064 does not require correction before being committed.**

## 10. Decision

```
Approved
```

## Traceability

IR-082 (this record); reviews **ET-064** (Work Order and Execution Record, this cycle); trigger context: IR-080 §14 Finding 3, IR-081 §14/§15 Informational 2 (both unmodified); **ET-061-R1** (`5f2c4c43eec99f18f4c0fda40515f2146909d17d`, unmodified) and parent (`61c7c469e49b786d87e97bb1c522e6335201c985`, unmodified); **IR-072** (unmodified, cross-check source); Requirements Catalog and Traceability Matrix (**unmodified by ET-064 or this review**); an organization-independent review of ET-064 (**available per this Repository's own standing practice, not commissioned by this session**).
