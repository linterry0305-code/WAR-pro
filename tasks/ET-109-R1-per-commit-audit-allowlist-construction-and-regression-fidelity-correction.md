# ET-109-R1 Per-Commit Audit Allowlist Construction and Regression-Fidelity Correction

| Field | Value |
| --- | --- |
| Date | 2026-08-15 |
| Trigger | IR-167 **Rejected**; blocking findings B-1 (per-commit audit allowlist nested, audit unreachable) and B-2 (regression harness omits the allowlist layer and reports a false PASS) |
| Form | `ET-109-R1` corrective cycle. Implementation and regression-fidelity correction only; the ET-109 trust model is preserved unchanged. |
| Governance anchor | `7ec1600d1cea6b7cc15e0c9c8b5c0554b51e555a` (IR-167 review commit) |
| Superseded execution object | `555cc78a8e3c64331a784fc6992e20ca3408ed6a` (ET-109) |
| Authority boundary | Authorizes no ET-105 observation, no Human Context B Attempt 5, no Python Install Manager action, no Candidate A / offline-index / Tcl/Tk action, no network activity, no configuration mutation, no push, no tag, no release. |
| Disposition | Ready for a new organization-independent review. Not an approval of ET-109, ET-105, or Attempt 5. |

## 1. Why this is ET-109-R1 and not ET-110

Repository precedent distinguishes two corrective forms, and ET-109 §1 states the distinction explicitly. `ET-106-R1` was used where the correction introduced no new technical design and only bound already-reviewed material and corrected stale metadata; `ET-108` and `ET-109` took the next sequential identifier because IR-165 and IR-166 rejected their predecessors for substantive design defects requiring a new authority model and a new audit algorithm.

IR-167 rejects ET-109 for neither of those reasons. Its §25 records that the operator-supplied execution anchor is gone, that the anchor derivation is sound, that the certificate is read from the anchor tree, that both helpers are bound by blob identity, and that the commit-range audit "is also well designed" and rejects all 31 adversarial cases put to an independent replica of it. The rejection is that the correct algorithm never executes, because of one array-nesting defect at one call site, and that the validation method could not have detected that. IR-167 §25 states the expected corrective cycle in full: make the per-commit allowlist append rather than nest, and extend the regression harness so that it exercises the real allowlist construction and lookup.

No authority model, anchor-derivation rule, certificate schema, successor policy, drift control or audit algorithm is changed by this cycle. The `-R1` form is therefore the correct one, and it is the smallest form that discharges both findings. `tasks/` contains no `ET-109-R1` and no `IR-168`, and neither identifier appears anywhere in history, so neither collides.

Precedent for the review identifier is `IR-164-organization-independent-review-of-et-106-r1-...`, so the mandated successor path for this cycle is `tasks/IR-168-organization-independent-review-of-et-109-r1-per-commit-audit-allowlist-construction-and-regression-fidelity-correction.md`, whose slug matches this record's title.

## 2. Preserved trust model

The following ET-109 semantics are unchanged, and no part of this cycle re-opens them:

- the operator cannot supply `-ExecutionCommit`, and both helpers declare a bare `param()`;
- the governance anchor is an immutable, hardcoded commit identity;
- the execution anchor is derived, never supplied;
- the derivation is dual — first-parent ancestry path from the governance anchor, and first-parent introduction of the certificate path — and both must agree, with the anchor additionally required to have exactly one parent equal to the governance anchor;
- the execution authority certificate is read from the anchor tree via `git show <anchor>:<path>`, never from the working tree or index;
- both currently executing helper blobs are bound by identity to the anchor tree;
- the full per-commit history audit over `anchor..HEAD` is retained, statement for statement;
- the successor policy is exact: status `A`, source mode `000000`, destination mode `100644`, one transition per commit, one allowlisted path, single consumption, merge commits prohibited, bound applied after the loop;
- staged drift, unstaged drift, `git diff --check` and branch identity remain gating.

