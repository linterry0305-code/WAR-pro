# IR-169 Organization-Independent Review of ET-110 Observation-Phase Process-Runner Thread-Safety Correction

| Field | Value |
| --- | --- |
| Date | 2026-08-15 |
| Reviewed object | `25a3a0efe3915797238ad7f0dbd3b56424b642e9` |
| Reviewed-object parent | `d745f4b9f4e4883708f83eeeb2d2ae23e676b543` (IR-168 review commit) |
| Commit subject | `docs(et-110): fix ET-105 observation-phase process-runner host termination` |
| Review method | Fresh Git-object reconstruction; an independently authored, disposable, out-of-repository harness comparing the pre-correction callback pattern against the corrected `ReadToEndAsync` pattern on the real four ET-105 commands (20 callback-pattern trials + 8 unguarded-fidelity trials + 12 safe-pattern trials); an independently authored deadlock-stress harness against the corrected pattern (stdout-only, stderr-only, concurrent stdout+stderr, non-zero exit with output, zero-output, and 20x repeated-call cases); PowerShell 5.1 `PSParser`/`Language.Parser` syntax verification of the shipped bytes; SHA-256 and BOM verification of every reviewed blob against the Git object store; live execution of the shipped console-only diagnostic helper against the formal repository, before this review commit. |
| Formal verdict | **Approved with Observation** (final — mandatory post-commit acceptance closed per §22, actual result recorded 2026-08-15 by amending this commit) |
| Attempt 5 | Not authorized and not executed by this review. Attempt 6 not authorized and not executed. |

## 1. Independence gate

1. Participation in ET-105 root-cause investigation — No.
2. Participation in the async-callback reproduction — No.
3. Participation in the `Invoke-AllowedProcess` correction — No.
4. Participation in the ET-110 regression harness design/execution — No.
5. Participation in the ET-110 certificate reissue — No.
6. Participation in the ET-110 governance-record authoring — No.
7. Session or transcript continuity with any of the above — No.

Disclosure: this session's only prior context in the conversation is an unrelated project (a personal Obsidian vault, a separate repository on the same machine). It had no prior exposure to `wuzhi-invest-skill` or the ET-105/ET-109/ET-110 lineage before this review began. This exact disclosure sentence structure mirrors IR-168's own — this reviewer independently re-derived every claim below from Git objects and live command execution rather than accepting that resemblance as informative, and flags it here only as an observation, not as evidence of anything.

## 2. Fresh repository baseline

Captured via `git` at review start, before this review commit existed:

| Item | Value |
| --- | --- |
| Repository root | `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill` |
| Branch | `main` |
| `HEAD` | `25a3a0efe3915797238ad7f0dbd3b56424b642e9` |
| `HEAD` parent | `d745f4b9f4e4883708f83eeeb2d2ae23e676b543` |
| `origin/main` | ahead 147 (per local remote-tracking ref; no live `fetch` performed by this review) |
| Staged / tracked-unstaged | none (`git status --porcelain`, `git diff HEAD --stat` both empty) |
| `git diff --check` | clean |
| Tags | `v0.1.0`, `v0.2.0`; neither contains `HEAD` |
| Worktrees | one, `main`, at the repository root |
| `git fsck --full --strict` | no errors/missing/corrupt objects; only pre-existing dangling blobs/trees (185), a normal artifact of prior history rewrites, not evidence of tampering |
| Untracked material | `.et096/`, `evidence/et-091..103/` (partial), `wheelhouse/`, `tasks/ET-091..102`, `tasks/IR-147`, `tasks/IR-156` — all pre-existing, outside the ET-105 evidence area, not used as review evidence, not staged by this review |

## 3. ET-110 commit identity and reviewed file set

Both hashes supplied as external input to this review (`25a3a0efe3915797238ad7f0dbd3b56424b642e9` and parent `d745f4b9f4e4883708f83eeeb2d2ae23e676b543`) were independently confirmed to be real, valid 40-character commit ids equal to the actual `HEAD` and its actual first parent — not accepted on the strength of having been supplied. `git log --all --oneline` shows exactly one commit in the entire history mentioning ET-110 or ET-105 by name in its subject: this commit itself; the ET-105 body of work is real (26+ tracked files under `evidence/et-105/` and `tasks/ET-105*`/`tasks/ET-106*`/`tasks/ET-110*`) but its lineage lives in file content and prior commits (`ET-105`, `ET-106`, `ET-106-R1`, `ET-107`, `ET-108`, `ET-109`, `ET-109-R1`, reviewed by `IR-163` through `IR-168`), not in a chain of commits individually titled "ET-105".

