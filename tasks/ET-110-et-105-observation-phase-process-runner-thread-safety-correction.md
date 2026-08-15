# ET-110 ET-105 Observation-Phase Process-Runner Thread-Safety Correction

| Field | Value |
| --- | --- |
| Date | 2026-08-15 |
| Trigger | ET-105 Human Context B Attempt 5 — unclassified host-level termination during the observation phase, evidenced by an empty `evidence/et-105/context-b-20260815-101118-985/` directory. No prior Work Order, Execution Record, or Organization-Independent Review had reached ET-105's observation phase before this session; Attempts 1–4 all stopped at pre-observation gates. |
| Investigating session authority | A fresh Claude Code session with no prior exposure to this repository, `wuzhi-invest-skill`, or the ET-105/ET-109 lineage, operating under an explicit authority boundary that excludes: rerunning Attempt 5, Attempt 6, the ET-105 main observation helper as an execution entry point, the Python Install Manager, Candidate A, the offline-index mechanism, Tcl/Tk, any system/network/proxy/firewall/registry mutation, and any push/tag/release. |
| Form | New sequential execution-task identifier (`ET-110`), not `ET-105-R1`. See §1 for why, including the governance-decision flag this section carries. |
| Governance anchor | `d745f4b9f4e4883708f83eeeb2d2ae23e676b543` (IR-168, Approved with Observation, the most recent existing organization-independent review commit at the time this record was authored) |
| Superseded certificate | `evidence/et-105/execution-authority-certificate-et-109-r1.json` (deleted; its one authorized successor was already consumed by the IR-168 commit, which is this record's governance anchor) |
| Authority boundary | This record authorizes no ET-105 observation via the main helper as an entry point, no Human Context B Attempt 6, no Python Install Manager action, no Candidate A / offline-index / Tcl/Tk action, no network activity, no system configuration change, no push, no tag, no release. |
| Disposition | Ready for a new organization-independent review. Not an approval of ET-105, of Attempt 5, or of Attempt 6. |

## 1. Why this is ET-110 and a governance decision this record does not finalize

Repository precedent (ET-109-R1 §1) distinguishes two corrective forms: `-R1` is used when a correction introduces no new technical design and only binds already-reviewed material or corrects stale metadata; a new sequential identifier is used when a defect requires design-level correction and, in the two prior instances of that precedent (ET-108, ET-109), followed an Organization-Independent Review rejecting the predecessor object outright.

Neither prior pattern matches this case exactly. This correction is not a response to an IR rejection — no IR has ever reviewed ET-105's observation phase, because no attempt reached it before Attempt 5. The closest precedent is `ET-106`, which corrected a different defect in the same ET-105 helpers (the pre-observation Git baseline runner) under the same circumstance — a defect found by direct investigation, not by IR rejection — and which repository precedent resolved with a new sequential identifier (`ET-106`) rather than a hypothetical `ET-105-R1`, precisely because the correction target was ET-105's *helper implementation*, not a design previously blessed by an IR that then needed a narrow follow-up. This record's correction is structurally the same shape as ET-106's: a different pre-existing ET-105 helper defect (this time in the observation-phase process runner rather than the pre-observation Git baseline runner), found by direct investigation, corrected without changing the ET-105 Work Order's objective, authority model, or observation scope.

On that basis this record is filed as `ET-110`, the next unused sequential identifier (`tasks/` contains ET-000 through ET-109 plus ET-109-R1 and no ET-110; `IR-168` is the highest existing review). **This numbering decision is offered on the strength of that precedent parallel, not asserted as beyond dispute.** `ET-105-R1` remains a plausible alternative reading if a reviewer judges this correction closer in kind to a narrow bug-fix-and-rebind cycle than to ET-106's new-task pattern. Per this session's own operating instructions, this identifier is not to be silently invented and defended as settled; it is a candidate grounded in the closest available precedent, and final numbering remains a governance decision for the Organization-Independent Review of this record.

## 2. Attempt 5 boundary reconstruction (fresh, this session)

Reconstructed from Git objects and the filesystem only, independent of any prior session's account:

- `evidence/et-105/context-b-20260815-101118-985/` exists and is empty (confirmed via directory listing; zero files).
- The ET-105 main helper creates this run-id-stamped directory only *after* every precondition/identity/baseline/anchor/certificate/commit-range-audit/retained-log gate has passed (source lines 392–465 of the pre-correction file), and only ever writes JSON into it via `Write-JsonFile`, which is not called until after the entire observation loop completes (source lines 501–515). The directory's existence with no files is therefore proof that Attempt 5 passed every pre-observation gate — identity, non-admin, canonical root, governance-anchor resolution, dual anchor-derivation agreement, certificate schema/binding, both helper blobs matching the anchor-bound certificate, the full per-commit history audit, and clean staged/unstaged/`diff --check` state — and entered the observation loop, and that the run terminated before any `Write-JsonFile` call, i.e. before all ten observations (four `Invoke-AllowedProcess` calls followed by six cmdlet-based observations) completed. This is **Proven** from the gate structure and the directory's existence and emptiness; Attempts 1–4 never reached this state.
- No repository artifact of any kind records the exit code, host behavior, or console output of the real Attempt 5 run. This session found no log, transcript, evidence file, or task record anywhere in the repository naming an exit code for Attempt 5. **Any specific numeric exit code attributed to Attempt 5's termination is therefore an externally supplied claim, not a repository-evidenced fact, and this record does not treat it as proven.** §3 addresses what the shipped helper's own contract does and does not define, independent of whether that specific number is accurate.
- No evidence exists of which of the ten observations was in progress at termination. The finding in §4–§6 below establishes that the pre-correction `Invoke-AllowedProcess` pattern fails on the *first* call, with 100% reproducibility, independent of which of the four allowlisted commands is invoked — which is **Strongly Supported**, not Proven, as an account of Attempt 5's specific failure point, because the real Attempt 5 run's own telemetry does not exist to confirm it directly.
- Finalization (the `finalClassification` write) is **Proven not executed**: it is the last statement in the script and depends on every observation having already been added to the `$observations` list; no such classification exists on disk anywhere for this run.

## 3. Exit-code semantics — what the shipped helper contract does and does not define

The pre-correction main helper (`evidence/et-105/run-native-context-b-local-configuration-observation.ps1` as it stood at `HEAD = d745f4b9...` before this record) contains no `exit` statement, no `$host.SetShouldExit`, and no `[Environment]::Exit` call anywhere in its source. Every gate failure is a PowerShell `throw`, uncaught at script scope, which — for a script invoked non-interactively via `powershell.exe -File` — conventionally yields host exit code `1`, not `2`. (The separate diagnostic helper does call `exit 1` explicitly at several stage-failure points, but the diagnostic helper has no observation phase, invokes no `netsh`/`ipconfig`/`sc` command, and cannot be the source of an observation-phase termination.)

**The main helper's own contract does not define exit code `2` as meaning anything.** If Attempt 5's real termination did in fact report exit code `2`, that value's divergence from the script's own `throw`-based convention (which would read `1`) is itself evidence that the termination did not go through the script's normal terminating-error path — which is exactly what the reproduction in §5 independently demonstrates by an unrelated route. This record does not assign ET-105 semantic meaning to the number `2`; it is recorded here as an unproven external claim, addressed only insofar as the reproduction below happens to reproduce the same number by a mechanism that does not depend on having been told it in advance.

## 4. `Invoke-AllowedProcess` — technical analysis

Pre-correction (source lines 302–339 before this record):

```
$process.add_OutputDataReceived({ param($sender, $eventArgs) if ($null -ne $eventArgs.Data) { $stdout.Add($eventArgs.Data) } })
$process.add_ErrorDataReceived({ param($sender, $eventArgs) if ($null -ne $eventArgs.Data) { $stderr.Add($eventArgs.Data) } })
...
$process.BeginOutputReadLine()
$process.BeginErrorReadLine()
$process.WaitForExit()
$process.WaitForExit()
```

This subscribes .NET events directly via `add_OutputDataReceived` / `add_ErrorDataReceived` rather than through `Register-ObjectEvent`. `System.Diagnostics.Process` raises these events from a ThreadPool worker thread as each redirected-stream line completes asynchronously — a thread with no PowerShell pipeline or runspace affinity. A scriptblock subscribed this way is invoked directly on that worker thread by the CLR, not marshaled onto the engine's own event queue the way `Register-ObjectEvent` does it. Windows PowerShell 5.1's engine and session-state model are not designed to have script code invoked concurrently from an arbitrary non-pipeline thread while the pipeline thread is itself blocked in a native wait (`WaitForExit`); this is a documented community-known hazard distinct from the redirected-stream deadlock that `BeginOutputReadLine`/`BeginErrorReadLine` (correctly) avoids. The same file's own `Invoke-AllowlistedGitBaselineProcess` (used for every Git command in the same helper) already avoids the event-subscription mechanism entirely, using `ReadToEndAsync()` plus `WaitForExit()` instead — the two functions used two different concurrency patterns for structurally the same problem, and only one of the two was hazardous.

Candidate root causes, graded:

| Candidate | Grade |
| --- | --- |
| Raw `add_OutputDataReceived`/`add_ErrorDataReceived` scriptblock invoked from a non-pipeline ThreadPool thread destabilizes the Windows PowerShell 5.1 host, independent of output volume or of an exception inside the callback | **Proven** — see §5 |
| High output volume (e.g. `ipconfig /all`) is a necessary trigger | **Unsupported** — reproduction in §5 crashes identically on `netsh winhttp show proxy`, whose entire output is 62 bytes on one line |
| An unhandled exception thrown inside the callback body crashes the process | **Unsupported** as the mechanism here — a guarded variant with an inner `try/catch` around every callback body crashed identically to the unguarded (shipped) variant; no `callbackExceptions` were ever recorded |
| The double `WaitForExit()` call itself is the defect | **Unsupported** — the safe `ReadToEndAsync` pattern also calls `WaitForExit()` (once) with no failure across all trials; the double call is present in the crashing variant but its removal alone was not tested in isolation, so this is not ruled out as a contributing factor, only as the primary mechanism |
| The termination is specific to this host/environment rather than to the pattern | **Unsupported** — 100% reproduction rate (40/40) across two independent test sessions on the same documented environment (Windows PowerShell 5.1.26100.9168) that this repository's own IR-168 used for its own live reproduction |

## 5. Controlled reproduction — methodology and results

No ET-105 helper, Attempt 6, or Manager was invoked. A standalone, disposable harness (not committed to this repository) was built outside `wuzhi-invest-skill` under a session scratch directory, isolated per trial by spawning each trial as its own `powershell.exe -NoProfile -NonInteractive -File ...` child process, so that a host-level crash in a trial would be visible as that child's exit code without affecting the orchestrating session. Each trial wrote its own telemetry (thread IDs, callback counts, process lifecycle state) to disk *before* the risk point, so a crash still leaves partial evidence.

Three patterns were tested against the real four ET-105 read-only commands (`netsh winhttp show proxy`, `ipconfig /all`, `ipconfig /displaydns`, `sc query bits`):

1. **callback-guarded** — the pre-correction event-subscription pattern, with an added inner `try/catch` around each callback body (diagnostic only; not what shipped).
2. **callback-unguarded-production-fidelity** — byte-for-byte fidelity to the shipped pre-correction `Invoke-AllowedProcess` wiring.
3. **safe-readtoendasync** — the corrected pattern (`ReadToEndAsync()` + `WaitForExit()`), matching this repository's own pre-existing `Invoke-AllowlistedGitBaselineProcess`.

| Pattern | Commands x iterations | Host-level terminations | Exit code(s) observed | Telemetry ever reached "finished" |
| --- | --- | ---: | --- | --- |
| callback-guarded | 4 x 5 = 20 | 20 / 20 | `2` every time | 0 / 20 |
| callback-unguarded-production-fidelity | 4 x 5 = 20 | 20 / 20 | `2` every time | 0 / 20 |
| safe-readtoendasync | 4 x 5 = 20 | 0 / 20 | n/a (clean exit 0) | 20 / 20 |

An initial single-iteration pass across all three patterns and all four commands (12 trials) showed the identical split (8/8 callback-pattern crashes at exit code 2, 4/4 safe-pattern clean exits) before the larger batch above was run, and one trial was additionally run dot-sourced directly inside this session's own interactive shell rather than as a spawned child, to confirm the crash is a genuine host termination rather than an artifact of the child-process harness: it terminated the invoking shell itself at exit code 2 with zero further output, matching the isolated-child trials exactly. Total: 40/40 callback-pattern trials terminated at host exit code 2; 20/20 safe-pattern trials completed cleanly; 0 exceptions were ever recorded in the guarded variant's `callbackExceptions` telemetry field before termination.

**The async-callback-versus-host-termination hypothesis is graded Proven** on the strength of this reproduction: 100% reproducibility, reproduced independently via two different invocation methods (isolated child process and direct in-session), reproduced identically on both a guarded and an unguarded variant (ruling out an unhandled in-callback exception as the mechanism), reproduced on the lowest-output command tested (`netsh winhttp show proxy`, 62 bytes) as reliably as on the highest (`ipconfig /displaydns`, 14,357 bytes), and reproducing the same exit code (`2`) that this record's trigger externally reported for the real Attempt 5, on the identical documented Windows PowerShell 5.1.26100.9168 environment this repository's own IR-168 used.

What remains **not** proven: that the real Attempt 5 crashed on its first observation call specifically (as opposed to a later one — see §2), and that exit code `2` is the CLR's or Windows PowerShell 5.1's *general* contract for this failure class rather than a value specific to this host's configuration. Both are immaterial to the correction in §6, which removes the hazardous pattern regardless of which call or exact code was involved.

## 6. Minimal production fix

Applied to `evidence/et-105/run-native-context-b-local-configuration-observation.ps1` only. `Invoke-AllowedProcess`'s allowlist-matching logic (name/executable/argument-count/per-argument case-sensitive comparison) is unchanged. Its process-invocation body is replaced with the same pattern already used, in the same file, by `Invoke-AllowlistedGitBaselineProcess`:

```
$stdoutTask = $process.StandardOutput.ReadToEndAsync()
$stderrTask = $process.StandardError.ReadToEndAsync()
$process.WaitForExit()
$stdoutText = $stdoutTask.GetAwaiter().GetResult()
$stderrText = $stderrTask.GetAwaiter().GetResult()
```

No `add_OutputDataReceived`, `add_ErrorDataReceived`, `BeginOutputReadLine`, or `BeginErrorReadLine` call remains anywhere in the file. The returned object's shape (`name`, `filePath`, `arguments`, `timestampUtc`, `exitCode`, `stdout`, `stderr`) is unchanged, so none of the four call sites in the observation loop (source lines 468–471) required modification. No observation semantic, allowlist entry, classification rule, or ET-105 scope item changed.

**Deadlock-safety reasoning:** both `ReadToEndAsync()` calls are issued *before* `WaitForExit()`, exactly mirroring the already-reviewed `Invoke-AllowlistedGitBaselineProcess`. This avoids the classic redirected-stream deadlock (blocking on process exit while an unread, full OS pipe buffer stalls the child) because both streams are being actively drained by the asynchronous reader tasks concurrently with the wait, and `GetAwaiter().GetResult()` only blocks after `WaitForExit()` has already returned, by which point both tasks are known to be complete or completing. This is the same reasoning this repository's own static-safety review already applied to the Git runner; it was not independently re-derived for this fix, it was reused, because it is the same shape of problem.

**Verified in Windows PowerShell 5.1.26100.9168**, not merely reasoned about: see the regression in §7.

The diagnostic helper (`run-native-context-b-pre-observation-diagnostic.ps1`) contains no `Invoke-AllowedProcess`, no observation phase, and no `netsh`/`ipconfig`/`sc` invocation of any kind — its only process runner is the already-safe `Invoke-AllowlistedGitBaselineProcess`. It required no behavioral change.

## 7. Regression-fidelity verification

`evidence/et-105/et-110-observation-process-runner-regression.ps1` holds no replica of `Invoke-AllowedProcess`. It requires the shipped main helper's UTF-8 BOM, extracts the definitions-only prefix at the existing `# --- ET-109 DEFINITIONS END ---` marker (the same fidelity mechanism `et-109-r1-production-path-execution-authority-and-history-audit-regression.ps1` already uses), parses it standalone, and dot-sources it — so the regression calls the shipped, corrected `Invoke-AllowedProcess` verbatim.

Run as an isolated `powershell.exe -File` child process against all four real ET-105 commands, ten iterations each (40 calls total): **40 / 40 succeeded, exit code 0 every call, non-empty stdout every call, zero host-level terminations**, and the enclosing child process itself exited 0. Full results and hashes are in `evidence/et-105/et-110-observation-process-runner-regression.md`.

## 8. Failure-atomicity assessment (Phase H)

Attempt 5 also exposed that the evidence directory is created before any observation runs, but every JSON file is written only after the full observation loop completes (`Write-JsonFile` calls at source lines 501–515 occur after the `$observations` list is fully populated). A crash mid-loop — exactly what happened — therefore leaves a created-but-empty directory with no record of which observations, if any, had already succeeded before termination.

This record assesses that as a **useful observation, not a necessary remediation for this correction to be complete**. The root cause identified and fixed in §4–§6 removes the mechanism that caused mid-loop termination in the first place; with it removed, the 40/40 regression in §7 completed the full ten-observation-equivalent sequence (four `Invoke-AllowedProcess` calls times ten iterations, standing in for the real ten-observation run) without any crash, so the atomicity gap is no longer known to be reachable by the mechanism under investigation. Adding per-observation atomic persistence or a progress journal would be a defensible future hardening — it would make a *different, currently unknown* class of mid-run failure more diagnosable — but it is a scope expansion beyond what §4–§7 establish is required, and this record does not make it, consistent with the instruction not to enlarge scope unbidden. A future task may wish to propose it explicitly, as its own decision.

## 9. Preserved trust model and observations carried, not discharged

No authority model, anchor-derivation rule, certificate schema, successor policy, or ET-105 observation allowlist is changed by this cycle. The governance anchor advances from `7ec1600d...` (IR-167) to `d745f4b9...` (IR-168, the record this correction's own IR review will follow), the mandated successor path advances to the `IR-169` path named in the reissued certificate, and the certificate is reissued at a new per-cycle path per the same single-use-per-branch constraint (`ET-109-R1` §2, O-5) that has governed every prior cycle — not a new rule.

Carried unchanged from IR-167/ET-109-R1/IR-168, and not reassessed by this record: O-1 (residual in-repository trust root), O-2 (`Test-GitExecutableResolutionRegression` remains a dead check against a hardcoded literal), O-3 (the two-state certificate validity window), O-4 (documentary corrections, already applied), O-5 (certificate path single-use per branch).

## 10. Committed scope

| Status | Path |
| --- | --- |
| M | `evidence/et-105/run-native-context-b-local-configuration-observation.ps1` |
| M | `evidence/et-105/run-native-context-b-pre-observation-diagnostic.ps1` |
| D | `evidence/et-105/execution-authority-certificate-et-109-r1.json` |
| A | `evidence/et-105/execution-authority-certificate-et-110.json` |
| A | `evidence/et-105/et-110-observation-process-runner-regression.ps1` |
| A | `evidence/et-105/et-110-observation-process-runner-regression.md` |
| A | `tasks/ET-110-et-105-observation-phase-process-runner-thread-safety-correction.md` |

Nothing outside the ET-105 evidence area and `tasks/` is touched. No unrelated untracked material in this repository (`.et096/`, `wheelhouse/`, other `evidence/et-0[9][0-9]` / `et-10[0-4]` directories, or other pending `tasks/ET-091`–`ET-102` files already present as untracked before this session) is staged.

## 11. Attempt boundary

Human Context B **Attempt 6 remains unauthorized and unexecuted**. This record does not authorize it. The ET-105 main observation helper was not executed as an entry point by this session — only its definitions-only prefix was dot-sourced by the regression in §7, which creates no `context-b-*` evidence directory and performs no baseline/anchor/certificate gate sequence. Attempt 5's own evidence directory, `evidence/et-105/context-b-20260815-101118-985/`, was read (listed) but not written to, deleted, or otherwise modified by this session. No network activity was initiated, no Python Install Manager, Candidate A, offline-index, or Tcl/Tk action was taken, and no system configuration was changed. Nothing was pushed, tagged, or released.

The disposition is **ready for a new organization-independent review**, and nothing beyond that.