The governance anchor advances from `d35878ba...` (IR-166) to `7ec1600d...` (IR-167), the mandated successor path advances from the IR-167 path to the IR-168 path, and the certificate is reissued at a new per-cycle path. That is the certificate reissue the design requires at every cycle — IR-167 O-3 records it as the intended two-state validity envelope — not a change to the model. The new pin remains non-circular: `7ec1600d...` was immutable before this cycle began, and no helper names its own commit.

The certificate path is a per-cycle constant, not a permanent one. Derivation D2 is `git rev-list --first-parent --reverse HEAD -- <certificatePath>`, takes the **first** entry, and requires the list length to be exactly 1, so a certificate path can be introduced exactly once in the history of a branch. Reissuing at the ET-109 path would have made D2 return `555cc78...` with a count of 2, and the gate would have failed closed with `independent execution anchor derivations disagree` — which is what happened when this cycle was first assembled, and is recorded here rather than hidden. This is a mechanical consequence of the reviewed derivation rule, and the fix stays inside the model: this cycle issues `evidence/et-105/execution-authority-certificate-et-109-r1.json` and deletes the ET-109 certificate, exactly as ET-109 issued its certificate and deleted the ET-108 binding manifest. No derivation rule, agreement requirement or count requirement is changed. See O-5 in §7.

## 3. B-1 reconstructed on the shipped source

Reproduced against the ET-109 helper blobs `af5f377f...` and `c6073b23...` by extracting the definition-only prefix of each and calling the shipped functions directly under Windows PowerShell 5.1.26100.9168.

`New-GitCommitAuditProcessAllowlist` ends with `return ,@($entries.ToArray())`. The unary comma wraps the entry array in a one-element outer array, so the function emits exactly **one** object, and that object *is* the inner array. Its sole call site was

```
$auditAllowlist = @(@($RangeAllowlist) + @(New-GitCommitAuditProcessAllowlist -GitExecutablePath $GitExecutablePath -Commits $firstParentRange))
```

main helper line 198, diagnostic helper line 180. `@( <command> )` collects a command's output *objects* without flattening nested arrays, so the entire per-commit layer entered the concatenation as a single element.

Measured, both helpers identically, with a 22-entry range allowlist (15 baseline + 7 anchor):

| Successor commits | Expected entries | Observed entries | Element `[22]` |
| ---: | ---: | ---: | --- |
| 0 | 22 | 23 | `System.Object[]`, empty |
| 1 | 24 | 23 | `System.Object[]`, 2 entries |
| 2 | 26 | 23 | `System.Object[]`, 4 entries |

The defect does not merely lose one entry. The audit layer collapses to exactly one nested element regardless of range size, so a corrective assertion fixed at 24 would not have covered the two- and three-commit cases.

Property access on the nested element triggers PowerShell member enumeration. Observed on element `[22]` for a one-commit range: `name` and `executable` are `System.Object[]`, and `arguments` has 9 elements — the 4-element `rev-list --no-walk --parents` vector concatenated with the 5-element `diff-tree -r --no-renames --no-commit-id` vector.

The lookup in `Invoke-AllowlistedGitBaselineProcess` then behaves as follows, measured:

1. `@($Allowlist | Where-Object { $_.name -ceq $Name })` returns **1** match. Comparing a collection against a scalar filters rather than returning a boolean, so the enumerated name collection yields a non-empty result and `Where-Object` keeps the nested element.
2. `$entry.executable -cne $FilePath` also member-enumerates and returns an **empty** `System.Object[]`, which is falsy, so that half of the guard passes.
3. `$entry.arguments.Count -ne $Arguments.Count` is `9 -ne 4`, which is true, and the guard throws `BASELINE_GATE_FAILED: Git command is not allowlisted.`

Consequences, all confirmed:

