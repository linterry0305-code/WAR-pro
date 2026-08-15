# ET-109-R1 Production-Path Execution Authority and Full Commit-Range Audit Regression Report

| Field | Value |
| --- | --- |
| Date | 2026-08-15 |
| Harness | `evidence/et-105/et-109-r1-production-path-execution-authority-and-history-audit-regression.ps1` |
| Supersedes | `evidence/et-105/et-109-execution-authority-and-history-audit-regression.ps1` / `.md` (IR-167 B-2) |
| Certificate path exercised | `evidence/et-105/execution-authority-certificate-et-109-r1.json` |
| Runtime | Windows PowerShell Desktop 5.1.26100.9168 |
| Result | **80 of 80 cases agree with expectation**; `allowlistConstructionDefectCases = 0` |
| Boundary | No ET-105 observation, no Python Install Manager action, no network activity, no Candidate A / offline-index / Tcl/Tk action, no system-configuration change, no `context-b-*` evidence, no push / tag / release. Human Context B Attempt 5 remains unauthorized and unexecuted. |

## 1. Why this harness exists

IR-167 finding **B-2** established that the ET-109 harness did not implement the exact-vector allowlist layer at all. It called Git directly through `Invoke-GitChecked` and contained no analogue of `New-GitBaselineProcessAllowlist`, `New-GitExecutionAnchorProcessAllowlist`, `New-GitCommitAuditProcessAllowlist` or `Invoke-AllowlistedGitBaselineProcess`. The layer it omitted was exactly the layer that carried blocking finding **B-1**, so case A02 — the legitimate-successor case — reported PASS while both shipped helpers failed it, and every successor-bearing case reported a fail-closed reason the shipped helpers never reached.

This harness removes the replica entirely rather than improving it.

## 2. Fidelity model — no replica, no equivalence assumption

The harness holds no copy of the baseline gate. For each of the two shipped helpers it:

1. reads the helper source read-only from the formal repository working tree and rejects it unless it carries a UTF-8 BOM;
2. splits the source at the `# --- ET-109 DEFINITIONS END ---` marker, writes the definition-only prefix to a disposable file, parses it under Windows PowerShell 5.1 and **dot-sources it**;
3. extracts the statement sequence between `# >>> ET-109 BASELINE GATE SEQUENCE BEGIN` and `# <<< ET-109 BASELINE GATE SEQUENCE END` and **executes those shipped bytes verbatim** via `[scriptblock]::Create`, dot-sourced into the case scope.

Every regression therefore exercises the shipped Git command-vector construction, allowlist construction, allowlist lookup, executable validation, argument-count validation, per-argument comparison, process invocation, exit-code handling and per-commit audit. There is no harness-side copy of any of those, so no equivalence assertion is required and none is claimed: the assertion is replaced by identity.

The only divergence from a production run is the value of three script-scope constants — `$governanceAnchorCommit`, `$allowedGovernanceSuccessorPaths`, `$maxGovernanceSuccessorCommits` — which a synthetic repository cannot inherit from the formal repository. That divergence is data, not code. The ET-109 report's claim of "byte-for-byte the same logic" is not repeated as a claim here; it is a mechanical property of how the harness loads the gate.

Loaded helper identities recorded by the run:

| Helper | Bytes | Git blob | SHA-256 | Definition-prefix SHA-256 | Gate-sequence SHA-256 |
| --- | ---: | --- | --- | --- | --- |
| `evidence/et-105/run-native-context-b-local-configuration-observation.ps1` | 47,787 | `e3ca01f2d092a2e8c563b50bea9682a43387bda5` | `1D6087A307D21C3E7AD0016594003BE82D5EA78016BDBC97B77462257CF18715` | `C8F485C29E1F8D9DBF602C5FFC5E4F512A920651B7B13E4EE75559669906FD80` | `40C89A479B28FD4F2C953F50A24EFB14D7CE4700B3A2F246DE4C9800F0803194` |
| `evidence/et-105/run-native-context-b-pre-observation-diagnostic.ps1` | 45,277 | `4f0564ad7bedc801c298526a4f4b2320c6f0dbfe` | `FA786B9CB14E6B962D5B050A23761B5B567812E24A190AB762E1FFEAB7D4193D` | `7E3BEB80FAC9E5731FD5BC17EABC6325BA7CFC8D0BCC31BF8FE47C7B45869A03` | `F7474EFB72EBE8FCA37060203894BFFBDB43D9471A4893D734A41E1C574413EB` |