`git diff d745f4b9... 25a3a0e...` returns exactly seven changed paths, matching ET-110 §10 verbatim: two modified (`run-native-context-b-local-configuration-observation.ps1`, `run-native-context-b-pre-observation-diagnostic.ps1`), one deleted (`execution-authority-certificate-et-109-r1.json`), four added (the ET-110 certificate, the ET-110 regression `.ps1`/`.md`, and the ET-110 task record itself). No file outside `evidence/et-105/` or `tasks/` is touched.

SHA-256 and BOM, computed directly from `git show HEAD:<path>` (not from the working tree):

| Path | SHA-256 | BOM |
| --- | --- | --- |
| `run-native-context-b-local-configuration-observation.ps1` | `91ED69235E748474B778E181B756E4AD225373682FEC81A83F2363B46D325A0E` | UTF-8 BOM present |
| `run-native-context-b-pre-observation-diagnostic.ps1` | `426E3664361013971C0829758166F46A2BAB455F24EDC8300DAEB0F9979C711F` | UTF-8 BOM present |
| `execution-authority-certificate-et-110.json` | `F2B8BDFFD14B62CCEA1B1EE02043066BA0F5AEA843489125624D16ADFC525123` | none (JSON, not required) |
| `et-110-observation-process-runner-regression.ps1` | `830E6201EF7F421934F6023A79881C151E67280ADA0E5A71EC032A12A65B0D41` | none |

The main helper's SHA-256 matches the value the ET-110 regression report itself claims (`91ED6923...`), independently recomputed, not copied. `git rev-parse HEAD:evidence/et-105/run-native-context-b-local-configuration-observation.ps1` = `898cff7a7f13b1c2d251b167afc30159eaa8a68c` and `...pre-observation-diagnostic.ps1` = `13b83f3c218f209d7145bdb9122c3aa244578933`; both match `mainHelperBlob`/`diagnosticHelperBlob` in the shipped certificate exactly.

PowerShell 5.1.26100.9168 `[System.Management.Automation.PSParser]::Tokenize` and `[Management.Automation.Language.Parser]::ParseFile` against the shipped bytes of the main helper, the diagnostic helper, and the regression script each returned zero syntax errors, without executing any of the three.

## 4. Attempt 5 boundary reconstruction

- `evidence/et-105/context-b-20260815-101118-985/` exists on disk and is empty (`ls -la` shows only `.`/`.`, zero files; `git status --porcelain` on that path returns nothing, consistent with Git never tracking empty directories — its absence from `git status` is not evidence of non-existence).
- Read (via `git show d745f4b9...:.../run-native-context-b-local-configuration-observation.ps1`, the pre-correction blob) directly, not taken from ET-110's account: the evidence directory is created at source line 465, only after the full baseline-gate sequence (identity, canonical root, Git baseline, dual anchor-derivation agreement at lines ~405-419, certificate schema/path/successor-policy binding at lines ~420-441, helper-blob binding to both the anchor commit and the current working tree at lines ~442-448, the full first-parent commit-range audit, and a clean staged/unstaged/`diff --check` gate) all pass without throwing. `Write-JsonFile` is first called at line 501, after the ten-observation loop (four `Invoke-AllowedProcess` calls, six cmdlet-based observations) at lines 468-478 has already run to completion. This independently confirms ET-110 §2's structural claim: an empty, git-untracked evidence directory at this path is consistent with, and only consistent with, every pre-observation gate having passed and termination occurring before the first `Write-JsonFile` call — it is **not**, by itself, proof of which observation was executing at the moment of termination, nor of any specific exit code.
- No repository artifact anywhere (`git grep`, filesystem listing) records an exit code, host state, or console output for the real Attempt 5 run. Any specific exit code attributed to Attempt 5 is an externally supplied claim this review did not find corroborated in the repository, consistent with ET-110's own treatment of it as unproven.
- Whether the Python Install Manager was invoked during Attempt 5: this review found no log, telemetry, or evidence file of any kind referencing a Manager invocation during Attempt 5, and did not find evidence ruling one out either. Absence of evidence is reported as absence of evidence, not as absence of the event.
- Outbound network origination by the main helper: read directly from the pre-correction source — the ten observations are four native command invocations (`netsh`, `ipconfig` x2, `sc`) plus six read-only cmdlet-based local inspections (BITS service state, an Appx lookup, user Internet settings, proxy environment variables, the hosts file, and Manager config metadata); none of the code paths reviewed issues an HTTP/TCP request, and `context.json`'s own schema asserts `outboundNetworkRequestsIntentionallyIssued = $false`. This is a code-reading conclusion, not a claim that no packet could ever leave the host by some indirect OS-level side effect of a native diagnostic command.
- Attempt count: exactly one `context-b-*` directory exists under `evidence/et-105/`, timestamped `20260815-101118-985`, consistent with Attempt 5 having run once; this review cannot rule out an identically-timestamped or since-deleted prior run, only report what is currently observable on disk.

## 5. Exit-code-2 semantics

