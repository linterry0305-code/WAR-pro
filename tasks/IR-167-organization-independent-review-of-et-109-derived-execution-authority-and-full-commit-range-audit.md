# IR-167 Organization-Independent Review of ET-109 Derived Execution Authority and Full Commit-Range Audit

| Field | Value |
| --- | --- |
| Date | 2026-08-15 |
| Reviewed object | `555cc78a8e3c64331a784fc6992e20ca3408ed6a` |
| Reviewed-object parent | `d35878baa09c582b67618772abde5ea5cada50d5` (IR-166) |
| Reviewed-object tree | `e910fd3c440ed904c1c410304814a039d04f67ec` |
| Commit subject | `docs(et-109): derive execution authority and audit commit range` |
| Review method | Fresh Git-object reconstruction; source-level control-flow review of both helpers; Windows PowerShell 5.1 parse-only validation; an independently written adversarial gate replica exercised over 31 disposable-repository cases; real-repository post-commit acceptance simulation on a throwaway clone; execution of the shipped console-only diagnostic helper before and after this review commit. |
| Formal verdict | **Rejected** |
| Attempt 5 | Not authorized and not executed by this review. |

## 1. Independence gate

The reviewer answers **No** to all seven qualifying questions:

1. Participation in the ET-109 trust-model design — No.
2. Participation in ET-109 helper implementation — No.
3. Participation in execution-authority certificate design — No.
4. Participation in ET-109 regression-harness design or execution — No.
5. Participation in ET-109 governance-record authoring — No.
6. Participation in the ET-109 mid-validation unary-comma defect correction — No.
7. Session or transcript continuity with any of the above — No.

This review was performed in a session opened with no prior context on this repository and with no access to the ET-109 authoring transcript. Every claim below was re-derived from Git objects in this session; no assertion in the ET-109 record, the ET-109 regression report, or the ET-109 harness was accepted as evidence. The adversarial matrix in §19 is an independently written replica of the gate decision sequence, taken from the helper source rather than from the ET-109 harness, and deliberately does not call it.

## 2. Fresh repository baseline

Baseline captured at review start, before this review commit existed:

| Item | Value |
| --- | --- |
| Repository root | `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill` |
| Branch | `main` |
| `HEAD` | `555cc78a8e3c64331a784fc6992e20ca3408ed6a` |
| `HEAD` parent | `d35878baa09c582b67618772abde5ea5cada50d5` |
| Subject | `docs(et-109): derive execution authority and audit commit range` |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` |
| Ahead / behind | ahead 143, behind 0 |
| Staged | none |
| Tracked unstaged | none |
| `git diff --check` | exit 0 |
| Tags | `v0.1.0`, `v0.2.0`; neither contains `HEAD` |
| Worktrees | one, `main`, at the repository root |
| `git fsck --connectivity-only` | no corruption; pre-existing dangling objects only, outside the reviewed tree |
| Commit signatures | none; `%G?` is `N` for `HEAD`, its parent, and its grandparent |

Untracked material is present under `evidence/`, `tasks/`, `wheelhouse/` and `.et096/`. It is pre-existing, is not tracked drift, was not used as review evidence, and was not staged. There is no tracked drift requiring attribution, so no stop condition applies and nothing was cleaned.

## 3. ET-109 object, exact file set, and immutable reconstruction

The reviewed commit exists with the recorded parent and tree, has exactly one parent, and was the tip of `main` at review start. It changes exactly seven paths:

| Status | Path | Blob |
| --- | --- | --- |
| A | `evidence/et-105/et-109-execution-authority-and-history-audit-regression.md` | `f9c3542f03b3cede649fc16726a952d7ef82377e` |
| A | `evidence/et-105/et-109-execution-authority-and-history-audit-regression.ps1` | `7296fd65d14087b004649c502c0d8cad316b1985` |
| A | `evidence/et-105/execution-authority-certificate.json` | `b8c3fd8527e0cca9a546243ef341afea2cfe98c3` |
| D | `evidence/et-105/execution-binding-manifest.json` | was `af4f0d003bf9106fdef1d2770f191a47c0bb3603` |
| M | `evidence/et-105/run-native-context-b-local-configuration-observation.ps1` | `fb88d3f0...` -> `af5f377fe3f2fcc36b52229c95c9042d757338c5` |
| M | `evidence/et-105/run-native-context-b-pre-observation-diagnostic.ps1` | `85a75c9e...` -> `c6073b23dafb89ef161a82452301578664677c37` |
| A | `tasks/ET-109-derived-execution-authority-and-full-commit-range-audit.md` | `9fb19e7516482b55139bbac0df01509c05f71b7e` |

The deleted ET-108 manifest blob and both prior helper blobs were read back from the parent tree and match the identities IR-166 recorded. All review material was reconstructed from `555cc78a...` via `git cat-file`; no untracked or working-tree copy was used as core evidence. Extracted blob byte counts match `git cat-file -s` exactly (44888 / 42370 / 35634). The committed scope matches §10 of the ET-109 record and stays inside the ET-105 evidence area and `tasks/`; nothing outside the authorized surface is touched.

## 4. IR-166 read independently

IR-166 was read from `d35878ba...` rather than from the working tree. Its verdict is **Rejected**. Its two blocking findings are numbered F-1 and F-2 in the record itself (the review request refers to them as B-1 and B-2; they are the same two findings):

- **F-1** — no authoritative `ExecutionCommit` binding; ancestor status is not authorization, so a later commit carrying equal helper blobs and a valid manifest can be substituted as the anchor. Fail-open.
- **F-2** — the committed-drift control is `git diff --name-only ExecutionCommit..HEAD`, a two-endpoint tree comparison that an unauthorized change followed by an exact reversion defeats.

`git log --follow` on the IR-166 path returns exactly one commit, `d35878b`. IR-166 has not been retroactively rewritten, and ET-109 does not modify it.

## 5. F-1 (B-1) closure assessment — closed

`-ExecutionCommit` is gone from the executable surface. Both helpers declare a bare `param()`. A tree-wide search of `555cc78a...` finds the token only inside historical prose: the ET-108 record, the IR-166 record, the ET-109 record's own reconstruction sections, and the ET-109 regression report. It appears in no parameter block, no internal variable, no Git argument vector, no allowlist entry, no emitted telemetry field, and no documented invocation. The regression interface likewise takes no execution anchor: the harness parameterises only the governance anchor and the successor policy, which are constants the helpers hardcode.

There is no remaining operator-selectable execution anchor, direct or indirect. The runtime accepts no input at all: the only mutable inputs are the repository state and the working-tree helper bytes, both of which are themselves gated. These controls were not merely read — they executed successfully against the formal repository (§22), producing the correct derived anchor, certificate validation and helper binding. **F-1 is closed.**

## 6. F-2 (B-2) closure assessment — design correct, implementation unreachable, not substantiated

The design is right. `Assert-CompleteCommitRangeAudit` is a genuine per-commit audit and not a final-tree comparison: it enumerates `anchor..HEAD`, cross-checks the first-parent list against the all-reachable list for identical size and membership, requires the range to terminate at `HEAD` (and an empty range to imply `anchor == HEAD`), and then, per commit, requires exactly one parent equal to the previously audited commit, exactly one raw `diff-tree -r --no-renames --no-commit-id` line, status `A`, source mode `000000`, destination mode `100644`, an allowlisted path, and single consumption, applying the successor bound only after the loop. Reviewed as an algorithm and exercised through an independent replica, it rejects every drift and revert case put to it (§15, §19).

The shipped implementation, however, cannot execute that loop. Its first Git call for any successor commit throws before any transition is inspected, because the per-commit allowlist entries are nested rather than appended (Blocking finding **B-1**, §24). The audit body is therefore unreachable dead code in both shipped helpers whenever the successor range is non-empty, and it is skipped entirely when the range is empty. There is no repository state in which the per-commit audit actually runs.

The failure direction is closed, not open, so this is not an exploitable bypass. But the control IR-166 F-2 required does not execute in the delivered artifact, and the evidence offered for it (§18) does not exercise the delivered code path. **F-2 is not substantiated.**

## 7. Governance-anchor authority

`d35878baa09c582b67618772abde5ea5cada50d5` was freshly verified to be the immutable IR-166 review commit, to resolve under `^{commit}` to itself, and to be on current `main` ancestry as the parent of the reviewed object. The helpers hardcode it and require the derived execution anchor to have exactly one parent equal to it, so no other governance anchor can produce a passing gate: a governance anchor placed anywhere else in the history makes the two derivations disagree (case X03) or makes the anchor's parent check fail. A copied certificate or copied helper set at a different anchor does not establish authority, because authority is a relation between the anchor, its parent, and the certificate inside that anchor's tree, not a property of file content (cases X04, X05, X06, X26).

The hardcoding is non-circular: `d35878ba...` was immutable before the ET-109 cycle began, and the helper never names its own commit, so committing this review does not invalidate the pin. This is the specific defect class that sank ET-107, and the *pin* is genuinely non-circular — but see B-1, which reproduces the ET-107 outcome by a different mechanism.

## 8. Execution-anchor derivation D1

`git rev-list --first-parent --ancestry-path --reverse <G>..HEAD`, first entry. Re-run in this session it returns `555cc78a8e3c64331a784fc6992e20ca3408ed6a`. The result is required to be a 40-hex commit id and a non-empty list; an empty list fails closed. Confirmed live in the executed diagnostic as `executionAnchorDerivedByAncestry`.

## 9. Execution-anchor derivation D2

`git rev-list --first-parent --reverse HEAD -- evidence/et-105/execution-authority-certificate.json`, first entry. Re-run in this session it returns `555cc78a8e3c64331a784fc6992e20ca3408ed6a`, and the list length is exactly 1. The helpers require both `count >= 1` before use and `count == 1` after the agreement check, so any later commit that touches the certificate path fails closed. Confirmed live as `executionAnchorDerivedByCertificate`.

## 10. D1/D2 independence assessment

The two commands are not independent in the strong sense, and the ET-109 record does not claim they are. Their shared premises are: the same `HEAD`, the same local object database, the same `--first-parent` semantics, and an unbroken first-parent chain. They differ in the only respect that matters for IR-166 F-1: D1 is anchored on the governance commit and is blind to file content, while D2 is anchored on the certificate path and is blind to the governance commit. The conjunction, plus the requirement that the anchor have exactly one parent equal to `G`, pins the anchor to *the commit that both immediately follows the governance anchor and introduces the certificate*. No single one of the three conditions is sufficient.

That this is substantive rather than decorative was verified: case Y04 builds a history where the certificate is introduced two commits after `G`, and the gate fails with `independent execution anchor derivations disagree` — D1 alone would have accepted the filler commit, and D2 alone would have accepted the late certificate commit.

The honest limit is that both derivations read the same mutable local history. Against an adversary who can rewrite the commit immediately after `G`, they fail together; there is no scenario in which they disagree and the attacker still wins, but there is a scenario in which they agree on an attacker-chosen anchor. That is the residual in §20, not a defect in the dual derivation. Classified as **partially independent**: independent with respect to the F-1 substitution adversary, correlated with respect to the history-rewrite adversary.

## 11. Certificate identity and field validation

Read directly from `555cc78a...:evidence/et-105/execution-authority-certificate.json`, blob `b8c3fd8527e0cca9a546243ef341afea2cfe98c3`. It is well-formed JSON and every field was cross-checked against the helper constants:

| Field | Certificate value | Helper constant | Agrees |
| --- | --- | --- | --- |
| `schema` | `ET-109-execution-authority/v1` | same literal | yes |
| `governanceAnchorCommit` | `d35878ba...` | `$governanceAnchorCommit` | yes |
| `governanceAnchorRecord` | IR-166 path | recorded, not gated | n/a |
| `certificatePath` | `evidence/et-105/execution-authority-certificate.json` | `$executionAuthorityCertificatePath` | yes |
| `mainHelperPath` | main helper path | `$mainHelperPath` | yes |
| `diagnosticHelperPath` | diagnostic helper path | `$diagnosticHelperPath` | yes |
| `mainHelperBlob` | `af5f377fe3f2fcc36b52229c95c9042d757338c5` | equals `<anchor>:<mainHelperPath>` | yes |
| `diagnosticHelperBlob` | `c6073b23dafb89ef161a82452301578664677c37` | equals `<anchor>:<diagnosticHelperPath>` | yes |
| `allowedSuccessorPaths` | exactly the IR-167 path | `$allowedGovernanceSuccessorPaths` | yes, ordered element-wise |
| `maxSuccessorCommits` | `1` | `$maxGovernanceSuccessorCommits` | yes |
| `allowedSuccessorStatus` | `A` | literal `A` | yes |
| `allowedSuccessorMode` | `100644` | literal `100644` | yes |
| `mergeCommitsAllowed` | `false` | literal `$false` | yes |

The certificate is loaded via `git show <anchor>:<path>`, never from the working tree or the index, so a modified on-disk certificate has no effect. A certificate that widens the successor path set, raises the successor bound, or names a different governance anchor is rejected (cases X07, X08, X09). `governanceAnchorRecord` is recorded but not gated; that is acceptable, since the governance anchor is pinned by commit id and the record path is documentary.

Note that `allowedSuccessorStatus`, `allowedSuccessorMode`, `allowedSuccessorPaths` and `maxSuccessorCommits` are validated against the helper constants but, because of B-1, are never applied to any real successor commit.

## 12. Current main-helper identity proof

`git hash-object --path=evidence/et-105/run-native-context-b-local-configuration-observation.ps1 <same path>` over the live working-tree file returns `af5f377fe3f2fcc36b52229c95c9042d757338c5`, equal to `<anchor>:<path>` and to the certificate's `mainHelperBlob`. The executed diagnostic reported the same value live as `currentMainHelperBlob`. The bytes actually executed are therefore the bytes authorized by the derived anchor, not merely an old reviewed pair. In-place working-tree mutation is rejected (X10). A committed helper change is rejected by this identity comparison independently of the per-commit audit, so B-1 does not weaken this control.

## 13. Current diagnostic-helper identity proof

Identically, `c6073b23dafb89ef161a82452301578664677c37` for the diagnostic helper, matching anchor tree, certificate, and the live `currentDiagnosticHelperBlob`. Working-tree mutation rejected (X11), committed mutation rejected by identity comparison. Binding the diagnostic helper as well as the main helper is the correct conservative choice, since the diagnostic is the helper actually run before an observation.

## 14. Complete commit-range audit assessment

As an algorithm the audit is sound and is not `git diff anchor..HEAD`; see §6 for the decision sequence and §19 for the adversarial results against an independent replica of it. `--no-renames` is used, so a rename is decomposed into a deletion and an addition and both endpoint paths must independently satisfy the allowlist. Merge commits are rejected twice (set-size mismatch and parent count), root commits by parent count, empty commits by the single-transition requirement.

As shipped, the audit does not run. The range enumeration and the set/termination checks execute, but the per-commit loop aborts on its first Git call (B-1). At the ET-109 tip the range is empty and the loop is skipped, which is why the gate passed there; with the mandated IR-167 successor present the loop is entered and fails immediately.

## 15. Revert-attack result — fails closed, criterion met at the algorithm level

Case X14 constructs anchor -> unauthorized commit modifying a tracked product file -> commit restoring the exact original bytes. The tree identity was measured and confirmed equal: `tree(anchor) == tree(HEAD)` is **true**. The replicated gate nevertheless fails, at the first unauthorized commit, with `successor tree transition is not an authorized addition`. Case X18 (allowlisted path added, deleted, re-added) fails for the same reason.

The mandatory acceptance criterion is met by the *algorithm*. In the shipped helpers the same input also fails, but at the allowlist lookup rather than at the transition audit, so the delivered artifact rejects the revert attack only as a side effect of B-1, not because the intended control ran.

## 16. Anchor-substitution result — fails closed

Case X04 commits a second structurally valid certificate at the certificate path after the legitimate anchor: rejected, `the execution authority certificate path was changed after the execution anchor`. Case X06 (delete then re-add the certificate) is rejected identically. Case X05 (a copied certificate at a decoy path) is rejected as an unauthorized successor path. Case X26 (no certificate anywhere in history) is rejected. Case X03 (a governance anchor other than the true one) is rejected by derivation disagreement. There is no runtime input by which an operator can name an anchor, so the ET-108 substitution attack no longer has a surface. These checks all precede the range audit and were confirmed to execute live against the formal repository, so they are unaffected by B-1.

## 17. Unauthorized committed-drift and IR-167 successor sequencing

Independently determined: `tasks/` contains `IR-165` and `IR-166` and no `IR-167`, no `IR-167` commit exists in history, and no untracked `IR-167` file is present. The next legal review ID is therefore **IR-167**, with no collision or reservation. The certificate's mandated path follows repository naming precedent exactly (`IR-<n>-organization-independent-review-of-et-<n>-<slug>`), matching the IR-165 and IR-166 forms, and its slug matches the ET-109 record title. This review uses that exact path.

Sequencing was verified on a throwaway clone against the replicated algorithm, and then against the shipped helper on the formal repository:

| State | Replicated algorithm | Shipped helper |
| --- | --- | --- |
| `HEAD` == ET-109, no successor | PASS, 0 successors | PASS (diagnostic exit 0) |
| ET-109 -> one commit adding only the IR-167 path, mode `100644` | PASS, 1 successor | **FAIL** (diagnostic exit 1) |
| ET-109 -> IR-167 -> any second commit | FAIL, unauthorized path | FAIL |

The divergence in the middle row is B-1. ET-109 §4 requirement D states that the required organization-independent review commit "must be able to exist without invalidating the gate." It does not. This is the ET-107 self-invalidation outcome reproduced through a different mechanism: ET-107 invalidated itself by pinning a literal `HEAD`, ET-109 invalidates itself by nesting the per-commit allowlist. The certificate's `maxSuccessorCommits = 1` policy is not itself the cause — a correctly appended allowlist accepts exactly this successor, as the replica shows.

Against the replicated algorithm, committed drift is rejected in every form tested: product mutation (X13), helper mutation (X12), IR-167 plus a second path in one commit (X15), a second authorized-shaped commit (X16), rename into the allowlisted path (X17), delete/re-add (X18), executable mode (X19), merge (X20), side-branch ancestry (X21), mode-only change of an unrelated file (Y02), and empty commit (Y01). In the shipped helpers all of these also fail, but every one of them fails at the allowlist lookup, so none of these controls is evidenced by the delivered code.

## 18. Regression harness assessment

The ET-109 harness blob `7296fd65...` parses with zero errors under Windows PowerShell 5.1.26100.9168 and carries a UTF-8 BOM. Its case matrix was read against the helper source rather than taken on trust, and the claimed correspondence **does not hold**.

Regression report §2 states that the harness "mirrors the baseline gate implemented in both helpers, using the same Git argument vectors and the same ordered decision sequence," with the "single intentional divergence" being three parameterised constants, and that everything else is "byte-for-byte the same logic." In fact the harness contains no allowlist layer at all. It defines `Invoke-Git` / `Invoke-GitChecked` and passes argument vectors straight through; it has no analogue of `New-GitBaselineProcessAllowlist`, `New-GitExecutionAnchorProcessAllowlist`, `New-GitCommitAuditProcessAllowlist` or `Invoke-AllowlistedGitBaselineProcess`. The three-stage exact-vector allowlist that ET-109 §9 presents as a preserved control is exactly the mechanism the harness omits, and exactly the mechanism that is defective. This is Blocking finding **B-2**.

The consequences are concrete:

- Case **A02** ("legitimate anchor, exact single governance successor -> PASS") is a **false PASS**. The shipped helpers fail this case. It is the single most important case in the matrix, because it is the governance-progression requirement.
- Every case whose successor range is non-empty — A02, B01 through B10, C01, C02, C06, D03, D04 — reports a fail-closed *reason* that the shipped helpers never reach. The B-series rows attribute rejection to specific transition checks; in the delivered artifact those checks never execute.
- The "26 of 26 cases agreeing" result therefore does not evidence the delivered helpers for any successor case.

Two further accuracy notes, neither of which changes an outcome:

- Case E03 attributes the whitespace rejection to `git diff --check`. That is correct only for *unstaged* whitespace, which I confirmed (Y03). For *staged* whitespace, `git diff --check` exits 0 and the rejection comes from the staged-drift gate instead (X25).
- Section 3 of the regression report labels the IR-166 finding `B-2` while IR-166 itself numbers its findings `F-1`/`F-2`.

The unary-comma correction recorded in ET-109 §11 was re-verified rather than assumed. `Split-GitStdoutLines` and `Get-GitCommitParents` return `,@(...)` and are consumed by assignment or by `-Value`, where the comma is correct and necessary. `New-GitCommitAuditProcessAllowlist` returns `,@(...)` but is consumed inline inside an array-concatenation expression, where the comma is wrong — this is the direct cause of B-1. The correction that ET-109 §11 records as a fix introduced a new defect of the same family at the one call site whose consumption pattern differs.

## 19. Independent adversarial regression matrix

An independent gate replica was written from the helper source and exercised over disposable repositories under `%TEMP%`, all deleted afterwards. It does not call the ET-109 harness. **31 of 31 cases agree with expectation.**

| Case | Scenario | Expected | Actual |
| --- | --- | --- | --- |
| X01 | anchor == HEAD, no successor | PASS | PASS |
| X02 | legitimate IR-167-only successor | PASS | PASS |
| X03 | wrong governance anchor | FAIL | FAIL |
| X04 | alternate execution anchor, certificate re-committed | FAIL | FAIL |
| X05 | copied certificate at a decoy path | FAIL | FAIL |
| X06 | certificate deleted then re-added | FAIL | FAIL |
| X07 | certificate widens `allowedSuccessorPaths` | FAIL | FAIL |
| X08 | certificate raises `maxSuccessorCommits` | FAIL | FAIL |
| X09 | certificate names a different governance anchor | FAIL | FAIL |
| X10 | working-tree main-helper mutation | FAIL | FAIL |
| X11 | working-tree diagnostic-helper mutation | FAIL | FAIL |
| X12 | committed main-helper mutation | FAIL | FAIL |
| X13 | committed product mutation | FAIL | FAIL |
| X14 | unauthorized commit + exact revert, `tree(anchor) == tree(HEAD)` | FAIL | FAIL |
| X15 | IR-167 plus an unauthorized second path in one commit | FAIL | FAIL |
| X16 | IR-167 then a second authorized-shaped commit | FAIL | FAIL |
| X17 | rename an existing tracked file into the allowlisted path | FAIL | FAIL |
| X18 | allowlisted path added, deleted, re-added | FAIL | FAIL |
| X19 | allowlisted path added with mode `100755` | FAIL | FAIL |
| X20 | merge commit inside the successor range | FAIL | FAIL |
| X21 | side-branch ancestry, successor introduced on a second parent | FAIL | FAIL |
| X22 | staged tracked drift | FAIL | FAIL |
| X23 | unstaged tracked drift | FAIL | FAIL |
| X24 | branch is not `main` | FAIL | FAIL |
| X25 | staged whitespace defect | FAIL | FAIL |
| X26 | certificate absent from history | FAIL | FAIL |
| X27 | first commit after `G` rewritten with forged certificate and forged helpers | PASS | PASS |
| Y01 | empty successor commit | FAIL | FAIL |
| Y02 | mode-only change of an unrelated tracked file | FAIL | FAIL |
| Y03 | unstaged whitespace defect | FAIL | FAIL |
| Y04 | certificate introduced two commits after `G` | FAIL | FAIL |

X27 is a probe, not a control: it is expected to pass and it does, which is the empirical demonstration of the residual in §20.

**Stated limitation of this matrix.** Like the ET-109 harness, my replica implements the decision *logic* with a direct Git runner and does not reproduce the shipped exact-vector allowlist layer. It therefore validates the algorithm and cannot, by construction, have detected B-1. B-1 was found only by executing the shipped diagnostic helper against the formal repository after this review commit existed — the post-commit acceptance step ET-109 §11 explicitly deferred to this reviewer. That step is what the design's correctness actually rested on, and it is the reason the deferral was the right call.

## 20. Residual trust-root finding and classification

ET-109 §12 states that an actor who can rewrite the commit immediately following the governance anchor, and replace the helper inside that rewritten commit, defeats any purely in-repository verifier. Case X27 confirms this empirically: a repository whose first post-governance commit carries forged helpers together with a certificate correctly declaring those forged blobs passes the gate in full.

I did not accept ET-109's own classification without testing it. Assessed independently:

- Git object immutability protects an object's *content* given its id, not the *selection* of which object a local branch points at. The verifier can only reason about the history it is given.
- Local history rewrite is available to anyone with write access to the working copy, so the adversary is not exotic.
- The repository has no commit-signing precedent: `%G?` is `N` for `HEAD` and its ancestors, and no governance record establishes signing as a requirement. I therefore do not impose one, per the review constraint.
- `origin/main` cannot currently serve as an out-of-band authority: it is `e8e906ec...`, 143 commits behind local `main`, so the entire governance history under review is unpushed and the remote could not corroborate any of it.
- The trust root actually in force for the ET-105 Human Context B qualification is the human operator's control of the local repository, together with the reviewed-object chain recorded in `tasks/`. Under that adversary model, an attacker who can rewrite local history is already inside the trust boundary and could equally well run an arbitrary script.

Classification: **Observation, accepted threat-model boundary — not a Blocking finding.** ET-109's design removes the runtime substitution surface that IR-166 F-1 identified and states the residual rather than claiming closure. The residual remains open, bounds the assurance level of any future execution, and is not discharged by this review. It is not a reason for the rejection below.

## 21. PowerShell and Git runner integrity

No regression against the controls IR-165 and IR-166 accepted, and one new defect inside this layer (B-1). Verified directly:

- Both helpers and the harness parse with **zero errors** under Windows PowerShell Desktop 5.1.26100.9168 and begin with a UTF-8 BOM (`EF BB BF`).
- `Resolve-GitExecutablePath` requires an application-type `git.exe`, rejects an array or non-string path, rejects embedded quotes and newlines, canonicalises, and confirms the file exists — scalar discipline preserved.
- Baseline and anchor allowlist entries are matched case-sensitively by name, executable and element-wise arguments, and the anchor stage appends correctly (15 + 7 = 22 entries, verified). The third, per-commit stage does not append correctly — see B-1.
- Every runtime-derived identifier is validated against `^[0-9a-f]{40}$` before it enters an argument vector, so no vector is built from unvalidated input. This property survives B-1.
- Processes run with an explicit canonical `WorkingDirectory`, `UseShellExecute = $false`, both streams redirected, UTF-8 stdout/stderr decoding, and concurrent `ReadToEndAsync` reads before `WaitForExit`, so neither stream can deadlock.
- Exit codes are captured; a nonzero baseline exit is converted into a gate failure with full telemetry, and exceptions are captured with type and message rather than swallowed. The B-1 failure surfaced through exactly this telemetry, with a complete script stack trace, which is a point in the runner's favour.
- Scalar/array handling is sound at every indexing site fed by `Split-GitStdoutLines` and `Get-GitCommitParents`; the one unsound site is the B-1 call site.

The diagnostic helper additionally exercises a live nonzero-exit telemetry regression against a real out-of-repository working directory and a scalar-invocation regression, both of which ran and passed in this session.

## 22. Diagnostic safety and executed results

Static proof was completed before any execution. The diagnostic helper's entire external-process surface is `git.exe` under the allowlist above, plus read-only `Get-FileHash`, `Test-Path` and `Get-Item`. It contains no `Invoke-WebRequest`, `Invoke-RestMethod`, `WebClient`, `HttpClient` or socket use; no Python Install Manager invocation; no `netsh`/`ipconfig`/`sc` observation call; no Candidate A, offline-index or Tcl/Tk action; no registry, proxy, firewall or network configuration write; and no `New-Item`, `Set-Content` or `Out-File`, so it cannot create `context-b-*` evidence — its evidence stage performs a `Test-Path` collision check only. The ET-105 main observation helper was **not** executed.

**Run 1, at `HEAD` = `555cc78a...` (before this review commit): exit code 0.** `completed = true`, all nine stages completed, zero exceptions, `outboundNetworkRequestsIntentionallyIssued = false`, `et105ObservationCommandsExecuted = false`, `evidenceDirectoryCreated = false`. Reported branch `main`, head `555cc78a...`, parent `d35878ba...`, `governanceAnchorCommit` `d35878ba...`, `executionAnchorCommit` `555cc78a...` with both derivations agreeing, `executionAnchorParent` `d35878ba...`, execution and current helper blobs equal on both helpers, `successorCommitCount = 0`, `allReachableCommitCount = 0`, `diffCheckExitCode = 0`. No evidence directory was created and no tracked drift resulted.

**Run 2, at `HEAD` = this review commit: exit code 1.** `completed = false`, eight of nine stages completed, one exception in the `Git repository baseline` stage: `BASELINE_GATE_FAILED: Git command is not allowlisted.`, raised at `Invoke-AllowlistedGitBaselineProcess` and reached through `Get-AllowlistedGitBaselineStdout` -> `Get-GitCommitParents` -> `Assert-CompleteCommitRangeAudit`. Safety flags were unchanged and no evidence directory was created. This is B-1, and it is the acceptance test ET-109 §11 asked for.

The root cause was then isolated without modifying any repository file, by dot-sourcing the definition-only prefix of each helper blob from a scratch copy and re-running the audit function directly. Both helpers fail identically. The mechanism is recorded in §24.

## 23. Scope preservation

ET-109 changes nothing in ET-105 observation semantics, Python Install Manager invocation, network probes, Candidate A, offline-index, Tcl/Tk, or release behaviour. The observation allowlist (`netsh winhttp show proxy`, `ipconfig /all`, `ipconfig /displaydns`, `sc query bits`) and the retained Manager-log SHA-256 gate are byte-identical to the ET-108 versions; the diff against the parent is confined to the baseline gate region of both helpers. No tag, branch, remote or release artifact is touched. Scope preservation is not a reason for the rejection.

## 24. Findings, ranked by severity

### B-1 (Blocking) — the per-commit audit allowlist is nested, so the commit-range audit can never execute

`New-GitCommitAuditProcessAllowlist` ends with `return ,@($entries.ToArray())`. Its sole call site is

```
$auditAllowlist = @(@($RangeAllowlist) + @(New-GitCommitAuditProcessAllowlist -GitExecutablePath $GitExecutablePath -Commits $firstParentRange))
```

main helper line 198, diagnostic helper line 180, identical in both. The unary comma stops the returned array from unrolling, so the command emits **one** object — the inner array. Wrapping a command in `@( )` collects its output objects without flattening nested arrays, so the two per-commit entries enter the concatenation as a single nested element. Measured against the formal repository with one successor commit: `$auditAllowlist.Count` is **23**, not the expected 24. (The same function assigned to a variable first and then concatenated yields 24; the defect is specific to the inline consumption pattern actually used.)

Property access on that nested element then triggers PowerShell member enumeration. The synthesised entry has `Name` equal to both names concatenated, `Executable` equal to the Git path twice, and `Arguments` of length 9 rather than 4. `Where-Object { $_.Name -ceq $Name }` still matches it, because comparing a collection against a string filters rather than returning a boolean, so the name check passes and the very next check — `$entry.Executable -cne $FilePath -or $entry.Arguments.Count -ne $Arguments.Count` — throws `BASELINE_GATE_FAILED: Git command is not allowlisted.`

Consequences:

1. For any non-empty successor range, the audit aborts on its first Git call. The parent-count, chain-continuity, transition-count, status, mode, path-allowlist and single-consumption checks are unreachable dead code.
2. For an empty range the loop is skipped, so there is no repository state in which the intended audit runs.
3. ET-109 §4 requirement D is violated: committing the mandated IR-167 review successor invalidates the gate, reproduced live in §22 run 2.
4. IR-166 F-2 cannot be considered closed, because the control that replaces the final-tree comparison does not execute (§6).

The failure is closed, not open, so no unauthorized state is admitted and no exploit follows. It is Blocking because the required control does not exist in the delivered artifact and because the governance progression the certificate mandates is self-defeating — the same outcome IR-165 rejected ET-107 for, arrived at by a different route.

### B-2 (Blocking) — the regression harness omits the layer that is defective, and reports a false PASS

The harness does not implement the exact-vector allowlist at all; it calls Git directly through `Invoke-GitChecked`. Regression report §2's claim of byte-for-byte logical correspondence is therefore incorrect in the one respect that decides the outcome. Case A02, the legitimate-successor case, is reported PASS while the shipped helpers FAIL it, and every successor-bearing case reports a fail-closed reason the shipped helpers never reach. The "26 of 26 agreeing" result does not evidence the delivered code for any successor case (§18).

This is Blocking independently of B-1: even had B-1 not existed, the validation evidence offered for ET-109's central new control would not have covered the shipped implementation, and an identical future defect would again go undetected.

### O-1 (Observation) — residual in-repository trust root

Self-referential trust root; an actor who rewrites the first commit after the governance anchor controls the certificate and both helpers simultaneously, and such a repository passes (case X27). Accepted threat-model boundary; open, not discharged. No out-of-band root of trust is currently available — the repository is unsigned and `origin/main` is 143 commits behind. Raising the assurance level is a governance decision and is deliberately not imposed here (§20).

### O-2 (Observation) — dead validation check

`Test-GitExecutableResolutionRegression` in the main helper builds a hardcoded two-element literal, asserts that the literal is `System.Object[]`, that its first element is a string, and that `GetFullPath` of that literal is non-empty. It never touches `Resolve-GitExecutablePath` or the real environment, so it cannot fail and provides no coverage. The genuine scalar-resolution control exists separately and is sound, and the diagnostic helper instead runs a real resolution stage, so there is no bypass — but the check should either exercise the real resolver or be removed, so that it is not mistaken for coverage.

### O-3 (Observation) — successor policy leaves a two-state validity window

Independently of B-1, the certificate authorises exactly one successor commit at exactly one path, so a correct implementation would be valid at exactly two repository states and would self-disable, fail-closed, at any third. That is the intended design and matches ET-107/ET-108 precedent, but any future authorized execution must occur with `HEAD` exactly at the review commit, and any subsequent commit requires a new execution task to issue a new certificate. A corrective cycle should confirm this is still the intended envelope.

### O-4 (Observation) — documentary inaccuracies

Case E03's stated failure mechanism holds for unstaged but not staged whitespace, and regression report §3 labels an IR-166 finding `B-2` where IR-166 numbers it `F-2` (§18).

## 25. Formal verdict

**Rejected.**

ET-109 makes real progress and closes IR-166 F-1. The operator-supplied execution anchor is gone from every interface; the anchor is derived from immutable Git structure under three conditions no operator can influence; the certificate is read from the anchor tree rather than the working tree; and both currently executing helpers are bound by blob identity to that anchor. All of those controls were observed executing correctly against the formal repository, and the anchor-substitution attack that motivated F-1 no longer has a surface. The commit-range audit is also well designed: reviewed as an algorithm and exercised through an independent replica over 31 adversarial cases, it rejects the mandatory revert attack with confirmed tree equality, along with rename, delete/re-add, mode-change, merge, side-branch, multi-path and successor-count attacks.

It is nonetheless rejected, because the audit does not run. B-1 makes the per-commit loop unreachable in both shipped helpers, so IR-166 F-2's replacement control is dead code and the mandated IR-167 successor invalidates the gate — ET-109's own requirement D, and the failure class that rejected ET-107. B-2 explains why this survived validation: the regression harness omits the allowlist layer entirely and reports the legitimate-successor case as passing when the delivered artifact fails it, so the "26/26" evidence does not cover the shipped code for any successor case. Each finding is independently Blocking: the first because the required control is absent from the artifact, the second because the validation method could not have detected its absence and would not detect a recurrence.

A corrective cycle is expected to be small. The direct repair is to make the per-commit allowlist append rather than nest — for example by dropping the unary comma at that one return, or by assigning the result before concatenating — and then to extend the regression harness so that it exercises the real allowlist construction and lookup rather than bypassing it. The mandatory acceptance test is the one that found this: with the corrective object committed and its own review successor present, the shipped diagnostic must exit 0 with a non-empty audited transition set.

## 26. Attempt boundary

Human Context B **Attempt 5 remains unauthorized and unexecuted**, and this review does not authorize it. The ET-105 main observation helper was not executed, no `context-b-*` evidence was created, no network activity was initiated, no Python Install Manager, Candidate A, offline-index or Tcl/Tk action was taken, and no system configuration was changed. This review does not claim ET-105 completion, Candidate A qualification, Tcl/Tk qualification, blocker discharge, release readiness, or release authorization. Nothing was pushed, tagged or released.

On the single question of readiness: the repository is **not ready to return to the ChatGPT Reviewer for Attempt 5 consideration**. A corrective execution task must repair B-1, close B-2 by extending validation to the shipped runner, and then receive a new organization-independent review.

## 27. Review-commit note

This review artifact was first committed with a verdict of Approved with Observation, before the post-commit acceptance run in §22 was performed. That run failed and produced B-1, which changed the verdict. Because the ET-109 certificate authorises exactly one successor commit at exactly one path, the correction was applied by amending this same review commit rather than by adding a second one, so that the successor policy under review is not itself violated by the review. Only this file was ever staged; IR-165 and IR-166 were not modified, and nothing was pushed.
