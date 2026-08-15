# IR-165 Organization-Independent Review of ET-107 Immutable Reviewed-Object Binding Repair

| Field | Value |
| --- | --- |
| Date | 2026-08-15 |
| Reviewed object | `6a46dff9d3cb6359bcd6fa86f1859998dafa22d1` |
| Reviewed-object parent | `f0c077f3f9c4079b0fb473ed9abdc6b07d75519f` |
| Commit subject | `docs(et-107): bind immutable reviewed helper baseline` |
| Review method | Fresh Git-object reconstruction; source-level control-flow review; Windows PowerShell 5.1 parse-only validation; console-only diagnostic execution; no ET-105 observation. |
| Formal verdict | **Rejected** |
| Attempt 5 | Not authorized or executed by this review. |

## 1. Independence gate

The reviewer answers **No** to participation in ET-107 design, either helper modification, ET-107 regression execution, ET-107 governance-artifact writing, the preceding Attempt 5 STOP analysis, and any shared session/transcript continuity for those activities. This is an organization-independent repository-governance review within that stated scope.

## 2. Fresh repository baseline

At review start, repository root was `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill`, branch was `main`, and `HEAD` was `6a46dff9d3cb6359bcd6fa86f1859998dafa22d1`; parent was `f0c077f3f9c4079b0fb473ed9abdc6b07d75519f`. `HEAD` subject was `docs(et-107): bind immutable reviewed helper baseline`. `origin/main` was `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; local `main` was ahead 139 and behind 0. There were no staged or tracked-unstaged changes, and `git diff --check` passed. No tag contains `HEAD`; one `main` worktree is present.

Pre-existing untracked material exists and was neither relied upon as review evidence nor staged. It is not tracked drift. `git fsck --no-reflogs --full` found no corrupt object, but reported pre-existing dangling objects; those are outside ET-107's commit tree and do not alter the reconstructed reviewed object.

## 3. ET-107 object, exact file set, and scope

The reviewed commit exists, is on `main` ancestry, has the recorded parent, and changes exactly these three paths:

1. `evidence/et-105/run-native-context-b-local-configuration-observation.ps1`
2. `evidence/et-105/run-native-context-b-pre-observation-diagnostic.ps1`
3. `tasks/ET-107-immutable-reviewed-object-binding-repair.md`

All are reconstructable from immutable Git blobs. The scope is limited to the two helper baseline bindings and the ET-107 record. It does not change ET-105 observation commands, Manager invocation semantics, network probes, Candidate A, offline-index, Tcl/Tk, or release behavior.

## 4. Historical literal-HEAD defect

The ET-106-R1 main helper in immutable object `b44b6f66d31692ec1cb59f580f7a3686ae36006f` literally required `HEAD == 5b9f1d13c0e6bf8bda288a6a090d623c22c29ce4`. History is `5b9f1d1` -> `b44b6f6` -> `f0c077f` -> `6a46dff`; therefore the required ET-106-R1 object itself, and then IR-164, made a literal-current-HEAD test fail. This establishes the Attempt 5 STOP's direct cause as literal HEAD mismatch and establishes the former binding design as self-invalidating under its required closure sequence.

This does not establish that the separate Attempt 4 historical failure was caused by a WorkingDirectory defect. That causal conclusion remains unsupported by this review.

## 5. New reviewed-object semantics

Both helpers now fix the reviewed object as `b44b6f66d31692ec1cb59f580f7a3686ae36006f` and call the exact allowlisted vector:

`git merge-base --is-ancestor b44b6f66d31692ec1cb59f580f7a3686ae36006f HEAD`

The command returns exit code 0 when the reviewed object is an ancestor; nonzero exits are converted by the common Git runner to `BASELINE_GATE_FAILED`, so missing or non-ancestor objects fail closed. The helpers also resolve two `commit:path` expressions inside that immutable object and require exact blob equality.

Independent reconstruction confirmed the reviewed object is a commit and an ancestor of current `HEAD` (exit 0). The reverse ancestry check exits 1. Its blobs are:

| Helper in reviewed object | Verified blob | Fixed helper value |
| --- | --- | --- |
| Main | `b7bddbbfa04470213a0db88a332bc0a9900aa260` | `b7bddbbfa04470213a0db88a332bc0a9900aa260` |
| Diagnostic | `dc4c4b8e12e05b46d4d74bb38ad2e2ac1a932e9a` | `dc4c4b8e12e05b46d4d74bb38ad2e2ac1a932e9a` |

Thus reviewed-object absence, non-ancestry, or a mismatch within that old object fail closed. Branch `main`, exact root, tracked staged/unstaged drift, and `git diff --check` controls remain present.

## 6. Blocking finding: current execution identity and committed drift are unbound

**Finding F-1 (blocking):** The new checks prove only the identity of the two helper blobs in the earlier ET-106-R1 object. They never resolve or compare either helper blob at current `HEAD`, nor do they constrain the commit range `reviewedObject..HEAD` to a reviewed/allowlisted tree or path set.

This is directly observable at the reviewed ET-107 HEAD: the reviewed main/diagnostic blobs are respectively `b7bddbb...` and `dc4c4b8...`, while current-HEAD blobs are respectively `6464f5b...` and `ef50e7e...`. Both helper files were committed changes after the reviewed object, yet the console-only diagnostic succeeds. Consequently, the implementation cannot distinguish this intended ET-107 helper change from a later unreviewed committed helper change with a clean working tree.

The same static control-flow proof applies to a later product-code commit: after any clean commit, `merge-base --is-ancestor` still returns 0, the old object still resolves the two old fixed blobs, `git diff --cached`, `git diff`, and `git diff --check` remain clean, and no command inspects the committed change. A clean `git diff` detects only working-tree drift; it does not detect committed drift. This is a substantive security/governance gap, not an observation.

## 7. Governance-commit behavior

A pure governance commit after ET-107 leaves the old reviewed object as an ancestor and leaves the two old-object blob lookups unchanged, so it would pass the present baseline. That behavior is compatible with the intended avoidance of self-invalidating literal HEAD pins. However, because the same result occurs for an unauthorized product or helper commit, the implementation has no authorization boundary separating permitted governance closure from prohibited committed drift.

## 8. Regression and safety results

Both current helpers parsed with zero errors under Windows PowerShell Desktop 5.1. The existing console-only diagnostic was run once and completed successfully. Its envelope recorded `outboundNetworkRequestsIntentionallyIssued: false`, `evidenceDirectoryCreated: false`, and `et105ObservationCommandsExecuted: false`; comparison before/after confirmed no new ET-105 evidence entry. It also executed its safe non-Git-directory regression, which failed as expected with Git exit 128 and retained all required process-telemetry fields.

The successful diagnostic verifies the success path, root/branch/baseline controls, reviewed-object ancestry, and old-object blob checks. Source review confirms failures are fail-closed for missing/non-ancestor reviewed objects, wrong branch, and reviewed-object blob mismatch. No in-place tracked-drift or branch-mutation regression was run because this review must not modify the formal repository or either helper. The current ET-107 success itself is the committed-drift regression: it proves a post-reviewed-object helper commit can pass without current-helper identity verification.

## 9. Decision and Attempt 5 boundary

**Formal verdict: Rejected.** ET-107 correctly repairs the literal-HEAD self-invalidating behavior, retains several important fail-closed controls, and preserves the restricted operational scope. It does not, however, bind the current executing helper or prevent a later clean, committed, unauthorized product/helper change. The asserted immutable reviewed-object binding therefore does not keep the current execution state under review.

Human Context B Attempt 5 remains unauthorized and was not executed. The repository is **not ready to return to the ChatGPT Reviewer for Attempt 5 consideration** until a future corrective design closes F-1, is committed as a reconstructable object, and receives a new independent review. This decision does not claim ET-105 completion, Candidate A or Tcl/Tk qualification, blocker discharge, release readiness, or release authorization.
