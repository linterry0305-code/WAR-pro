# IR-083 — Organization-Independent Review of ET-064 Requirements Catalog Version-Guard Test Remediation

| Field | Value |
|---|---|
| Status | **Approved** |
| Date | 2026-08-03 |
| Review type | Organization-independent review of ET-064 (source level) |
| Object under review | ET-064 Work Order, ET-064 Execution Record, commit `a28d8e2a46370c03a98abfa9ef0402b811ca7efb` |
| Supporting evidence treated as input, not authority | IR-082 (self-disclosed non-independent, session-level review of ET-064) |

## 1. Review identity and purpose

This review independently verifies ET-064's remediation of the single, disclosed, non-blocking failure in `tests/test_desktop_app_shell_validation_workflow.py::test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1`, following this Repository's own established two-tier discipline (session-level review, then organization-independent review) applied to every prior implementation-type Engineering Task in this chain (ET-061/IR-068/IR-070; ET-061-R1/IR-071/IR-072; ET-062/IR-074/IR-075; ET-063/IR-078/IR-079). IR-082 is the tier-1 (session-level) review this record supplies the tier-2 (organization-independent) counterpart to.

## 2. Organization-independence disclosure

| Question | Answer |
|---|---|
| Fresh session, no transcript continuity with ET-064's authoring, execution, or IR-082? | **Yes.** No memory of, and no transcript continuity with, the session that authored the ET-064 Work Order, executed it, wrote its Execution Record, or wrote IR-082. |
| Did this reviewer participate in ET-064's authoring, authorization, execution, or IR-082? | **No.** Commit `a28d8e2a4` and every task document under review were encountered only as objects under review. |
| Did this reviewer create the ET-064 commit? | **No.** |
| Was any Completion Summary, memory, or prior-session conclusion relied upon? | **No.** Every fact below was independently re-derived from the Repository, Git objects, and freshly executed tests; leads supplied alongside the review instruction (candidate SHAs, candidate counts) were treated as unverified until independently reproduced. |
| Does this satisfy the Repository's own established organization-independent precedent? | **Yes**, on the same clauses IR-072 (§0) and IR-070 (§2) tested: different working session, no participation in authoring/authorizing/executing/recording/reviewing/committing the object under review. |

**Conclusion: this review is organization-independent by the Repository's own precedent.**

## 3. Repository baseline

Independently re-acquired at the start of this session, before any repository operation:

| Check | Observed |
|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` |
| Branch | `main` |
| HEAD (full SHA) | `a28d8e2a46370c03a98abfa9ef0402b811ca7efb` |
| HEAD subject | `test(et-064): repair ET-061-R1 governance boundary assertion` |
| HEAD parent | `9cae2de6fad05b94cb05db1d4ea12d00cfb51c49` |
| `origin/main` | ahead 37, behind 0 |
| Tags | `v0.1.0`, `v0.2.0` — no unexpected tag |
| `git status --short` | `?? wheelhouse/` only |
| Staged files | None |
| Unstaged tracked modifications | None |
| `git diff --check` | Clean, exit 0 |
| `tasks/IR-083*` | None existed — identifier unclaimed |

**Baseline verdict: internally consistent with the review instruction's own unverified leads; no discrepancy found. Proceeding.**

## 4. ET-064 commit-object review

`git show --name-status a28d8e2a4`, independently enumerated:

| Path | Action |
|---|---|
| `tasks/ET-064-requirements-catalog-version-guard-test-remediation-execution-record.md` | Added |
| `tasks/ET-064-requirements-catalog-version-guard-test-remediation-work-order.md` | Added |
| `tasks/IR-082-et-064-requirements-catalog-version-guard-test-remediation-session-level-review.md` | Added |
| `tests/test_desktop_app_shell_validation_workflow.py` | Modified |

Exactly these four paths — no more, no fewer. Independently confirmed: no `desktop_app/**` (production code), no `spec/04-requirements-catalog.md` (Catalog), no `spec/governance/traceability-matrix.md` (Matrix), no ADR, no RCR, no `pyproject.toml`, no other pre-existing sealed ET/IR/GOV document, and no `wheelhouse/**` entry appears in the commit. The full diff of the test-file change was read directly from the commit object (`git show a28d8e2a4 -- tests/...`), not from the Execution Record's narrative.

**No defect. Authorized-file boundary held.**

## 5. Parent-state failure reconstruction

Rebuilt in an isolated `git worktree --detach` at parent `9cae2de6fad05b94cb05db1d4ea12d00cfb51c49` (created under a scratch path outside the Repository; the primary working tree was never checked out, reset, or modified). Independently confirmed:

- The pre-remediation test function contained three literal-snapshot assertions: `"| Version | 1.14.0 |"` in the Catalog, and `"REQ-12212, and REQ-12214..12217 remain **not implemented**"` in both the Catalog and the Matrix.
- All three were stale: the Catalog's actual version line read `"| Version | 1.19.0 |"`, and the "not implemented" string was absent from both the Catalog and the Matrix.
- Target test at parent state: `1 failed`, failing on the first assertion (`AssertionError: assert '| Version | 1.14.0 |' in ...`) — Python's `assert` executes sequentially and stops at the first failure, so the failure is caused by the stale version string but is not limited to it.
- Full regression at parent state: **`556 passed, 1 failed, 7 skipped, 2 warnings`** — exactly one failure, the one above.

The worktree was removed after evidence collection (`git worktree remove --force`); `git worktree list` and `git status` in the primary repository were confirmed unchanged before and after.

**No defect. Original failure independently reproduced and matches the claimed baseline exactly.**

## 6. ET-061-R1 commit identity

Independently re-derived, not accepted from any prior document's prose:

| Check | Independent finding |
|---|---|
| Commit identity | `git log --oneline --all \| grep -i et-061` → `5f2c4c4 fix(desktop): preserve export state and correct ET-061 evidence`; full SHA via `git rev-parse 5f2c4c4` → `5f2c4c43eec99f18f4c0fda40515f2146909d17d` |
| Parent | `git rev-parse 5f2c4c4~1` → `61c7c469e49b786d87e97bb1c522e6335201c985` |
| Files changed by that commit | `desktop_app/shell/main_window.py` (M), `desktop_app/shell/run_controller.py` (M), ET-061-R1 WO/ER (A), ET-061 ER (M, addendum), IR-071 (A), `tests/test_desktop_app_shell_validation_workflow.py` (M) |
| Does that commit touch the Catalog or Matrix? | **No** — `git diff-tree --name-only -r 5f2c4c4 \| grep -iE "catalog\|matrix"` returns no match |
| Catalog blob, parent vs. ET-061-R1 commit | `842bbaffbba6cbecd03ae4f9b3bd00ce5005e8b3` at both — byte-identical |
| Matrix blob, parent vs. ET-061-R1 commit | `2fdbfdd939f5ee062ac5026b5b4c087f2eaf6e34` at both — byte-identical |
| Cross-check against sealed IR-072 | IR-072 §1 independently records HEAD `5f2c4c43eec99f18f4c0fda40515f2146909d17d` and HEAD parent `61c7c469e49b786d87e97bb1c522e6335201c985` as "Object under review" — matches exactly |
| Cross-check against ET-061-R1's own WO/ER | WO C-G4 ("Catalog and Matrix must be byte-identical before and after") and ER A-9 ("Met — blob hashes unchanged") independently located and read verbatim — matches |

**No defect. ET-061-R1 commit identity and its non-touching of the Catalog/Matrix independently confirmed from primary Git objects.**

## 7. Original test-intent finding

**Correct.** The pre-remediation test conflated two different claims: (a) ET-061-R1's own commit did not modify the Catalog or Matrix — a permanent, commit-scoped fact — with (b) the Repository's present-day Catalog/Matrix files equal their 2026-07-30, ET-061-R1-era content — a claim `spec/governance/requirement-change-process.md` (GOV-003) explicitly authorizes later cycles to break. Independently confirmed the Catalog has since legitimately advanced to `1.19.0` via GOV-013 through GOV-017, none of which ET-064 touches or reopens.

**No defect.**

## 8. Root-cause finding

**No defect.** Snapshot-of-present-state assertions were the actual root cause, not merely "a stale string." Independently confirmed all three original assertions were stale (§5), not only the version literal. The rejected alternative (bump the literal to `1.19.0`) was correctly identified as a deferral, not a fix — it would reproduce the identical failure at the next legitimate Catalog/Matrix version bump.

## 9. Fixed-SHA finding

**No defect.** `ET_061_R1_COMMIT` / `ET_061_R1_PARENT` are content-addressed, immutable Git object identifiers — categorically different from the mutable version string they replace, since a commit SHA can never come to refer to a different tree while the object exists in this repository. Both values were independently re-derived by this session directly from `git log`/`git rev-parse` (§6), not copied from the test source or from IR-072's prose, and match on both sides.

## 10. Git-helper finding

**No defect.** `_git_blob_sha` and `_git_show_text` are read-only (`git rev-parse <rev>:<path>` / `git show <rev>:<path>` touch only the object database, never the working tree or index), never reference `HEAD` or any symbolic/relative ref (confirmed by inspection — both revisions are module-level string literals), and both `assert result.returncode == 0` with a message embedding `stderr`. Independently reproduced the failure mode: `git rev-parse`/`git show` against a missing path or a missing commit object both exit `128`, so a corrupted or incomplete repository fails the assertion loudly and specifically rather than silently passing.

## 11. Blob-SHA comparison finding

**No defect.** `git rev-parse <rev>:<path>` is the correct, minimal read-only primitive for this check. Both the Catalog and Matrix paths, and both the parent and ET-061-R1-commit revisions, are covered. Independently reproduced identical blob SHAs on both sides outside the test (§6) — the assertion cannot pass on divergent content, and cannot false-positive on empty output, since a failed `git rev-parse` call is caught by the `returncode` assertion before any string comparison occurs.

## 12. `_git_show_text` assertion finding

Logically redundant with the blob-SHA check: if the two blobs are byte-identical, any string property that holds of the text at one revision holds at the other, so this check does not add independent verification power beyond §11. It is, however, **not fragile** in the way the original defect was — it reads text from an immutable, already-sealed commit rather than the Repository's present-day files, so it cannot break on any future legitimate Catalog/Matrix update, and it exercises a distinct git code path (`git show` vs. `git rev-parse`) that could in principle catch a defect the other check would miss.

**Classification: Informational.** Not a defect; no remediation required; a future cycle could optionally simplify it away without loss of correctness, but is not obligated to.

## 13. Test-name/docstring finding

**No defect.** The function name `test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1` remains accurate under the corrected implementation — the invariant it proves ("untouched by ET-061-R1[’s own commit]") is unchanged; only the mechanism of proof changed. Independently confirmed 21 sealed task documents (spanning ET-061-R1 through IR-081, plus ET-064's own new documents) cite this exact test name verbatim, supporting the Work Order's stated rationale for retaining it. The docstring was rewritten and independently re-read; it states the corrected, commit-scoped invariant and explains why it will not break on future legitimate Catalog/Matrix updates — consistent with the actual implementation.

## 14. Full-clone assumption finding

Both git helpers assume the working clone has full history reachable to `5f2c4c43...`/`61c7c469...`. No CI workflow exists in this Repository (`.github/**` absent) and no documentation (`README.md`, `SKILL.md`, `docs/**`) states a full-clone contract as a formal environment requirement. This assumption is not newly introduced by ET-064 — it is a pre-existing characteristic of how this Repository's test suite already treats fixed historical commit SHAs as authoritative evidence (established practice since at least IR-058, per IR-082 §5's own citation) — and IR-082 §5 already disclosed it as a "limitation, not blocking." Independently reproduced the failure mode (§10): a missing object produces a loud, named assertion failure, not a false pass.

**Classification: Informational.** Consistent with this Repository's own precedent for this exact category of finding — IR-080 §14 Finding 3 classified the (different but structurally analogous) pre-existing, already-disclosed, non-cycle-introduced Catalog version-guard failure as Informational rather than Observation, on the grounds that it required no dedicated future governance action to close. The same reasoning applies here: no concrete future action is required; a future cycle could optionally document the assumption, but is not obligated to.

## 15. Authorized-boundary finding

**No defect.** Confirmed via direct commit-object inspection (§4): no production code, no Catalog, no Matrix, no ADR, no RCR, no `pyproject.toml`, no other sealed ET/IR/GOV document was touched by ET-064's commit. `wheelhouse/` remains untracked and was not staged or committed by ET-064.

## 16. Targeted and full-regression results

Independently re-executed in this session, current HEAD (`a28d8e2a4`), primary working tree (test execution is read-only with respect to tracked files; `git status --short` before and after was identical):

```
.venv\Scripts\python.exe -m pytest -q tests/test_desktop_app_shell_validation_workflow.py::test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1
```
`1 passed`

```
.venv\Scripts\python.exe -m pytest -q tests/test_desktop_app_shell_validation_workflow.py
```
`88 passed` (entire file)

```
.venv\Scripts\python.exe -m pytest -q
```
`557 passed, 7 skipped, 2 warnings` — **0 failed**.

| | Parent state (`9cae2de6`) | Current HEAD (`a28d8e2a4`) | Delta |
|---|---|---|---|
| Full regression | `556 passed, 1 failed, 7 skipped, 2 warnings` | `557 passed, 7 skipped, 2 warnings` | `+1 passed / -1 failed`; no other count moved |

No `skip`/`xfail` was used to hide the target test — it passed openly, both alone and as part of the full module and full regression.

```
.venv\Scripts\python.exe -m pip check
```
`No broken requirements found.`

```
git diff --check
```
Clean, exit 0.

**No defect. Full regression is genuinely restored to zero failures; nothing was hidden.**

## 17. Ranked findings

| # | Finding | Classification |
|---|---|---|
| 1 | `_git_show_text` assertion is logically redundant with the blob-SHA check (harmless; immutable-commit-scoped, not fragile) | Informational |
| 2 | Full-clone assumption in the git helpers is not documented as a formal environment contract (pre-existing characteristic, already disclosed by IR-082, safe loud-failure mode independently confirmed) | Informational |

No finding rises to Observation, Minor Nonconformance, Major Nonconformance, or Blocking Finding. (Per this Repository's own precedent, IR-080 §14–15: an Observation is reserved for a finding that rests on a judgment call warranting explicit future ratification; neither finding here requires any dedicated future governance action to close.)

## 18. Final Decision

```
Approved
```

No Defect found across any of the fourteen independently re-verified checks (§4–§16). No Condition is opened. No Observation-level finding exists; the two Informational findings above do not, by this Repository's own established taxonomy (§17), warrant `Approved with Observation`.

## 19. Remediation determination

**Not required.** Neither Informational finding blocks this cycle or requires action before ET-064 is considered closed-eligible. A future cycle may, at its own discretion, simplify the `_git_show_text` check or document the full-clone assumption in `README.md`/`SKILL.md`; neither is obligatory.

ET-064 did not modify production code, the Requirements Catalog, the Traceability Matrix, or any sealed ET/IR/GOV record (§4, §15). This review makes **no** release-readiness claim: v0.3.0 remains **not release-ready** as a consequence of this cycle — ET-064 is a test-infrastructure-only repair and does not discharge any Release Blocker, perform any Security/SBOM work, or advance any Requirement.

## 20. Final Git state

```
HEAD:   a28d8e2a46370c03a98abfa9ef0402b811ca7efb (unchanged throughout this review)
Branch: main
Status: ?? wheelhouse/  (only, before this record's own creation)
Staged: none
Unstaged tracked: none
git diff --check: clean, exit 0
Temporary worktree used for parent-state reconstruction (§5): created and removed; no residue confirmed via `git worktree list` and `git status`
```

## Traceability

IR-083 (this record — organization-independent); reviews **ET-064** (Work Order and Execution Record, commit `a28d8e2a46370c03a98abfa9ef0402b811ca7efb`, unmodified by this review); IR-082 (session-level review of ET-064, unmodified, treated as input not authority); trigger context: IR-080 §14 Finding 3, IR-081 §14/§15 Informational 2 (both unmodified, both cited by ET-064's own Work Order); **ET-061-R1** (`5f2c4c43eec99f18f4c0fda40515f2146909d17d`, unmodified — the commit whose own boundary ET-064's fixed test validates) and its parent `61c7c469e49b786d87e97bb1c522e6335201c985` (unmodified); **IR-072** (organization-independent review of ET-061-R1, unmodified, independently cross-checked in §6); Requirements Catalog (DOC-004 v1.19.0, `spec/04-requirements-catalog.md`, **unmodified by ET-064 or this review**); Traceability Matrix (`spec/governance/traceability-matrix.md`, **unmodified by ET-064 or this review**); Security/SBOM, Release Candidate, checksum publication, code signing, push, tag, GitHub Release (not started, not authorized, out of scope).
