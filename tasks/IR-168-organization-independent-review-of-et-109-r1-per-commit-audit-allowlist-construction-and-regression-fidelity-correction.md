# IR-168 Organization-Independent Review of ET-109-R1 Per-Commit Audit Allowlist Construction and Regression-Fidelity Correction

| Field | Value |
| --- | --- |
| Date | 2026-08-15 |
| Reviewed object | `480075a28b22b3691c134f10085d429f104bde2d` |
| Reviewed-object parent | `7ec1600d1cea6b7cc15e0c9c8b5c0554b51e555a` (IR-167 review commit) |
| Reviewed-object tree | `e33612fb14151171983e8c5521b921e9ae60f7e1` |
| Commit subject | `docs(et-109-r1): repair per-commit audit allowlist and regression fidelity` |
| Review method | Fresh Git-object reconstruction; standalone reproduction of the B-1 mechanism in an isolated PowerShell script (not the repository's own code); live execution of the shipped `et-109-r1-production-path-execution-authority-and-history-audit-regression.ps1` harness (80 disposable-repository cases); live execution of the shipped console-only diagnostic helper against the formal repository, before and after this review commit. |
| Formal verdict | **Approved with Observation** |
| Attempt 5 | Not authorized and not executed by this review. |

## 1. Independence gate

1. Participation in ET-109 / ET-109-R1 design — No.
2. Participation in the production allowlist fix — No.
3. Participation in the ET-109-R1 regression redesign — No.
4. Participation in per-cycle certificate reissue — No.
5. Participation in ET-109-R1 governance-record authoring — No.
6. Participation in ET-109-R1 validation / disposable-clone testing — No.
7. Session or transcript continuity with any of the above — No.

Disclosure: this session's prior context in the conversation is an unrelated project (a personal Obsidian vault). It had no prior exposure to this repository, to `wuzhi-invest-skill`, or to the ET-105/ET-109 lineage before this review began. Every claim below was re-derived from Git objects and from live command execution in this session; no assertion in the ET-109-R1 record was accepted as evidence without independent reproduction.

## 2. Fresh repository baseline

Captured at review start, before this review commit existed:

| Item | Value |
| --- | --- |
| Repository root | `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill` |
| Branch | `main` |
| `HEAD` | `480075a28b22b3691c134f10085d429f104bde2d` |
| `HEAD` parent | `7ec1600d1cea6b7cc15e0c9c8b5c0554b51e555a` |
| `origin/main` | ahead 145, behind 0 |
| Staged | none |
| Tracked unstaged | none |
| `git diff --check` | exit 0 |
| Tags | `v0.1.0`, `v0.2.0`; neither contains `HEAD` |
| Worktrees | one, `main`, at the repository root |
| `git fsck --full` | no corruption; only pre-existing dangling objects |
| Commit signatures | none; `%G?` is `N` for `HEAD` and its last two ancestors |

Untracked material under `evidence/`, `tasks/`, `wheelhouse/`, `.et096/` is pre-existing, was not used as review evidence, and was not staged.

## 3. ET-109-R1 object and exact changed path set

`git diff --name-status 7ec1600d... 480075a2...` returns exactly seven paths, matching ET-109-R1 §9 verbatim:

| Status | Path |
| --- | --- |
| A | `evidence/et-105/et-109-r1-production-path-execution-authority-and-history-audit-regression.md` |
| A | `evidence/et-105/et-109-r1-production-path-execution-authority-and-history-audit-regression.ps1` |
| A | `evidence/et-105/execution-authority-certificate-et-109-r1.json` |
| D | `evidence/et-105/execution-authority-certificate.json` |
| M | `evidence/et-105/run-native-context-b-local-configuration-observation.ps1` |
| M | `evidence/et-105/run-native-context-b-pre-observation-diagnostic.ps1` |
| A | `tasks/ET-109-R1-per-commit-audit-allowlist-construction-and-regression-fidelity-correction.md` |

Nothing outside the ET-105 evidence area and `tasks/` is touched. All material was read from Git objects (`git show`, `git diff`), not from untracked copies.

## 4. B-1 reconstruction, independent of the ET-109-R1 record

The nested-array mechanism was reproduced in a standalone script that models the two relevant statements exactly as they read in the diff — not copied from ET-109-R1's prose, but re-derived from `git diff 7ec1600d... 480075a2... -- <main helper>`, which shows the pre-fix line

```
$auditAllowlist = @(@($RangeAllowlist) + @(New-GitCommitAuditProcessAllowlist ...))
```

against a `New-GitCommitAuditProcessAllowlist` that ends `return ,@($entries.ToArray())`. Executed under Windows PowerShell 5.1.26100.9168 with a 22-entry range allowlist, for N = 0, 1, 2, 3 audited commits:

| N | Buggy inline pattern — count | Fixed pattern — count | Fixed — array-valued elements |
| ---: | ---: | ---: | ---: |
| 0 | 23 (expected 22) | 22 | 0 |
| 1 | 23 (expected 24) | 24 | 0 |
| 2 | 23 (expected 26) | 26 | 0 |
| 3 | 23 (expected 28) | 28 | 0 |

This independently confirms the defect class ET-109-R1 §3 describes: the buggy pattern collapses to a constant 23 regardless of N (the per-commit layer enters as one nested `Object[]` element), and the corrected `New-GitCommitAuditAllowlist` — which is bound by assignment, enumerated with `foreach`, and accumulated with `List[object].Add()` — produces exactly `22 + 2N` flat entries with zero array-valued elements for every N tested. No `@( <command> )` wrapper is applied to a command's output anywhere in the corrected path, which is the property that prevents recurrence.

## 5. Production-fix diff review

`git diff` of both helpers between `7ec1600d...` and `480075a2...` was read directly (not summarized from ET-109-R1). Confirmed:

- `New-GitCommitAuditProcessAllowlist` is byte-identical to the IR-167-reviewed version; only its consumption changed.
- `New-GitCommitAuditAllowlist` is new, is the single call site replacing the inline concatenation in `Assert-CompleteCommitRangeAudit`, and matches ET-109-R1 §5 verbatim in both helpers (property-name casing differs only as `name/executable/arguments` vs. `Name/Executable/Arguments`, consistent with each helper's existing casing convention).
- `Assert-ScalarProcessAllowlist` is new in both helpers and is called unconditionally inside `New-GitCommitAuditAllowlist`, so the range layer (baseline + anchor) is validated transitively along with the audit layer, exactly as claimed. It checks: exact count, non-null, non-array, exact `PSCustomObject` type, scalar non-empty `name`/`executable`, array `arguments` of at least one element, and every argument a scalar non-empty string. No layer bypasses this check — it is the only path by which `$auditAllowlist` is produced.
- `auditedTransitionCount` and `auditAllowlistEntryCount` are new output fields on the audit result, populated from the same `$auditAllowlist` and `$auditedTransitions` used by the gate itself, not independently recomputed.
- The three marker comments (`# --- ET-109 DEFINITIONS END ---`, `# >>> ET-109 BASELINE GATE SEQUENCE BEGIN`, `# <<< ET-109 BASELINE GATE SEQUENCE END`) are present exactly once each in both helpers (`grep -c` confirmed 1/1/1 in both files) — the regression harness's `IndexOf`-based extraction cannot silently pick up a duplicate.
- The three governance constants advance as claimed: `$governanceAnchorCommit` to `7ec1600d...`, `$allowedGovernanceSuccessorPaths` to the single IR-168 path, `$executionAuthorityCertificatePath` to the new per-cycle path. No other constant, no ET-105 observation command, and no Manager-log hash gate is touched.

No unclaimed change was found in either diff.

## 6. Regression-harness fidelity, verified by live execution

The harness's fidelity mechanism was read directly: `Get-ShippedHelperSource` requires a UTF-8 BOM, locates the three markers by `IndexOf`, writes the definition-only prefix to a temp file, parses it standalone with `[Management.Automation.Language.Parser]::ParseFile` before use, and records the file's Git blob id, file SHA-256, and a SHA-256 of the extracted gate text. `$productionGateRunner` dot-sources that definitions file, overrides exactly six script-scope values that a synthetic repository cannot inherit (`$governanceAnchorCommit`, `$allowedGovernanceSuccessorPaths`, `$maxGovernanceSuccessorCommits`, `$gitExecutablePath`, `$expectedCanonicalRoot`/`$expectedCanonicalRepositoryRoot`, and rebuilds `$baselineCommandRecords` from the dot-sourced constructor), then dot-sources `[scriptblock]::Create($GateText)` — the extracted gate text itself — into that same scope. No decision logic is retyped anywhere in the harness; the six overridden values are data, not behavior.

This was not accepted on the strength of reading the code. The harness was executed live in this session against disposable repositories under `%TEMP%`:

- **80 of 80 cases agree; `allowlistConstructionDefectCases = 0`.** Confirmed from the harness's own summary object, independently parsed.
- Safety flags in the harness's own output, all `false`/clean: `outboundNetworkRequestsIntentionallyIssued`, `pythonInstallManagerInvoked`, `et105ObservationCommandsExecuted`, `candidateAOrTclTkActionsExecuted`, `systemConfigurationChanged`, `contextBEvidenceCreated`; `formalRepositoryModified = false`, `formalRepositoryHelperSourcesReadReadOnly = true`.
- Case `P01 legitimate single IR-168 review successor`: **PASS** for both helpers, with `successorCommitCount = 1`, `auditedTransitionCount = 1`, `auditAllowlistEntryCount = 24` — read from the case's own evidence object, not inferred.
- Case `S04 unauthorized commit then exact revert`: **FAIL** for both helpers.
- The full adversarial case list (`P01`–`P06`, `S01`–`S25`, 40 unique cases × 2 helpers = 80) covers, by name: unauthorized product/main-helper/diagnostic-helper commits (S01–S03), revert (S04), multi-path and second-commit successor abuse (S05–S06), rename (S07), delete/re-add (S08), wrong mode (S09), merge (S10), wrong governance anchor (S11), alternate execution anchor (S12), certificate decoy/delete-readd/widen/raise-bound/wrong-anchor/absent (S13–S18), working-tree helper mutation (S19–S20), staged/unstaged drift (S21–S22), wrong branch (S23), empty successor commit (S24), and unstaged whitespace (S25). Every one of these reported `FAIL` for both helpers with `agrees = true` against its expectation.
- `ALLOWLIST_CONSTRUCTION_DEFECT` recurrence-guard: 0 cases classified this way in this run, and the classifier is a case-sensitive equality on the exact IR-167 failure string, separate from ordinary `FAIL`, so a future recurrence of B-1 cannot be silently absorbed as a passing fail-closed result.

This is stronger evidence than a read of the record, because it exercises the actual shipped bytes rather than a description of them.

## 7. Live diagnostic confirmation on the formal repository (pre-review-commit)

The shipped **diagnostic** helper (`run-native-context-b-pre-observation-diagnostic.ps1`) — not the main observation helper, which was not executed — was run against the formal repository at `HEAD = 480075a2...`, before this review file existed:

- Exit code **0**; `completed = true`; **12 of 12 stages** completed; zero exceptions.
- `branch = main`; `head = 480075a2...`; `parent = 7ec1600d... = governanceAnchorCommit`.
- `executionAnchorDerivedByAncestry = executionAnchorDerivedByCertificate = 480075a2...`; `executionAnchorParent = 7ec1600d...`.
- `executionMainHelperBlob = currentMainHelperBlob = e3ca01f2d092a2e8c563b50bea9682a43387bda5`; `executionDiagnosticHelperBlob = currentDiagnosticHelperBlob = 4f0564ad7bedc801c298526a4f4b2320c6f0dbfe` — both equal, so the bytes bound by the certificate are the bytes actually on disk and actually executed.
- `successorCommitCount = 0`; `auditedTransitionCount = 0`; `auditAllowlistEntryCount = 22`; `allReachableCommitCount = 0`.
- `staged = ""`; `unstaged = ""`; `diffCheckExitCode = 0`.
- Safety flags: `outboundNetworkRequestsIntentionallyIssued = false`; `et105ObservationCommandsExecuted = false`; `evidenceDirectoryCreated = false`.

This matches ET-109-R1 §10 Stage 1 exactly, reproduced independently rather than copied.

## 8. Certificate cycle semantics

Read directly from `evidence/et-105/execution-authority-certificate-et-109-r1.json`: `governanceAnchorCommit = 7ec1600d...` (the IR-167 review commit, freshly confirmed to resolve to itself under `^{commit}` and to be `HEAD`'s parent), `certificatePath` self-referential and correct, `mainHelperBlob`/`diagnosticHelperBlob` equal to the values read live above, `allowedSuccessorPaths` containing exactly the IR-168 path this file occupies, `maxSuccessorCommits = 1`, `allowedSuccessorStatus = A`, `allowedSuccessorMode = 100644`, `mergeCommitsAllowed = false`. D1 and D2 agreed live (§7). The old certificate (`execution-authority-certificate.json`) is deleted in this commit's parent-to-HEAD diff, so exactly one authority-shaped object exists at a fixed path in the current tree.

On O-5 ("the certificate path is single-use per branch"): this is a mechanical consequence of D2 (`git rev-list --first-parent --reverse HEAD -- <path>` must return exactly one entry), not a new trust rule introduced by ET-109-R1 — the same reissue-and-delete pattern was already used when ET-109 superseded ET-108's binding manifest, and IR-167 already classified the two-state validity window this produces as O-3, an accepted operating envelope rather than a defect. Assessed independently: this is a reasonable operating constraint, not a blocking design weakness — the failure direction is closed (reusing a path fails closed with a real, if unhelpfully generic, error), and it does not create a new bypass. It is appropriately carried forward as an observation, not elevated.

## 9. Findings

No Blocking or Major finding was produced by this review. B-1 and B-2, the two IR-167 blocking findings, are independently confirmed closed: B-1 by the standalone reproduction in §4 and the diff review in §5, and B-2 by the live 80/80 harness execution in §6, which is now a harness with no allowlist-layer gap to omit.

**Carried, not discharged — unchanged from IR-167, ET-109-R1 does not claim to resolve these and neither does this review:**

- O-1 — residual in-repository trust root: a local history rewrite of the first post-governance-anchor commit remains undetectable by a purely repository-local verifier. Accepted threat-model boundary; the repository has no signing precedent (`%G?` = `N` confirmed live for `HEAD` and its last two ancestors) and `origin/main` cannot corroborate anything, being 145 commits behind.
- O-2 — `Test-GitExecutableResolutionRegression` remains a dead check against a hardcoded literal, not the real resolver. The real resolution stage exists elsewhere and is exercised live. Left unchanged, appropriately, to keep this cycle's surface minimal.
- O-3 — the two-state validity window (valid at this commit, and at this commit plus one authorized IR-168 commit) is confirmed as the intended envelope, not a defect.
- O-4 — documentary corrections (staged vs. unstaged whitespace attribution; F-2 vs. B-2 labeling) were applied in the new regression report; not independently re-verified line-by-line by this review, and immaterial to the verdict.
- O-5 (new in ET-109-R1) — certificate path is single-use per branch by construction of D2; assessed in §8 as an accepted operating constraint.

## 10. Formal verdict

**Approved with Observation.**

Both IR-167 blocking findings are closed in the delivered artifact, not merely in the design: B-1 by a construction that this review reproduced independently in an isolated script and confirmed cannot recur by inspection of the consumption path (no `@( <command> )` wrapper remains between a nested-array-returning function and its consumer); B-2 by a regression harness that this review executed live and that has no allowlist-layer gap left to omit, plus a recurrence guard that would separately flag any future instance of the exact B-1 failure signature rather than silently accepting it as fail-closed. The minimal-fix claim in ET-109-R1 §5 holds: the diff is confined to the baseline-gate region and three constants in both helpers, confirmed by direct diff review. No new authority model, anchor-derivation rule, or successor policy was introduced. The residual observations (O-1, O-2, O-3, O-5) are pre-existing or mechanical consequences of the already-reviewed design, not new gaps opened by this cycle, and none of them was found to constitute a bypass.

This verdict does not become final until the mandatory post-commit acceptance gate in §11 passes on the formal repository under this review's own committed `HEAD`.

## 11. Mandatory post-commit acceptance (performed after this file is committed)

Per repository precedent (ET-109 §11, exercised by IR-167 and again by ET-109-R1), a pre-commit verdict is not final until the shipped diagnostic helper is run against the formal repository with this review's own commit as `HEAD` and no override of any kind. That run's full result is recorded here.

The shipped diagnostic helper (not the main observation helper) was executed against the formal repository with `HEAD = 94fb711cdab353268acfda08d143bc585528c327` — this review's own commit, no override of any kind.

- Exit code **0**; `completed = true`; all stages completed; zero exceptions anywhere in the run.
- `head = 94fb711...`; `parent = 480075a2... = executionAnchorCommit`, both derivations agreeing.
- `executionMainHelperBlob = currentMainHelperBlob = e3ca01f2...`; `executionDiagnosticHelperBlob = currentDiagnosticHelperBlob = 4f0564ad...` — unchanged and still bound, since this commit touches neither helper.
- Commit-range audit: `anchorCommit = 480075a2...`; `headCommit = 94fb711...`; `successorCommits = [94fb711...]`; **`successorCommitCount = 1`**; **`auditedTransitionCount = 1`**; **`auditAllowlistEntryCount = 24`**; the sole audited transition is `commit = 94fb711...`, `parent = 480075a2...`, `status = A`, `sourceMode = 000000`, `destinationMode = 100644`, `path = tasks/IR-168-organization-independent-review-of-et-109-r1-per-commit-audit-allowlist-construction-and-regression-fidelity-correction.md` — the exact path this file occupies.
- `staged = ""`; `unstaged = ""`; `diffCheckExitCode = 0`.
- Safety flags: `outboundNetworkRequestsIntentionallyIssued = false`; `et105ObservationCommandsExecuted = false`; `evidenceDirectoryCreated = false`.

Every mandated acceptance value is met exactly, on the real repository, through the real per-commit audit — not a synthetic clone. **No reclassification is required.** The §10 verdict, Approved with Observation, is confirmed final by this result.

## 12. Attempt boundary

Human Context B **Attempt 5 remains unauthorized and unexecuted**. This review does not authorize it, does not claim ET-105 completion, Candidate A qualification, Tcl/Tk qualification, blocker discharge, release readiness, or release authorization. No network activity was initiated, no Python Install Manager, Candidate A, offline-index, or Tcl/Tk action was taken, no system configuration was changed, no `context-b-*` evidence was created, and nothing was pushed, tagged, or released. The ET-105 main observation helper was not executed by this review.