- For any non-empty successor range, the audit aborted on its first Git call — `Get-GitCommitParents` — so the parent-count, chain-continuity, transition-count, status, mode, path-allowlist and single-consumption checks were unreachable dead code.
- For an empty range the loop was skipped entirely, so the defect was invisible and no repository state existed in which the intended audit ran. This is why the ET-109 tip passed and the IR-167 review commit did not.
- ET-109 §4 requirement D was violated: the mandated review successor invalidated the gate.
- IR-166 F-2 could not be considered closed, because its replacement control did not execute.

The failure direction was closed, so no unauthorized state was ever admitted.

## 4. B-2 reconstructed on the shipped harness

The ET-109 harness blob `7296fd65...` defines `Get-GitExecutablePath`, `Invoke-Git`, `Invoke-GitChecked`, `Split-Lines`, `Test-FullCommitHexId`, `Invoke-Et109ExecutionGate`, the synthetic-repository builders, and `Invoke-RegressionCase`. A case-sensitive search over the blob returns **zero** occurrences of `New-GitBaselineProcessAllowlist`, `New-GitExecutionAnchorProcessAllowlist`, `New-GitCommitAuditProcessAllowlist` and `Invoke-AllowlistedGitBaselineProcess`, and 49 calls to `Invoke-GitChecked`. `Invoke-Et109ExecutionGate` builds every argument vector inline and passes it straight to a direct `System.Diagnostics.Process` runner.

The harness therefore contained no allowlist construction, no allowlist lookup, no executable validation, no argument-count validation and no per-argument comparison. The layer ET-109 §9 presented as a preserved control was the layer the harness omitted, and it was the layer that was defective. Case A02 was a false PASS against the shipped helpers, and cases A02, B01–B10, C01, C02, C06, D03 and D04 all reported fail-closed reasons the shipped helpers never reached.

## 5. Minimal production fix

Applied identically to both helpers.

1. `New-GitCommitAuditProcessAllowlist` is left byte-identical, including its `return ,@(...)`. The unary comma is correct there: it guarantees the function always emits an array object rather than unrolling to a scalar or to nothing. The defect was never in the return; it was in one consumption pattern.
2. A new `New-GitCommitAuditAllowlist` owns the concatenation and is now the single consumption site:

```
function New-GitCommitAuditAllowlist {
    param([object[]]$RangeAllowlist, [string]$GitExecutablePath, [string[]]$Commits)
    $commitAuditEntries = New-GitCommitAuditProcessAllowlist -GitExecutablePath $GitExecutablePath -Commits $Commits
    $combined = New-Object System.Collections.Generic.List[object]
    foreach ($rangeEntry in $RangeAllowlist) { $combined.Add($rangeEntry) }
    foreach ($auditEntry in $commitAuditEntries) { $combined.Add($auditEntry) }
    $allowlist = [object[]]$combined.ToArray()
    Assert-ScalarProcessAllowlist -Allowlist $allowlist -ExpectedCount ($RangeAllowlist.Count + (2 * $Commits.Count)) -Context 'per-commit audit allowlist'
    return ,$allowlist
}
```

   Every Windows PowerShell 5.1 hazard IR-167 named is addressed by construction rather than by convention. The function result is bound by **assignment**, which unwraps the unary comma exactly once and yields the inner array. `foreach` enumerates one level and never flattens. `System.Collections.Generic.List[object].Add()` cannot unroll, splat or nest its argument. No `@( <command> )` wrapper is applied to a command's output anywhere in the path, so there is no site at which output-object collection can preserve a nested array. `return ,$allowlist` guarantees the caller receives an array object for any range size including zero.

3. A new fail-closed `Assert-ScalarProcessAllowlist` validates the constructed allowlist before it can be used. It requires the exact expected count, and for every element: not `$null`, not an array, type exactly `System.Management.Automation.PSCustomObject`, a non-empty scalar-string name, a non-empty scalar-string executable, an array argument vector of at least one element, and only non-empty scalar-string arguments. Because the range layer is included in the final list, the assertion transitively validates the baseline and anchor entries as well. A recurrence of the defect class now fails closed at construction with a specific message instead of surfacing later as a generic allowlist miss.

