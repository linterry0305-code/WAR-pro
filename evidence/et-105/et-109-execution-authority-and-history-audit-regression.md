# ET-109 Execution Authority and History-Audit Regression Record

| Field | Value |
|---|---|
| Date | 2026-08-15 |
| Harness | `evidence/et-105/et-109-execution-authority-and-history-audit-regression.ps1` |
| Execution context | Windows PowerShell Desktop 5.1.26100.9168, non-administrator |
| Repositories used | Disposable synthetic Git repositories created under the user TEMP directory and deleted by the harness |
| Formal repository | Not read, not written, not staged by the harness |
| Result | 26 cases, 26 agreeing, `allCasesAgree = true` |

## 1. Safety envelope

The harness reported `outboundNetworkRequestsIntentionallyIssued = false`, `pythonInstallManagerInvoked = false`, `et105ObservationCommandsExecuted = false`, `candidateAOrTclTkActionsExecuted = false`, `systemConfigurationChanged = false`, `contextBEvidenceCreated = false`, and `formalRepositoryTouched = false`. Its only external process is `git.exe` executed with an explicit working directory inside the synthetic repository. It performs no ET-105 observation and creates no `context-b-*` evidence.

## 2. Relationship to the shipped helpers

`Invoke-Et109ExecutionGate` in the harness mirrors the baseline gate implemented in both helpers, using the same Git argument vectors and the same ordered decision sequence. The single intentional divergence is that `GovernanceAnchorCommit`, `AllowedSuccessorPaths` and `MaxSuccessorCommits` are harness parameters, because a synthetic repository cannot contain the helpers' hardcoded constants. Every other check — anchor derivation, dual-derivation agreement, certificate validation, anchor/current helper blob binding, per-commit tree-transition audit, successor bound, and working-tree drift — is byte-for-byte the same logic. A reviewer should verify this correspondence against the helper sources rather than assume it.

## 3. IR-166 B-2 pre-condition: the defect being repaired

Before the corrective design, the implemented control was `git diff --name-only ExecutionCommit..HEAD`. In a disposable repository containing an anchor commit, an unauthorized modification of `war_pro/product.py`, and a later commit restoring the exact original bytes, the anchor tree and the HEAD tree were identical (`16187dff65ca813bea16ad1c446037a38c10ab59` in both), the final-tree diff was empty, and the ET-108 control returned PASS. The per-commit raw `diff-tree` over the same range exposed both transitions as `M war_pro/product.py`. This confirms IR-166 finding F-2 as a real bypass rather than a theoretical one.

## 4. Case matrix

| Case | Expected | Actual | Fail-closed reason |
|---|---|---|---|
| A01 legitimate anchor, no successor commit | PASS | PASS | — |
| A02 legitimate anchor, exact single governance successor | PASS | PASS | — |
| B01 unauthorized product commit, later reverted to identical bytes | FAIL | FAIL | successor tree transition is not an authorized addition |
| B02 main helper committed change, later reverted to identical bytes | FAIL | FAIL | successor tree transition is not an authorized addition |
| B03 unauthorized product commit, not reverted | FAIL | FAIL | successor tree transition is not an authorized addition |
| B04 allowed successor path plus a second file in one commit | FAIL | FAIL | successor commit changes an unauthorized number of tracked paths |
| B05 allowed successor path modified by a second commit | FAIL | FAIL | successor tree transition is not an authorized addition |
| B06 allowed successor path deleted by a second commit | FAIL | FAIL | successor tree transition is not an authorized addition |
| B07 allowed successor path committed with executable mode | FAIL | FAIL | successor tree transition has an unauthorized file mode |
| B08 governance successor renamed by a later commit | FAIL | FAIL | successor commit changes an unauthorized number of tracked paths |
| B09 two individually allowlisted successors against a maximum of one | FAIL | FAIL | successor commit count exceeds the authorized maximum |
| B10 merge commit inside the successor range | FAIL | FAIL | successor range contains history outside the first-parent chain |
| C01 substituted later anchor carrying a structurally valid certificate | FAIL | FAIL | the execution authority certificate path was changed after the execution anchor |
| C02 certificate path re-added by a later commit | FAIL | FAIL | the execution authority certificate path was changed after the execution anchor |
| C03 certificate names a different governance anchor | FAIL | FAIL | execution authority certificate names a different governance anchor |
| C04 certificate declares a helper blob absent from the anchor tree | FAIL | FAIL | execution anchor helper blobs do not match the authority certificate |
| C05 certificate widens the allowed successor path set | FAIL | FAIL | execution authority certificate declares an unauthorized successor path set |
| C06 decoy authority object added at an unauthorized path | FAIL | FAIL | successor commit changes an unauthorized path |
| D01 working-tree main helper modified | FAIL | FAIL | current executing helper identity does not match the authorized execution anchor |
| D02 working-tree diagnostic helper modified | FAIL | FAIL | current executing helper identity does not match the authorized execution anchor |
| D03 committed main helper change after the anchor | FAIL | FAIL | current executing helper identity does not match the authorized execution anchor |
| D04 committed diagnostic helper change after the anchor | FAIL | FAIL | current executing helper identity does not match the authorized execution anchor |
| E01 staged tracked drift | FAIL | FAIL | tracked drift present |
| E02 unstaged tracked drift | FAIL | FAIL | tracked drift present |
| E03 `git diff --check` whitespace defect | FAIL | FAIL | `git diff --check` returned a nonzero exit code |
| E04 branch is not `main` | FAIL | FAIL | branch mismatch |

## 5. Notes on specific results

B01 and B02 are the mandatory revert-attack acceptance criterion. Both fail on the per-commit tree-transition audit, not on the successor-count bound: the successor-count check deliberately runs *after* the per-commit loop so that the history audit, rather than a coarse count, is the control that rejects a reverted unauthorized commit. This is the direct repair of IR-166 F-2.

B08 demonstrates why `--no-renames` is used. Git rename detection would report a single `R` transition; with `--no-renames` the same commit reports a deletion and an addition, so both endpoint paths must independently satisfy the allowlist. A rename of the authorized review artifact to any other path, and a rename of any other path onto the authorized path, are therefore both rejected.

B10 demonstrates the merge control. The audit compares `git rev-list --first-parent --reverse anchor..HEAD` with `git rev-list anchor..HEAD`; a merged side branch makes the two sets differ in size, and the per-commit parent-count check independently rejects any two-parent commit.

C01 is the direct repair of IR-166 F-1. The attacker commits a modified helper together with a certificate that correctly declares the modified helper's blob, then attempts to have that later commit treated as the execution anchor. Because the runtime derives the anchor rather than accepting it as input, the substituted commit is audited as a successor rather than adopted as the anchor, and it is rejected.

E03 fails through the Git runner: `git diff --check` exits nonzero and the runner converts any nonzero baseline exit into a gate failure. The reported reason is the runner's failure envelope rather than a distinct message.

## 6. Residual limitation

No in-repository verifier can defend against an actor who rewrites the commit immediately following the governance anchor *and* replaces the helper in that rewritten commit, because the verifier itself would be replaced. The derived-anchor design removes the runtime anchor-substitution surface and makes every committed transition auditable; it does not, and cannot, substitute for an out-of-band root of trust such as commit signing. This residual is stated rather than claimed closed.