Independently confirmed by direct grep of the pre-correction blob (`d745f4b9...`): zero occurrences of `exit`, `SetShouldExit`, or `[Environment]::Exit` anywhere in `run-native-context-b-local-configuration-observation.ps1`. Every gate failure is an uncaught `throw`, which — per standard Windows PowerShell 5.1 `-File` invocation semantics — yields host exit code `1`, not `2`. The separate diagnostic helper does call `exit 1` explicitly at 14 distinct stage-failure points, but never invokes `netsh`, `ipconfig`, or `sc` as a process (only path-resolves and `Test-Path`-checks them at source lines 338-350); it cannot be the source of an observation-phase exit-code-2 termination. This review's own independent reproduction in §7 below produced exit code `2` from a mechanism unrelated to any of the script's own `exit`/`throw` statements — the value was never told to the harness in advance, it fell out of the CLR/host crash path itself, which is the same posture ET-110 §3 describes.

## 6. Old runner technical analysis

Direct review of the pre-correction `Invoke-AllowedProcess` (`d745f4b9...`, lines ~302-339): subscribes `add_OutputDataReceived`/`add_ErrorDataReceived` via the raw `.add_` CLR event-subscription syntax rather than `Register-ObjectEvent`; each callback is a bare PowerShell scriptblock invoked directly by the CLR on a ThreadPool worker thread with no pipeline/runspace affinity, concurrently with the calling thread being blocked in a native `WaitForExit()` wait — this is a real, structurally hazardous pattern in Windows PowerShell 5.1's engine model, independent of any specific bug in the callback body. `BeginOutputReadLine()`/`BeginErrorReadLine()` correctly avoid the classic redirected-pipe deadlock, but do not avoid the cross-thread engine-reentrancy hazard. `WaitForExit()` is called twice in immediate succession (a redundant no-op on an already-exited process, not itself shown by this review to be causal — see §9). The same file's `Invoke-AllowlistedGitBaselineProcess` (used for every Git baseline command in the same file) independently confirmed to already use `ReadToEndAsync()` + single `WaitForExit()` before this correction — the two functions genuinely used two different concurrency patterns for the same class of problem, exactly as ET-110 claims.

## 7. Independent reproduction methodology

An independently authored, disposable PowerShell 5.1 harness (not derived from or dot-sourcing any ET-105 file; written from scratch in a session scratch directory outside `wuzhi-invest-skill`, deleted after use) reproduced both patterns against the real four ET-105 read-only native commands, each trial spawned as its own isolated `powershell.exe -NoProfile -NonInteractive -File` child process so a host-level crash in a trial is observable as that child's exit code without risk to the orchestrating session or this review's own PowerShell host. Each trial wrote JSON telemetry to disk before the risk point (`start` -> `pre-start` -> `started` -> `begin-read-line-done` -> `finished`) so a crash still leaves partial evidence of how far execution got. The orchestrator itself used only `Process.WaitForExit(timeoutMs)` plus `Kill()` on timeout — never the hazardous callback pattern — to stay safe regardless of outcome. No ET-105 helper, Attempt 6, Manager, or `context-b-*` directory was touched; the four commands tested (`netsh winhttp show proxy`, `ipconfig /all`, `ipconfig /displaydns`, `sc query bits`) are the same fixed, read-only, no-mutation commands this review's authority boundary permits.

Three variants were run: (1) a guarded callback variant (inner `try/catch` around each callback body, to isolate an in-callback exception as a candidate mechanism), (2) an unguarded, byte-for-byte-fidelity replica of the shipped pre-correction wiring, and (3) the corrected `ReadToEndAsync` pattern. 12 guarded-callback trials (3 iterations x 4 commands), 8 unguarded-callback trials (2 iterations x 4 commands), and 12 safe-pattern trials (3 iterations x 4 commands) were executed.

## 8. Independent reproduction results