4. `Assert-CompleteCommitRangeAudit` now reads

```
$auditAllowlist = New-GitCommitAuditAllowlist -RangeAllowlist $RangeAllowlist -GitExecutablePath $GitExecutablePath -Commits $firstParentRange
```

   Nothing else in the audit changed. The decision sequence is statement-for-statement the reviewed one.

5. The audit result object gains `auditedTransitionCount` and `auditAllowlistEntryCount`, so the diagnostic helper's live JSON envelope carries direct evidence of whether the per-commit loop executed and how many allowlist entries were in force.

6. Both helpers gain three marker comments — `# --- ET-109 DEFINITIONS END ---`, `# >>> ET-109 BASELINE GATE SEQUENCE BEGIN`, `# <<< ET-109 BASELINE GATE SEQUENCE END` — which carry no behaviour and exist so the regression harness can load the shipped definitions and execute the shipped gate verbatim. See §6.

7. Constants advance: `$governanceAnchorCommit` to `7ec1600d1cea6b7cc15e0c9c8b5c0554b51e555a`, `$allowedGovernanceSuccessorPaths` to the single IR-168 path, and `$executionAuthorityCertificatePath` to `evidence/et-105/execution-authority-certificate-et-109-r1.json`. The ET-109 certificate at the previous path is deleted, so exactly one authority-shaped object exists at a fixed path, following the precedent by which ET-109 deleted the ET-108 binding manifest.

`git diff` against the parent is confined to the baseline-gate region of both helpers and to those constants. The ET-105 observation allowlist (`netsh winhttp show proxy`, `ipconfig /all`, `ipconfig /displaydns`, `sc query bits`), the retained Manager-log SHA-256 gate, and all observation semantics are untouched.

### Final allowlist structure, measured after the fix

For a 22-entry range allowlist and N audited commits, over N = 0, 1, 2, 3, both helpers:

| Property | Result |
| --- | --- |
| Total entries | exactly `22 + 2N` |
| Elements that are arrays | 0 |
| Elements whose type is not `System.Management.Automation.PSCustomObject` | 0 |
| Names that are not scalar strings | 0 |
| Executables that are not scalar strings equal to the resolved Git path | 0 |
| Argument vectors that are not arrays, or that contain a non-scalar argument | 0 |
| `git rev-list --parents <c>` entry argument count | exactly 4 |
| `git diff-tree <c>` entry argument count | exactly 5 |
| Entry names | exactly `git rev-list --parents <c>` and `git diff-tree <c>` for each audited commit, in order |

## 6. Regression-fidelity redesign

`evidence/et-105/et-109-r1-production-path-execution-authority-and-history-audit-regression.ps1` replaces the ET-109 harness as the authoritative regression. It holds **no replica of the gate**. For each helper it reads the shipped source read-only, dot-sources the definition-only prefix, and executes the shipped baseline-gate statement sequence verbatim through `[scriptblock]::Create`. Successor-range tests therefore traverse the shipped command-vector construction, allowlist construction, allowlist lookup, executable validation, argument-count validation, per-argument comparison, process invocation, exit-code handling and per-commit audit.

Because the harness executes production bytes rather than a copy, no equivalence assertion between harness and production functions is required, and no "byte-for-byte identical" claim is made — identity replaces the claim. The only divergence is the value of the three script-scope constants a synthetic repository cannot inherit, which is data rather than code. The run records each helper's byte length, Git blob, file SHA-256, definition-prefix SHA-256 and gate-sequence SHA-256 so a reviewer can confirm which bytes were exercised.

A B-1 recurrence guard reclassifies any case whose failure message is exactly `BASELINE_GATE_FAILED: Git command is not allowlisted.` from `FAIL` to `ALLOWLIST_CONSTRUCTION_DEFECT` and counts it separately, so the defect can never again be absorbed as a passing fail-closed result.