The gate-sequence SHA-256 of each helper is unchanged from the first assembly of this cycle; only the definition prefix changed, when `$executionAuthorityCertificatePath` advanced to the per-cycle path required by derivation D2 (ET-109-R1 record §2 and O-5). The file SHA-256 values are of the LF working-tree bytes; `core.autocrlf` is `true` in this repository, so the Git blob identity is the authoritative one and is what both the certificate and the helpers' own `git hash-object --path=` check compare.

Every case is executed twice, once against each helper, so both shipped implementations are evidenced independently. 80 = (25 security cases + 3 acceptance cases) x 2 helpers + (3 structural cases x 4 range sizes x 2 helpers).

## 3. B-1 recurrence guard

Any case whose gate failure message is exactly `BASELINE_GATE_FAILED: Git command is not allowlisted.` is reclassified from `FAIL` to `ALLOWLIST_CONSTRUCTION_DEFECT` and counted separately, so a recurrence of B-1 can never be absorbed as a passing fail-closed result. The run reports `allowlistConstructionDefectCases = 0`.

## 4. Production-path acceptance

| Case | Helper | Result | Successor commits | Audited transitions | Audit allowlist entries |
| --- | --- | --- | ---: | ---: | ---: |
| P01 legitimate single IR-168 review successor | main | PASS | 1 | 1 | 24 |
| P01 legitimate single IR-168 review successor | diagnostic | PASS | 1 | 1 | 24 |
| P02 empty successor range | main | PASS | 0 | 0 | 22 |
| P02 empty successor range | diagnostic | PASS | 0 | 0 | 22 |
| P03 non-empty range executes the per-commit audit | main | PASS | 1 | 1 | 24 |
| P03 non-empty range executes the per-commit audit | diagnostic | PASS | 1 | 1 | 24 |

P01 is the case IR-167 recorded as the shipped-helper failure and the harness false PASS. It now passes against the shipped code.

P03's assertion is not the PASS verdict. It requires `auditedTransitionCount = 1`, `auditAllowlistEntryCount = 24`, and an audited transition record whose `status`, `sourceMode`, `destinationMode` and `path` were parsed out of real `git diff-tree -r --no-renames --no-commit-id` output. Those four fields cannot exist unless the per-commit loop body executed against a real Git process, so the loop is proven reached rather than assumed. `auditedTransitionCount` and `auditAllowlistEntryCount` are new fields on the audit result object and are also emitted in the diagnostic helper's live JSON envelope.

## 5. B-1 structural regressions

`New-GitCommitAuditAllowlist` is called directly with range sizes N = 0, 1, 2, 3 against both helpers.

| Case | Assertion | Result |
| --- | --- | --- |
| P04 | final allowlist count is exactly `22 + 2N`, and the range layer is exactly 22 | PASS for N = 0, 1, 2, 3, both helpers |
| P05 | no element is an array, and every element's type is exactly `System.Management.Automation.PSCustomObject` | PASS for N = 0, 1, 2, 3, both helpers |
| P06 | every element has a scalar-string name, a scalar-string executable equal to the resolved Git path, an array argument vector, and only scalar-string arguments; per audited commit, the `rev-list --parents` entry has exactly 4 arguments and the matching name, and the `diff-tree` entry has exactly 5 arguments and the matching name | PASS for N = 0, 1, 2, 3, both helpers |

P04 is deliberately not a "count is 24" check. Under the defect the audit layer collapsed to a single nested element regardless of N — measured at 23 entries for N = 1, N = 2 and N = 3 alike — so a fixed expectation of 24 would not have detected the two- and three-commit cases. The assertion is parameterised in N.

## 6. Security regressions

All executed through the shipped gate, both helpers, identical outcomes. The rejection reason is recorded for every case, because under B-1 every successor-bearing case rejected at the allowlist lookup rather than at the intended control.