| Pattern | Trials | Host terminations | Exit code | Telemetry stage reached |
| --- | ---: | ---: | --- | --- |
| Callback, guarded (inner try/catch) | 12 | 12 / 12 | `2` every time | `begin-read-line-done` every time, never `finished` |
| Callback, unguarded (shipped fidelity) | 8 | 8 / 8 | `2` every time | `begin-read-line-done` every time, never `finished` |
| Safe (`ReadToEndAsync`), matching the ET-110 correction | 12 | 0 / 12 | `0` every time | `finished` every time, with real, non-empty, correctly-sized stdout (62 bytes for `netsh winhttp show proxy`, matching ET-110's own reported figure; ~2.3 KB for `ipconfig /all`) |

No trial timed out; every callback-pattern host death occurred quickly and deterministically. Guarded and unguarded variants crashed identically, ruling out an in-callback exception as the mechanism. The lowest-output command (`netsh`, 62 bytes) crashed exactly as reliably as the highest-output command tested. This reproduction was run once, cold, on this session's own first contact with the repository, on Windows PowerShell 5.1.26100.9168 — the same documented version ET-110 and IR-168 report — and independently arrives at the same 100%-reproducible, exit-code-2, volume-independent, exception-independent result ET-110 §4-§5 describes, without having dot-sourced or otherwise depended on ET-110's own (uncommitted, unavailable to this session) reproduction harness.

Disclosure of a tooling mistake made and corrected during this review: an early version of this harness (and, separately, of the §11 deadlock-stress harness) declared a PowerShell function parameter named `$Args`, which silently collides with PowerShell's automatic `$args` variable inside function scope and caused the child process argument string to bind empty — producing a spurious "success" (a bare interactive `powershell.exe` banner, ~110 bytes, exit 0) that had nothing to do with the command under test. This was caught by inspecting actual stdout content/length rather than trusting exit codes alone, and fixed by renaming the parameter; all results reported in §7-§8 and §11 are from the corrected harness, confirmed by verifying real, per-command-appropriate stdout content (e.g. the exact 62-byte `netsh` output) rather than exit code alone.

## 9. Causality classification

- **Mechanism A** (raw async callback pattern itself destabilizes the Windows PowerShell 5.1 host, independent of output volume or an in-callback exception) — **Proven**, on this review's own independent reproduction (20/20 crashes across both guarded and unguarded variants, across all four commands including the lowest-output one) in addition to ET-110's separately claimed 40/40.
- **Mechanism B** (an unhandled exception inside the callback body is the actual cause) — **Unsupported** as the primary mechanism: the guarded variant, with every callback body wrapped in its own `try/catch`, crashed identically to the unguarded variant (12/12 vs. 8/8, both 100%).
- **Mechanism C** (high output volume is a necessary trigger) — **Unsupported**: `netsh winhttp show proxy` (62 bytes, single line) crashed exactly as reliably as `ipconfig /all` (multi-kilobyte, multi-line) in this review's own trials.
- **Mechanism D** (the failure is specific to some other host/environment, not the pattern itself) — **Not excluded by this review alone**, but **weakened**: this review reproduced 100% failure on a machine and PowerShell build (5.1.26100.9168) independent of whichever machine produced ET-110's own claimed reproduction, which — if ET-110's account is accurate — used the same documented version. Two independent machines producing identical 100%-reproducible results on the same documented PowerShell build is stronger than a single machine's result, though it does not rule out the pattern being specific to that PowerShell build/OS combination rather than universal across all Windows PowerShell 5.1 installations.

## 10. Corrected runner technical assessment

Direct line-by-line review of the corrected `Invoke-AllowedProcess` (`HEAD`, lines ~310-333): `StandardOutput.ReadToEndAsync()` and `StandardError.ReadToEndAsync()` are both started immediately after `Process.Start()` returns and strictly before `WaitForExit()` is called — the correct ordering to avoid the classic redirected-pipe deadlock (an unread, full OS pipe buffer stalling the child while the parent blocks in `WaitForExit`). `WaitForExit()` is called exactly once (the pre-correction's redundant double call is removed). `GetAwaiter().GetResult()` on both tasks is called only after `WaitForExit()` has returned, so both tasks are already complete or about to complete by the time they are awaited — no ordering hazard. Exit code, stdout, and stderr are all preserved in the returned object's shape (`exitCode`, `stdout`, `stderr`), unchanged from the pre-correction contract, so the four `Invoke-AllowedProcess` call sites in the observation loop needed no changes. No `add_OutputDataReceived`, `add_ErrorDataReceived`, `BeginOutputReadLine`, `BeginErrorReadLine`, or any other background-scriptblock/event-subscription construct remains anywhere in either helper file (confirmed by `git grep` across both files at `HEAD`). The allowlist-matching logic (name/executable/argument-count/per-argument case-sensitive comparison) is byte-identical before and after in the diff; only the process-invocation body changed. No observation semantic, allowlist entry, or classification rule changed.

## 11. Deadlock stress results

An independently authored standalone harness (deleted after use) exercised the corrected pattern (reimplemented from its own reading of the diff, not by dot-sourcing the repository file) against six synthetic cases, each spawned as an isolated child process with an external timeout-and-kill safety net (30s) so a genuine deadlock in the pattern under test would be visibly caught by this review rather than hanging indefinitely:

| Case | Result |
| --- | --- |
| Large stdout only (~1.05 MB) | Exit 0, full 1,048,894-byte stdout captured, 0 stderr, no hang |
| Large stderr only (~1.11 MB) | Exit 0, full 1,108,894-byte stderr captured, 0 stdout, no hang |
| Large stdout + large stderr concurrently (~829 KB each) | Exit 0, both streams fully captured (828,894 bytes each), no hang |
| Non-zero exit with output on both streams | Exit code 17 preserved exactly; stdout (28 bytes) and stderr (17 bytes) both captured correctly |
| Zero output | Exit 0, 0/0 byte streams, no hang |
| 20 repeated sequential calls in one host process | 20/20 succeeded, exit 0 every call, stable ~230-320ms per call, no degradation, no leak-driven slowdown, no hang |

No case timed out; no case required the kill fallback to fire. This directly supports ET-110 §6's deadlock-safety reasoning: draining both streams concurrently with the wait, rather than after it, prevents the pipe-buffer-full deadlock class regardless of which stream (or both) carries the volume, and the pattern is stable under repeated invocation within a single host process (relevant since the real observation loop calls `Invoke-AllowedProcess` four times in one process, not once).

## 12. Four-native-command corrected-runner results

Already covered by §8's safe-pattern row: all four real ET-105 commands, run against the corrected pattern in a standalone-definitions harness (no ET-105 entry point invoked, no `context-b-*` directory created), completed with host survival, correct exit codes, and correctly-sized stdout every time (12/12). No thread callback remained in the invocation path; no network mutation or system-configuration mutation occurred (all four commands are read-only queries by design, and this review's harness issued no other command).

## 13. Regression fidelity assessment

Read directly (not executed by this review, since executing it requires dot-sourcing the shipped main helper's definitions prefix — a boundary this review chose to respect by instead reimplementing the pattern independently in §7/§11 rather than running the shipped regression itself, to keep the review's evidence chain fully independent of ET-110's own tooling): `et-110-observation-process-runner-regression.ps1` extracts the file's definitions-only prefix (before the `# --- ET-109 DEFINITIONS END ---` marker) by byte-level UTF-8-BOM validation and dot-sources that extracted text, so `Invoke-AllowedProcess` as exercised by the regression is the shipped, corrected function verbatim, not a hand-written replica — the same fidelity mechanism `et-109-r1-production-path-execution-authority-and-history-audit-regression.ps1` already uses and that IR-168 already verified for that cycle. It runs all four real commands ten times each (40 calls) in a single enclosing process, so a host-level crash during the run would itself surface as a non-zero exit code from that enclosing process — meaning it can, structurally, detect a reintroduced crash rather than only a benign nonzero-exit "expected FAIL". This review did not execute this specific script and so cannot independently confirm its claimed 40/40 result from a live run; §7-§8 and §11-§12 above are this review's own substitute, independent evidence for the same claim, obtained by different tooling.

## 14. Failure-atomicity classification

Confirmed directly (source lines ~465, ~501-515 of the pre-correction blob) that the evidence directory is created before any observation runs and that all `Write-JsonFile` calls occur only after the full ten-observation loop completes — a crash mid-loop leaves a created-but-empty directory with no partial record. Classified: **Accepted design choice, not a defect this cycle is obligated to fix.** The mechanism that caused the only known mid-loop termination (Mechanism A, §9) is removed by this commit, and this review's own stress testing (§11) found no other termination path reachable through the corrected `Invoke-AllowedProcess`. A different, currently-unknown failure class could still leave the same signature (an empty, git-untracked directory) in the future, and per-observation atomic persistence would make that more diagnosable — but that is a scope expansion beyond what this correction's own root cause required, consistent with the instruction not to enlarge review scope unbidden. Recorded here as an **Observation**, not a **Blocking** or **Major** finding.

## 15. Trust-control preservation

Confirmed by live execution of the shipped console-only diagnostic helper against the formal repository at `HEAD = 25a3a0e...` (full output captured; see §17): governance anchor (`d745f4b9...`), execution anchor (`25a3a0e...`, correctly the immediate first-parent successor of the governance anchor), D1 (ancestry-derived) and D2 (certificate-path-derived) execution-anchor derivations agree exactly, certificate binding is schema-valid and path-bound to both helpers, both helper blobs as recorded in the certificate match both the execution-anchor-committed blobs and the current working-tree blobs exactly, the full per-commit audit allowlist carries 22 entries, and `successorCommitCount`/`allReachableCommitCount` are both `0` (expected, since `HEAD` currently equals the execution anchor — no successor has been committed yet). Working tree is clean (staged/unstaged both empty, `diff --check` exit 0) apart from the same pre-existing untracked material noted in §2. No degradation of any of O-1 through O-5 (carried forward unchanged from IR-167/IR-168, per ET-110 §9, and not touched by the diff in §3) was found.

## 16. Certificate / successor sequencing

`tasks/` contains no `IR-169*` file, tracked or untracked, prior to this review (`git ls-tree -r HEAD -- tasks/` and `git status --porcelain -- tasks/` both checked). `IR-168` is confirmed the highest existing tracked IR. The certificate's sole `allowedSuccessorPaths` entry, `tasks/IR-169-organization-independent-review-of-et-110-observation-phase-process-runner-thread-safety-correction.md`, is therefore free of collision, and this review adopts that exact path as its own filename rather than asserting a number independently — the certificate is the authoritative source for the next legal id in this repository's own governance model, and this review found no basis to override it. `maxSuccessorCommits = 1`, `allowedSuccessorStatus = 'A'`, `allowedSuccessorMode = '100644'` were all read directly from the shipped JSON and independently cross-checked against `Assert-CompleteCommitRangeAudit`'s enforcement logic (source lines ~204-250 of the main helper): exactly one single-parent commit, changing exactly one tracked path, as a pure addition at file mode `100644`, matching one of the declared allowed paths exactly, is the only transition the gate will accept. This review's own commit (§20) is constructed to satisfy exactly that shape.

## 17. Pre-review diagnostic result

Executed: `powershell.exe -NoProfile -NonInteractive -ExecutionPolicy Bypass -File evidence/et-105/run-native-context-b-pre-observation-diagnostic.ps1` against the formal repository at `HEAD = 25a3a0e...`, before this file existed. Full JSON envelope captured. Key fields: `"completed": true`, `"outboundNetworkRequestsIntentionallyIssued": false`, `"evidenceDirectoryCreated": false`, `"et105ObservationCommandsExecuted": false`; `executionAnchorDerivedByAncestry == executionAnchorDerivedByCertificate == "25a3a0efe3915797238ad7f0dbd3b56424b642e9"`; `executionMainHelperBlob == currentMainHelperBlob == "898cff7a7f13b1c2d251b167afc30159eaa8a68c"`; `executionDiagnosticHelperBlob == currentDiagnosticHelperBlob == "13b83f3c218f209d7145bdb9122c3aa244578933"`; `successorCommitCount: 0`; `auditAllowlistEntryCount: 22`; retained Manager-log SHA-256 matches the hardcoded expected value exactly; `staged`/`unstaged` both empty; `diffCheckExitCode: 0`. No `context-b-*` directory was created by this run (confirmed by directory listing immediately after). This constitutes a full PASS of the pre-review diagnostic gate.

## 18. Findings

No Blocking findings. No Major findings.

**Observations** (none newly introduced by ET-110; all either carried forward per §9 of ET-110 itself, or genuinely new observations of this review):

- O-1 through O-5 — carried forward unchanged from IR-167/ET-109-R1/IR-168, not reassessed by ET-110 and not independently re-litigated by this review beyond confirming (§15) that the diff did not touch any of them.
- O-6 (new, this review) — ET-110's own numbering rationale (§1 of its record) is explicitly offered as "not asserted as beyond dispute," proposing `ET-110` over `ET-105-R1` on a precedent analogy to `ET-106`. This review finds the analogy reasonable (a helper-implementation defect found by direct investigation, not by IR rejection, in the same shape as ET-106) and does not overturn it, but — consistent with ET-110's own framing — treats it as a judgment call rather than a mechanically forced conclusion.
- O-7 (new, this review) — the regression fidelity claim in ET-110 §7 (40/40 via the shipped, dot-sourced regression) was not independently re-executed by this review; §13 explains why, and §7-§8/§11-§12 substitute independent evidence obtained by different tooling rather than re-running ET-110's own script. A future review that does execute the shipped regression directly would close this gap more tightly.
- O-8 (new, this review) — this review's own reproduction harnesses initially contained a real bug (a function parameter named `$Args`, colliding with PowerShell's automatic `$args`), caught only by inspecting actual output content. Recorded as a caution for any future review reusing similar harness code, not as a defect in the repository under review.

## 19. Pre-commit verdict

**Approved with Observation.** The root-cause claim (Mechanism A, raw cross-thread callback destabilizing the Windows PowerShell 5.1 host) is independently reproduced at 100% by this review using different tooling than ET-110's own, on a different reproduction run; Mechanisms B and C are independently ruled out as the primary cause by this review's own guarded/unguarded and low-output/high-output trials; the corrected pattern is independently verified deadlock-safe under stress well beyond the real observation loop's actual demands, and independently verified to preserve exit code, stdout, and stderr fidelity; the trust-control chain (governance anchor, execution anchor, D1/D2 agreement, certificate binding, helper blobs, audit allowlist) is independently confirmed intact and undegraded by live execution of the shipped diagnostic. This verdict does **not** become final until the mandatory post-commit diagnostic in §21 passes on the formal repository under this review's own committed `HEAD`, per repository precedent (ET-109 §11, IR-167, IR-168).

This review does not declare ET-105 complete, does not declare this repository release-ready, and does not authorize Attempt 6. Those remain separate, unaddressed questions outside this review's scope.

## 20. New IR id / path

`tasks/IR-169-organization-independent-review-of-et-110-observation-phase-process-runner-thread-safety-correction.md` — this file. Confirmed collision-free and certificate-matching per §16.

## 21. Review commit

Recorded after this file is committed locally (not pushed), as a single addition-only commit whose parent is `25a3a0efe3915797238ad7f0dbd3b56424b642e9`, changing exactly this one path, consistent with the successor-commit shape `Assert-CompleteCommitRangeAudit` requires (§16). Commit hash to be filled in by the operator after `git log -1` on the resulting `HEAD`, since this file's own content cannot self-reference its own not-yet-computed commit hash.

## 22. Mandatory post-commit acceptance

Per repository precedent (ET-109 §11, exercised by IR-167, ET-109-R1, and IR-168), this pre-commit verdict is not final until the shipped diagnostic helper is run again, against the formal repository, with this review's own committed `HEAD` and no override of any kind, and the result is recorded here by the operator immediately after committing. Expected to confirm: `completed: true`, `executionAnchorDerivedByAncestry == executionAnchorDerivedByCertificate` still agree (now advancing past the current execution anchor by exactly one commit, this one), `successorCommitCount: 1`, `auditedTransitionCount: 1`, the single audited transition naming this exact path with status `A` and mode `100644`, no network, no observation, no evidence directory, tracked working tree clean.

**Disclosure.** At this review's original commit, the paragraph immediately above was the entire content of this section: the post-commit diagnostic had not yet been executed, and no actual result had been recorded. This history is not rewritten as though the acceptance had already happened — it had not. The gap was closed in a later session by amending this same commit, not by creating a second commit: the execution authority certificate's `maxSuccessorCommits = 1` permits exactly one successor commit after the ET-110 execution anchor, this file is already that one successor, and amending in place was the only way to attach the mandatory post-commit result without exceeding the certificate's successor budget.

**Actual post-commit diagnostic result**, executed 2026-08-15 against `HEAD = cd908b5384f5ab7cfc7f0667390351ba3e3c40cc` (this review's own committed, unamended-at-that-point HEAD), via `powershell.exe -NoProfile -NonInteractive -ExecutionPolicy Bypass -File evidence/et-105/run-native-context-b-pre-observation-diagnostic.ps1`, run once, no override, from non-elevated Windows PowerShell 5.1.26100.9168, host exit code `0`:

| Field | Expected | Actual |
| --- | --- | --- |
| `completed` | `true` | `true` |
| All stages completed, no exceptions | yes | yes — all 11 stages `completed: true` / `exception: null`; all `getFullPathBoundaries` entries `completed: true` / `exception: null` |
| Governance anchor | `d745f4b9f4e4883708f83eeeb2d2ae23e676b543` | `d745f4b9f4e4883708f83eeeb2d2ae23e676b543` |
| Execution anchor | `25a3a0efe3915797238ad7f0dbd3b56424b642e9` | `25a3a0efe3915797238ad7f0dbd3b56424b642e9` |
| `executionAnchorDerivedByAncestry` == `executionAnchorDerivedByCertificate` | agree | both `25a3a0efe3915797238ad7f0dbd3b56424b642e9` |
| `executionMainHelperBlob` == `currentMainHelperBlob` | agree | both `898cff7a7f13b1c2d251b167afc30159eaa8a68c` |
| `executionDiagnosticHelperBlob` == `currentDiagnosticHelperBlob` | agree | both `13b83f3c218f209d7145bdb9122c3aa244578933` |
| `successorCommitCount` | `1` | `1` |
| `auditedTransitionCount` | `1` | `1` |
| `auditAllowlistEntryCount` | range/anchor allowlist (22, per §15/§17) + 2 × successor count | `24` (= 22 + 2×1, arithmetically expected for exactly one audited successor commit) |
| Audited transition path | this file's own path | `tasks/IR-169-organization-independent-review-of-et-110-observation-phase-process-runner-thread-safety-correction.md` |
| Audited transition status | `A` | `A` |
| Audited transition `sourceMode` / `destinationMode` | `000000` / `100644` | `000000` / `100644` |
| `staged` | empty | empty |
| `unstaged` | empty | empty |
| `diffCheckExitCode` | `0` | `0` |
| `outboundNetworkRequestsIntentionallyIssued` | `false` | `false` |
| `et105ObservationCommandsExecuted` | `false` | `false` |
| `evidenceDirectoryCreated` | `false` | `false` — independently confirmed by directory listing immediately after the run: no `evidence/et-105/context-b-*` or `diagnostic-context-b-*` directory exists beyond the pre-existing, untouched Attempt 5 folder (`context-b-20260815-101118-985`, still empty, still unmodified) |
| Retained Python-Install-Manager log hash | `432106581BF63116C6535995FB89045865C99BAA944BA6E13F21D9789A56243E` | `432106581BF63116C6535995FB89045865C99BAA944BA6E13F21D9789A56243E` (matched; the script throws and emits `completed: false` on mismatch) |

**Result: PASS.** Every field this section said to expect was independently reproduced on the actual, formal, committed `HEAD`. No disagreement was found.

## 23. Amendment / reclassification

None required as of this pre-commit verdict. If §22's live run disagrees with any expected value above, this verdict must be amended before being treated as final, and the disagreement disclosed rather than silently reconciled.

**Post-commit determination.** §22's live run agreed with every expected value; no disagreement was found. §1–§21's substantive findings (root-cause classification, reproduction results, corrected-runner assessment, findings O-1 through O-8) are unchanged and were not reopened. The only changes made to this file after its original commit are: the actual §22 result table, this paragraph, the §25 final-verdict update, and the actual §26 post-review Git integrity result below — all additive disclosure of what actually happened, applied by amending this same commit per §22's disclosure, not a second commit and not a rewrite of §1–§21.

## 24. Attempt 5 formal classification recommendation

This review recommends Attempt 5's termination continue to be classified under the taxonomy name ET-110 already uses in context (an unclassified host-level termination during the observation phase), now mechanistically explained as an instance of Mechanism A. This review did not find an existing repository-wide taxonomy document enumerating a formal enumerated failure-class name (e.g. a literal `OBSERVATION_PHASE_HOST_TERMINATION` constant or catalog entry) to bind this to, and does not invent one. It is not a `PRE_OBSERVATION` failure — §4 and the gate-structure evidence in §2/§4 establish the run passed every pre-observation gate before terminating. Observation was not completed (finalization/`finalClassification` was never written — confirmed absent from the empty evidence directory). No observability verdict (`LOCAL_CONFIGURATION_EVIDENCE_COMPLETE` or `OBSERVABILITY_EVIDENCE_INSUFFICIENT`) was ever produced for Attempt 5, and this review does not manufacture one after the fact.

## 25. Final formal verdict

**Approved with Observation — now final.** §22's live post-commit result, executed against this review's own committed `HEAD` before amendment, confirmed every expected value with no disagreement; the pre-commit contingency stated above is discharged. This remains not a declaration that ET-105 is complete, that Attempt 6 is authorized, or that this repository is release-ready — see §27 and the Attempt boundary below, both unchanged in substance by this closure.

## 26. Post-review Git integrity

To be confirmed by the operator after committing: `git fsck --full --strict` clean (modulo the same pre-existing dangling objects noted in §2), `git status --porcelain` shows only the same pre-existing untracked material with the new commit reflected in `git log`, no force-push, no tag, no release action taken.

**Actual result**, confirmed 2026-08-15: `git fsck --full --strict` reported zero errors, zero missing objects, zero corrupt objects — only 185 dangling objects, the same count and same pre-existing-history-rewrite artifact already disclosed in §2. `git status --porcelain` showed only the same pre-existing untracked material listed in §2 (`.et096/`, `evidence/et-091..103/` partial, `wheelhouse/`, `tasks/ET-091..102`, `tasks/IR-147`, `tasks/IR-156`), unchanged. No force-push occurred (nothing was pushed at all; `origin/main` remains untouched by this closure). No tag was created. No release action was taken. This closure amends the existing IR-169 commit rather than adding a new one; the resulting `HEAD` hash necessarily changes as a mechanical consequence of amending (a new commit object with new content and, per Git's content-addressing, a new hash) — this is not a second commit and not a violation of the certificate's `maxSuccessorCommits = 1`, since the successor commit count is measured by position in the first-parent chain after the execution anchor, which remains exactly one commit (this one, under its new hash) after this amendment.

## 27. Readiness to return to the ChatGPT Reviewer for Attempt 6 authorization consideration

This review establishes, independently: the ET-110 root-cause claim, the correctness and deadlock-safety of the corrected pattern, and the integrity of the trust-control chain through this commit. It does **not** itself authorize Attempt 6, does not execute Attempt 6, and does not execute the ET-105 main observation helper as an entry point. Whether the organization is now ready to return to the ChatGPT Reviewer to *consider* Attempt 6 authorization is a governance decision outside this review's scope; this review's contribution is that the specific defect Attempt 5 exposed (Mechanism A) has been independently confirmed fixed and independently stress-tested beyond the real workload's demands, with no new trust-control regression found. That is a necessary input to such a decision, not a substitute for it.

## Attempt boundary

Human Context B Attempt 6 remains unauthorized and unexecuted by this review. The ET-105 main observation helper was not executed as an entry point. Attempt 5's evidence directory was read (listed) but not written to, deleted, or otherwise modified. No Python Install Manager, Candidate A, offline-index, or Tcl/Tk action was taken. No network activity was initiated by this review beyond the read-only local diagnostic helper's own local Git/filesystem inspection (which itself issues no network I/O — confirmed in §15/§17). No system, network, proxy, firewall, or registry configuration was changed. Nothing was pushed, tagged, or released.