Result: **80 of 80 cases agree**, `allowlistConstructionDefectCases = 0`. Every case runs against both helpers. Full matrix and per-case rejecting controls are in `evidence/et-105/et-109-r1-production-path-execution-authority-and-history-audit-regression.md`.

The ET-109 harness and its report are retained unmodified as the artifacts IR-167 B-2 assessed. They are superseded and must not be relied on as evidence for any successor case.

## 7. Observations carried, not discharged

- **IR-167 O-1 — residual in-repository trust root.** An actor who can rewrite the first commit after the governance anchor controls the certificate and both helper blobs simultaneously, and such a repository passes. This cycle does not extend to commit signing, because no formal requirement imposes it and the repository has no signing precedent. The observation is preserved open and continues to bound the assurance level of any future authorized execution.
- **IR-167 O-2 — dead validation check.** `Test-GitExecutableResolutionRegression` asserts properties of a hardcoded literal and never touches `Resolve-GitExecutablePath`. It is left unchanged this cycle to keep the corrective surface minimal; the genuine scalar-resolution control is separate and sound, and the diagnostic helper runs a real resolution stage. Carried as an open observation.
- **IR-167 O-3 — two-state validity window.** Confirmed as the intended envelope. The certificate authorises exactly one successor at exactly one path, so the gate is valid at exactly two repository states — this corrective commit, and this corrective commit plus the IR-168 review commit — and self-disables fail-closed at any third. Any subsequent commit requires a new execution task issuing a new certificate.
- **IR-167 O-4 — documentary inaccuracies.** Corrected in the new regression report: staged and unstaged whitespace are separated into distinct cases, and IR-166's findings are referred to as F-1 and F-2.
- **O-5 (new observation) — the certificate path is single-use per branch.** Because D2 requires the certificate path to have been introduced exactly once in `HEAD`'s history, every corrective or successor execution cycle must issue its certificate at a *new* path and delete the previous one. This is not a defect: the failure direction is closed, it was observed live rather than reasoned about, and it makes the authority object per-cycle in the same way ET-109 made ET-108's manifest obsolete. It is recorded because it is a standing operational constraint on every future cycle, and because a future cycle that reuses a path will fail closed with `independent execution anchor derivations disagree` — a message that does not, on its face, point at the real cause. A future task may wish to make that message name the certificate-history condition explicitly; this cycle does not widen its surface to do so.

## 8. IR-167 provenance

IR-167's own §27 discloses that the review artifact was first committed with a verdict of Approved with Observation, that the post-commit acceptance run then failed and produced B-1, that the verdict changed to Rejected, and that the correction was applied by amending the same review commit rather than adding a second one, so that the successor policy under review was not itself violated by the review. Git shows one commit at the IR-167 path, `7ec1600d...`, consistent with an amendment rather than a second commit.

This cycle preserves that disclosure verbatim. IR-167 is not re-verdicted, its amendment history is not removed, and no claim is made anywhere in this cycle that ET-109 was ever Approved. Its formal verdict is and remains **Rejected**.

## 9. Committed scope

| Status | Path |
| --- | --- |
| M | `evidence/et-105/run-native-context-b-local-configuration-observation.ps1` |
| M | `evidence/et-105/run-native-context-b-pre-observation-diagnostic.ps1` |
| D | `evidence/et-105/execution-authority-certificate.json` |
| A | `evidence/et-105/execution-authority-certificate-et-109-r1.json` |
| A | `evidence/et-105/et-109-r1-production-path-execution-authority-and-history-audit-regression.ps1` |
| A | `evidence/et-105/et-109-r1-production-path-execution-authority-and-history-audit-regression.md` |
| A | `tasks/ET-109-R1-per-commit-audit-allowlist-construction-and-regression-fidelity-correction.md` |