| Case | Expected | Actual | Rejecting control |
| --- | --- | --- | --- |
| S01 unauthorized product commit | FAIL | FAIL | successor tree transition is not an authorized addition |
| S02 unauthorized committed main-helper change | FAIL | FAIL | current executing helper identity does not match the authorized execution anchor |
| S03 unauthorized committed diagnostic-helper change | FAIL | FAIL | current executing helper identity does not match the authorized execution anchor |
| S04 unauthorized commit then exact revert, `tree(anchor) == tree(HEAD)` asserted | FAIL | FAIL | successor tree transition is not an authorized addition |
| S05 IR review path plus an unauthorized second path in one commit | FAIL | FAIL | successor commit changes an unauthorized number of tracked paths |
| S06 IR review commit followed by an unauthorized second commit | FAIL | FAIL | successor tree transition is not an authorized addition |
| S07 rename an existing tracked file into the allowlisted path | FAIL | FAIL | successor commit changes an unauthorized number of tracked paths |
| S08 allowlisted path added, deleted, re-added | FAIL | FAIL | successor tree transition is not an authorized addition |
| S09 allowlisted path committed with mode `100755` | FAIL | FAIL | successor tree transition has an unauthorized file mode |
| S10 merge commit inside the successor range | FAIL | FAIL | successor range contains history outside the first-parent chain |
| S11 wrong governance anchor | FAIL | FAIL | independent execution anchor derivations disagree |
| S12 alternate execution anchor, certificate re-committed later | FAIL | FAIL | the execution authority certificate path was changed after the execution anchor |
| S13 copied certificate at a decoy path | FAIL | FAIL | successor commit changes an unauthorized path |
| S14 certificate deleted then re-added | FAIL | FAIL | the execution authority certificate path was changed after the execution anchor |
| S15 certificate widens `allowedSuccessorPaths` | FAIL | FAIL | certificate declares an unauthorized successor path set |
| S16 certificate raises `maxSuccessorCommits` | FAIL | FAIL | certificate declares an unauthorized successor commit count |
| S17 certificate names a different governance anchor | FAIL | FAIL | certificate names a different governance anchor |
| S18 certificate absent from history | FAIL | FAIL | the certificate path has no committed history |
| S19 working-tree main-helper modification | FAIL | FAIL | current executing helper identity does not match the authorized execution anchor |
| S20 working-tree diagnostic-helper modification | FAIL | FAIL | current executing helper identity does not match the authorized execution anchor |
| S21 staged tracked drift | FAIL | FAIL | tracked drift present |
| S22 unstaged tracked drift | FAIL | FAIL | tracked drift present |
| S23 branch is not `main` | FAIL | FAIL | branch mismatch |
| S24 empty successor commit | FAIL | FAIL | successor commit changes an unauthorized number of tracked paths |
| S25 unstaged whitespace defect | FAIL | FAIL | `git diff --check` exit 2, surfaced with full command telemetry |

S04 asserts tree equality between the anchor and `HEAD` during fixture construction and aborts the case as a setup failure if the revert did not actually produce identical trees, so the mandatory revert-attack criterion is measured rather than assumed. It is now rejected by the per-commit transition audit — the control IR-166 F-2 required — and no longer as a side effect of a defective allowlist.

S25's reason string embeds the case-specific working directory, which is the only textual difference between the two helpers' recorded reasons across the whole matrix; the mechanism and the rejecting control are identical.

## 7. Accuracy notes carried forward from IR-167

- IR-167 O-4 records that the ET-109 harness case E03 attributed whitespace rejection to `git diff --check`, which holds for unstaged whitespace but not for staged whitespace, where the staged-drift gate rejects first. This harness separates the two: S25 is stated as an **unstaged** whitespace defect, and staged content is covered by S21 as staged tracked drift.
- IR-167 O-4 also records that ET-109 regression report §3 labelled an IR-166 finding `B-2` where IR-166 numbers it `F-2`. This report refers to IR-166's findings as F-1 and F-2 and to IR-167's findings as B-1 and B-2.

## 8. Safety envelope emitted by the run

`outboundNetworkRequestsIntentionallyIssued = false`, `pythonInstallManagerInvoked = false`, `et105ObservationCommandsExecuted = false`, `candidateAOrTclTkActionsExecuted = false`, `systemConfigurationChanged = false`, `contextBEvidenceCreated = false`, `formalRepositoryModified = false`, `formalRepositoryHelperSourcesReadReadOnly = true`.

The last flag is a deliberate change from the ET-109 harness, which reported `formalRepositoryTouched = false`. This harness must read the two shipped helper source files to achieve production-path fidelity. That access is read-only and is reported rather than concealed. All synthetic repositories are created under `%TEMP%` and are deleted at the end of the run.