The certificate changes are mechanically required: the helper blobs change, the governance anchor and mandated successor path advance one cycle, and D2 forbids reusing a certificate path that has already been introduced (§2, O-5). Retaining the ET-109 certificate would leave a second, unread authority-shaped object at a fixed path, which is the reason ET-109 gave for deleting the ET-108 binding manifest. Nothing outside the ET-105 evidence area and `tasks/` is touched. No unrelated untracked material is staged.

The ET-109 regression harness and report are retained unmodified. They are superseded evidence, not authority objects, and IR-167 B-2 assessed them in the state in which they remain.

## 10. Post-commit acceptance on the formal repository

IR-167 §25 named the mandatory acceptance test: with the corrective object committed and its own review successor present, the shipped diagnostic must exit 0 with a non-empty audited transition set. It was executed in two stages. No commit identity of this commit is quoted here, because this record is part of the commit it would name.

**Stage 1 — corrective `HEAD`, successor range empty.** The shipped diagnostic helper was executed against the formal repository. Exit code **0**, `completed = true`, **12 of 12 stages completed**, zero exceptions. Branch `main`; parent equal to the governance anchor `7ec1600d...`; both derivations agree on the execution anchor and it equals `HEAD`; `executionAnchorParent` equals the governance anchor; execution and current blobs equal on both helpers — `e3ca01f2d092a2e8c563b50bea9682a43387bda5` and `4f0564ad7bedc801c298526a4f4b2320c6f0dbfe`; `successorCommitCount = 0`, `auditedTransitionCount = 0`, `auditAllowlistEntryCount = 22`, `allReachableCommitCount = 0`; staged and unstaged both empty; `diffCheckExitCode = 0`. Safety flags: `outboundNetworkRequestsIntentionallyIssued = false`, `et105ObservationCommandsExecuted = false`, `evidenceDirectoryCreated = false`. The ET-105 main observation helper was not executed and no evidence directory was created.

**Stage 2 — corrective commit plus one future review successor, on disposable clones.** The formal repository was cloned to `%TEMP%` twice, once per helper. In each clone exactly one commit was added, adding only the mandated IR-168 path, and the raw transition was confirmed to be `:000000 100644 … A<TAB>tasks/IR-168-…md`. The shipped baseline gate sequence of the helper under test was then executed verbatim against the clone with the **real production constants** — no governance-anchor, successor-path or successor-bound override — and the real certificate and helper blobs.

| Helper | Decision | Successor commits | Audited transitions | Audit allowlist entries | Audited transition |
| --- | --- | ---: | ---: | ---: | --- |
| `run-native-context-b-pre-observation-diagnostic.ps1` | **PASS** | 1 | 1 | 24 | `A`, `000000` -> `100644`, IR-168 path |
| `run-native-context-b-local-configuration-observation.ps1` | **PASS** | 1 | 1 | 24 | `A`, `000000` -> `100644`, IR-168 path |

This is the exact state at which ET-109 failed, and it is the state that IR-167 §17 recorded as the divergence between the algorithm and the shipped artifact. Both shipped helpers now accept it, and the audited transition fields were parsed out of real `git diff-tree` output rather than inferred, so the per-commit audit is proven to have executed. ET-109 §4 requirement D — the mandated review successor must be able to exist without invalidating the gate — is satisfied.

No formal-repository state was created or modified by stage 2; the clones and all synthetic material were deleted. Stage 1 wrote nothing. **The real post-review diagnostic on the formal repository must still be run once the IR-168 reviewer commits the actual review object**; this record does not substitute for it.

## 11. Attempt boundary

Human Context B **Attempt 5 remains unauthorized and unexecuted**. This record does not authorize it. The ET-105 main observation helper was not executed. No `context-b-*` evidence was created, no network activity was initiated, no Python Install Manager, Candidate A, offline-index or Tcl/Tk action was taken, and no system configuration was changed. This record claims no ET-105 completion, no Candidate A qualification, no Tcl/Tk qualification, no blocker discharge, no release readiness and no release authorization. Nothing was pushed, tagged or released.

The disposition is **ready for a new organization-independent review**, and nothing beyond that.
