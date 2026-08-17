# IR-179 Organization-Independent Review of the ET-114-R3 Single-Canonical-Handle and Single-Shot Decoy Preflight Remediation Work Order

| Field | Value |
| --- | --- |
| Date | 2026-08-17 |
| Reviewed object | `tasks/ET-114-R3-single-canonical-handle-and-single-shot-decoy-preflight-remediation-work-order.md` |
| Reviewing authority | `IR-178` §18 ("Next minimum step"); `ET-114-R3` §17 (successor independent review requirement) |
| Review type | Organization-independent, read-only, pre-execution Work Order review. Not an execution, remediation-authoring, or release session. |
| Review `HEAD` | `c6ce5f0a77964b2f26a2e9d6205f79272b4ebfb8` |
| Verdict | **Rejected — blocking findings on `CreateProcessW` command-line construction, forced-termination admissibility, and unspecified creation parameters** |

## 1. Independence gate (Phase 0)

Answered from this session's own state before any substantive ET-114-R3 content was read:

1. Authored the `ET-114-R3` Work Order? **No.**
2. Participated in `IR-178`? **No.**
3. Authored or reviewed `ET-114-R2`? **No.**
4. Participated in `ET-114-R1` or the original `ET-114` execution? **No.**
5. Executed any WAR Pro supplemental smoke or decoy preflight? **No.**
6. Transcript continuity, referenced-conversation continuity, session memory, or prior approval/rejection on any of the above? **No** — this is a newly started session. Its persistent memory index was checked and contains no entry referencing this repository, WAR Pro, or any `ET-`/`IR-`/`GOV-` identifier.

All six **No**. **Gate passed.** Every SHA, hash, verdict, diagnosis, and IR-number hint present in the initiating prompt was treated as an unverified claim and independently re-derived from Git and repository content below.

## 2. Fresh repository baseline (Phase 1)

- Root: `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`.
- `HEAD`: `c6ce5f0a77964b2f26a2e9d6205f79272b4ebfb8` — `docs(et-114-r3): single-canonical-handle and single-shot decoy preflight remediation work order`.
- `HEAD` parent: `9819b7af112f8e003a735dc54b06c87829a91c94` (the `IR-178` review commit). `HEAD` tree: `95f25ef28f27ae9b666785c95751b15831fcc1e0`.
- `git show --name-status` on `HEAD`: exactly one path, `A tasks/ET-114-R3-single-canonical-handle-and-single-shot-decoy-preflight-remediation-work-order.md`, 508 insertions, 0 deletions. **Pure documentation/governance commit; adds ET-114-R3 and nothing else.**
- `git merge-base --is-ancestor c6ce5f0 main` → exit `0`: the introducing commit **is** in current `main` ancestry (it is `HEAD` itself).
- Staged tracked drift: none (`git diff --cached --name-only` empty). Unstaged tracked drift: none (`git diff --name-only` empty). `git diff --check`: clean.
- Untracked paths: the pre-existing build/vendor/evidence trees and prior-cycle task records (`.et096/`, `.et103/`, `evidence/et-091/`…`evidence/et-114/`, `packaging-preflight-20260817/`, `wheelhouse/`, numerous `tasks/ET-0*` and two `tasks/IR-1*` records) — all pre-existing under the repository's documented deferred-`GOV-`-binding precedent; none created or touched by this review.
- `origin/main` = `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; local `main` is **166 ahead, 0 behind**. Nothing under review has been published.
- Tags: `v0.1.0`, `v0.2.0` only. **No `v0.3.0` tag.**
- No `stash`, `reset`, `clean`, `restore`, or checkout of any kind. No unsafe tracked drift; no Phase 1 STOP condition triggered.

## 3. Review authority / derived IR ID (Phase 2)

- `IR-178` (commit `9819b7a`, `HEAD^`) is a formally rendered **Rejected** verdict with blocking findings **F-A** (decoy retry policy has no deterministic, pre-declared noise/defect classification rule) and **F-B** (`Process.Handle` acquisition option does not bind the owning managed object's lifetime). Its §18 "Next minimum step" requires exactly the two amendments and requires re-submission "for a fresh organization-independent review, with its own freshly re-derived IR identifier, before any execution session may act." **`ET-114-R3` is the authorized remediation path**, and its header binds itself to `IR-178` F-A and F-B only.
- `ET-114-R3` §17 independently restates the requirement and labels its own `IR-179` figure "a non-binding hint only."
- **Fresh ID derivation, performed independently of that hint:** all `tasks/IR-*` paths were enumerated in the tracked tree, in the working tree, and across the entire history (`git log --all --name-only`). The highest occupied identifier is **`IR-178`** by all three measures; a search for `IR-179` or any higher number returned **zero** matches tracked, untracked, or anywhere in history. **`IR-179` is confirmed unoccupied and is the correct identifier for this review** — derived, not assumed.
- **Naming precedent, derived fresh:** the extant precedents for "review of an unexecuted Work Order" are `IR-174-…-work-order.md`, `IR-176-…-r1-…-work-order.md`, `IR-178-…-r2-…-work-order.md`. This filename follows that pattern exactly.
- Authority and identifier are each unique and non-ambiguous; no Phase 2 STOP applies.

## 4. IR-178 F-A remediation — decoy single-shot (Phases 3, 13)

`ET-114-R3` §8 adopts the **stricter** of `IR-178` F-A's two stated minimum remediations: the retry allowance is removed entirely rather than replaced with a classification table. Checked against each element this review was required to confirm:

| Required property | ET-114-R3 | Result |
| --- | --- | --- |
| Exactly one canonical decoy invocation | §8.1, §16.1 final bullet ("invocation **1 of 1**") | ✅ |
| No rerun / retry / second invocation | §8.1, §8.5 ("must not: rerun the decoy… retry"), §19 | ✅ |
| No environmental-noise override | §8.1 — "transient environment noise" declared to "carry no meaning under this Work Order" | ✅ |
| No execution-agent classification discretion | §8.1 — "no authority to classify, diagnose, excuse, or absorb a decoy failure"; §8.1 "there is no retriable category" | ✅ |
| No second binary / different args / alternate expected value | §8.2 bullet 2 | ✅ |
| No warm-up / trial / dry-run invocation | §8.2 bullet 1 | ✅ |
| No session-restart trick to regain a "first" invocation | §8.2 bullet 4 — explicitly named and prohibited; a failed decoy "terminates the authorization of this Work Order" | ✅ |
| Any decoy failure → STOP before any WAR Pro launch | §8.5 (nine enumerated triggers), §20 item 2 | ✅ |
| Decoy evidence-write failure alone → STOP | §8.5 final bullet; §7 (evidence-write failure is unconditional FAIL) | ✅ |

**No `fail → retry → pass` path remains anywhere in the document.** `IR-178` **F-A is fully closed.** No finding under Phases 3, 13, or 15.

Phase 15 specifically: durability of the decoy proof is required before the target may be reached (§8.4 item 8, §8.5 final bullet, §16.3 non-overwriting reports) — a decoy that demonstrably exited `7` but whose evidence did not persist is a STOP, not a pass-through. Correct.

## 5. IR-178 F-B remediation — canonical mechanism (Phase 4)

§5.1 names **one** mechanism — `PROCESS_INFORMATION.hProcess` from a successful `CreateProcessW` — and §5.2 prohibits every alternative this review was required to check:

`Process.Handle` / `.SafeHandle` ✅ removed outright · `Start-Process` ✅ prohibited · `Process.Start` ✅ prohibited · `OpenProcess` ✅ prohibited (with a correct rationale: a PID-opened handle is bound to the PID, not the creation event, and `GetProcessId` is tautological against it) · `DuplicateHandle` ✅ prohibited · any post-creation substitute or salvage handle ✅ prohibited (§5.2 final bullet, §5.6).

The execution agent is left **no mechanism choice at runtime**, which exceeds F-B's minimum remediation. §5.6's closing paragraph correctly identifies *why* this closes F-B structurally rather than patching it: with `CreateProcessW` there is no managed wrapper owning the OS resource, so there is no separate object lifetime to bind. **`IR-178` F-B is fully closed.** No finding under Phase 4.

## 6. `CreateProcessW` structure review (Phase 5) — the principal defect area

R3 replaces a managed launcher (`Start-Process`, which constructs and quotes the native command line for the caller) with a raw P/Invoke the Work Order itself must fully specify. §5.4 specifies the redirection half of that surface carefully. **The process-identity half is not specified at all.** Verified by direct search: the strings `lpCommandLine`, `lpApplicationName`, `lpCurrentDirectory`, `dwCreationFlags`, `STARTUPINFOEX`, `PROC_THREAD_ATTRIBUTE`, and `StringBuilder` appear **zero times in `tasks/*.md` across the entire repository** — this is a gap newly created by R3's own mechanism change, not an inherited one.

Concretely unspecified: which of `lpApplicationName` / `lpCommandLine` carries the image path; whether `lpCommandLine` is quoted; whether `lpCommandLine` is passed in a **mutable** buffer as the API contract requires; `STARTUPINFO`/`STARTUPINFOEX` selection and `cb` sizing; `dwCreationFlags`; `lpCurrentDirectory`; `lpEnvironment`.

This matters materially here because the canonical target path contains **two** spaces — `C:\tmp\et114-edc74af-20260817-output\dist\WAR Pro\WAR Pro.exe` — and `CreateProcessW`'s documented behaviour for an unquoted `lpCommandLine` with `lpApplicationName = NULL` is to try successive whitespace-delimited prefixes as the image path. See **F-1**. This review also confirmed, read-only, that no `WAR.exe` currently exists beside the `WAR Pro` directory — but that is an environmental accident, not a control the Work Order imposes, and §9 forbids fixing instrumentation during the execution session.

§11 lists "executable path" and "command-line arguments" as separate parameters of the shared routine but never defines how they are combined into the single native string the API consumes. §5.4's redirection clauses, by contrast, are correct: `CreateFileW` with `SECURITY_ATTRIBUTES.bInheritHandle = TRUE`, `STARTF_USESTDHANDLES`, all three std handles set, `bInheritHandles = TRUE`, and pre-boundary `CreateFileW` failure correctly classified as a terminal STOP with the attempt unconsumed (§5.4 final bullet, consistent with §4 case 5).

## 7. Stdout/stderr redirection review (Phase 6)

- Inheritability: correctly established via `SECURITY_ATTRIBUTES.bInheritHandle = TRUE` **and** `bInheritHandles = TRUE` **and** `STARTF_USESTDHANDLES` — all three are required together and all three are present. ✅
- Parent-side finalization: §5.3 requires the parent to `CloseHandle` its own copies of the stdout/stderr file handles immediately after `CreateProcessW` returns `TRUE`, explicitly so the files are readable after termination, and explicitly declares this not a §5.6 violation because the canonical handle variable is separate. ✅ Correct and correctly reasoned.
- Deadlock: file-based redirection genuinely eliminates the full-pipe-buffer deadlock, and §5.4 states that rationale explicitly. Because the files are read only after `WAIT_OBJECT_0`, no lifetime defect is introduced in exchange. ✅ **The pipe→file substitution is sound.**
- Residual concern: `bInheritHandles = TRUE` inherits *every* inheritable handle in the host process, not only the three named. R3 does not use `STARTUPINFOEX` + `PROC_THREAD_ATTRIBUTE_HANDLE_LIST` to restrict the set. Given that the parent closes its redirection copies immediately and reads only post-termination, no PASS-affecting failure mode follows — recorded as **F-6 (Observation)**, not blocking.
- Minor asymmetry: §5.3's close is conditioned on `CreateProcessW` returning `TRUE`; the `FALSE` path leaks the file handles for the life of the host. Harmless (terminal STOP follows). Folded into **F-6**.

## 8. Process/thread handle ownership (Phase 7)

`hThread` is closed by `CloseHandle` immediately after `CreateProcessW` returns `TRUE` and is "never used for anything" (§5.3) — a deterministic point, and closing `hThread` does not affect `hProcess` validity. ✅ The canonical `hProcess` is held in "a single named script-scope variable that is never reassigned" (§5.6), with reassignment, disposal, collection, substitution, and salvage-reacquisition all prohibited. ✅ No cleanup operation in the document touches the canonical handle before §5.6 step 6. ✅ No finding.

## 9. Handle ↔ PID binding (Phase 8)

§5.5 requires `GetProcessId(hProcess) == PROCESS_INFORMATION.dwProcessId` as a recorded acceptance criterion; API failure (return `0` with `Marshal.GetLastWin32Error()` recorded) is FAIL, mismatch is FAIL, and re-acquisition after mismatch is prohibited (§5.2). ✅ Fail-closed as written.

Note for completeness: under `CreateProcessW` this equality is near-tautological — `GetProcessId` on a handle returned by the creating call cannot disagree with `dwProcessId` from the same `PROCESS_INFORMATION`. It is therefore an instrumentation-integrity check (did the routine carry the right variable forward?) rather than the PID-reuse defence it is for `OpenProcess`. R3 does not overclaim it and §5.2 correctly explains the distinction. Harmless; no finding.

## 10. Handle lifetime / evidence order (Phase 9)

§5.6 mandates an unbroken retention window through, in order: PID binding → HWND discovery/binding/title → `WM_CLOSE` → `WaitForSingleObject` → `GetExitCodeProcess` → **persistence of the literal exit code and every mandatory §16 field**, with `CloseHandle` permitted **only** after that final step and its result recorded (§12 item 19). ✅ This is exactly the ordering Phase 9 requires, including the evidence-persistence-before-close constraint.

On the evidence-failure path: §7 makes "failure of any mandatory evidence write" an unconditional FAIL with its own status string, and §10 makes any failure at or after the boundary final for the authorization — including evidence-write failure explicitly — so a cleanup can never be mistaken for a PASS and relaunch remains prohibited. ✅ The only unaddressed detail is what becomes of the canonical handle when evidence persistence itself fails (§5.6 permits closing only *after* step 6 completes, which by construction it did not). A handle leaked to host-process exit is harmless and the outcome is already FAIL; noted in **F-6**, not blocking.

## 11. Native wait and exit-code retrieval (Phases 10–11)

§6 steps 1–2 classify the wait result exhaustively: `WAIT_OBJECT_0` is the only satisfying value; `WAIT_TIMEOUT`, `WAIT_ABANDONED`, and `WAIT_FAILED` are each FAIL, with `Marshal.GetLastWin32Error()` required on `WAIT_FAILED`. §6's "Prohibited substitutions" paragraph forbids inferring the outcome from process absence, `HasExited`, empty stdio, event-log silence, `WM_CLOSE`-to-exit timing, or residual-process checks. ✅ No circumstantial evidence may stand in for the wait result.

§6 steps 3–6 require the **same** canonical handle, a recorded `BOOL` return (`FALSE` → FAIL with last-error), an `out uint` persisted as a literal integer with its recorded runtime type, and a `259` guard. PASS requires the conjunction of all three, with the expected literal (`0` target / `7` decoy) compared exactly. ✅ `.NET Process.ExitCode` is demoted to `exit_code_managed_diagnostic` and, since §5.2 creates no managed `Process` object at all, does not exist on the canonical path. ✅

**One parameter is left undefined:** the wait timeout is written only as `<bounded timeout>` (§6 step 1) with no value, no derivation rule, and no requirement to pre-declare it before execution. On a sole non-repeatable attempt, a value chosen at runtime by the execution session directly determines PASS vs. FAIL. See **F-4**.

## 12. Error visibility (Phase 12)

§7 derives success and failure exclusively from native `BOOL` returns, wait-result integers, `Marshal.GetLastWin32Error()`, handle-validity checks, and explicit integer type/range tests; records as governing fact that PowerShell property-getter exceptions are not reliably catchable, so `try/catch` may never be the sole detector; enumerates nine distinct unconditional-FAIL conditions each with its own status string; and — closing the original misdiagnosis directly — forbids initializing the persisted exit code to `0` or any integer, requiring an explicit not-captured sentinel assigned only from a validated retrieval. ✅ No ETS, null-coercion, or default-zero dependency remains. No finding.

## 13. Shared implementation review (Phase 14)

§11 requires one canonical observation routine covering creation, redirection, handle acquisition and retention, PID binding, wait, retrieval and validation, status assignment, and evidence serialization, with only five enumerated parameters permitted to differ; a second capture path is a governance violation (§11 final line, §19).

On verifiability: §16.1 requires "shared-implementation identity (the routine of §11) and its SHA-256" in the decoy record, and §16.2 requires the "shared-routine SHA-256" in the target record, so a successor reviewer can compare the two recorded values. That is a genuine, checkable control rather than a bare textual instruction — but **what** is hashed is not defined. §9 and §16 describe two distinct scripts (a preflight script and an attempt script), and the document neither requires the routine to live in one shared file (dot-sourced module, single script with two entry points) nor defines the byte boundaries of "the routine" for hashing purposes. Two copy-pasted implementations that later drift could still each report *a* hash. See **F-5** (Medium, non-blocking).

## 14. Target attempt boundary and attempt uniqueness (Phases 16–17)

§4 consumes the attempt at `CreateProcessW` returning `TRUE` (case 1) and, fail-closed, also on a canonical handle existing (case 2), a PID existing by any means including the `Get-Process`-by-path safety net (case 3), or the target being observably running by any check (case 4); only a wholly negative case 5 leaves the attempt unconsumed. Instrumentation-layer failure — evidence-write failure, HWND delay, handle-diagnostic failure, script error, host crash — is "never grounds for a relaunch," and where cases 1–4 and case 5 could both be argued, "case 5 is unavailable." ✅ Fail-closed and free of execution-session reclassification authority (§4 final paragraph, §10 final paragraph).

§10 requires all five preconditions (committed Work Order, cleared independent review, decoy PASS, artifact identity PASS, instrumentation identity PASS) and, once consumed, prohibits retry, second launch, script-edit-and-rerun, rebuild, and substitution, and requires the failure to be preserved rather than concealed or re-characterized. ✅ No finding under Phases 16–17.

## 15. Existing artifact reuse (Phase 18)

Re-verified independently by this review, read-only, with no launch:

| Check | Result |
| --- | --- |
| File present at `C:\tmp\et114-edc74af-20260817-output\dist\WAR Pro\WAR Pro.exe` | ✅ present |
| Size | ✅ `2307259` — matches §3 and §12 item 2 |
| SHA-256 recomputed fresh | ✅ `A5E8BC4F80822860C183C032C803FF4223026025BBFA92D043D0EFFC8BF62DBA` — matches §3, §10 item 4, §12 item 3, §13 |
| Any `WAR*.exe` directly under `dist\` that a prefix-search could reach first | ✅ none at present (see F-1: not a control R3 imposes) |

§3 authorizes reuse and prohibits rebuild, re-derivation, re-freeze, re-link, re-signing, substitution, copy, rename, and hard-link, and states that a smoke FAIL is never grounds to rebuild; §10 item 4 and §13 make any hash or size mismatch an unconditional STOP with no rebuild and no substitution. ✅ No finding under Phase 18.

## 16. Window/close controls and post-smoke integrity (Phases 19–20)

§12 retains PID (item 5), HWND (8), HWND↔PID via `GetWindowThreadProcessId` (9), case-sensitive exact title `WAR Pro` (10), and `WM_CLOSE` posted with timestamp (11), plus residual-process checks by both PID and image path (17). §13 requires pre and post SHA-256 recomputation with `pre == post == a5e8bc4f…62dba` at size `2307259`, mismatch in either direction being FAIL with no rebuild and no substitution. ✅ Phase 20 satisfied.

Phase 19's remaining requirement — that forced termination must not be usable as a PASS mechanism — is **not** satisfied. See **F-2**.

## 17. Evidence schema, immutability, prior-diagnosis correction, successor governance (Phases 21–24)

- **Schema (Phase 21).** §16.1 and §16.2 were checked field-by-field against the Phase 21 list. Every required decoy field is present, including instrumentation hash, `1 of 1` invocation assertion, path/args, expected non-zero, actual literal with runtime type, handle source declared as `PROCESS_INFORMATION.hProcess`, PID, `GetProcessId` result, wait result, `GetExitCodeProcess` result, last-error per API, PASS/FAIL, and timestamps. Every required target field is present, including authority chain, artifact identity, instrumentation identity, an attempt-boundary state file written `attempt_consumed: false` before launch and rewritten at consumption with the consuming event named, canonical handle acquisition, handle↔PID, HWND/title, `WM_CLOSE`, wait result, native exit code, stdout/stderr with byte counts and hashes, residual checks, pre/post hashes, `CloseHandle` result with the post-persistence confirmation, and the final result. Plus a SHA-256 manifest and a deterministic evidence inventory. ✅ **Schema is complete.** No finding.
- **Immutability (Phase 22).** §14 discloses the standing limitation (evidence untracked and Git-unbound until a later `GOV-` cycle) with its precedent chain, explicitly declines to invent an authority model a Work Order cannot create, and requires the interim mitigations `IR-177` §4 used successfully. It adds no new fail-open and does not worsen the position. Per this review's instruction that an unchanged standing limitation is Observation-level, recorded as **F-7 (Observation)**, not blocking.
- **Prior-diagnosis correction (Phase 23).** §15 is additive only: no evidence file rewritten, the `ET-114-R1` FAIL verdict expressly stands, `IR-177`/`IR-178` and every prior document are un-edited, backdating is expressly prohibited, and the correction is bound onto a future `GOV-` cycle rather than performed now. ✅ No historical rewrite. No finding.
- **Successor governance (Phase 24).** §17 bars the authoring session from executing, requires a cleared fresh independent review before execution, and bars the reviewer from later performing the smoke; §18 states that even a full PASS means only that remediation evidence is complete and a successor review is required — so the execution result cannot be self-accepted. No future SHA is predicted or encoded anywhere (§17 states this explicitly, and this review confirmed the document contains no SHA of its own future commit), and the `IR-179` figure is labelled non-binding. ✅ No circularity. No finding.

## 18. Release boundary (Phase 25)

§18 and §19 jointly prohibit ZIP, signing, checksum publication, release notes or declaration, tag, push, GitHub Release, publication, readiness review, blocker discharge, `RR-005`, and any `v0.3.0` release declaration, and carry forward unchanged: `IR-175` F-1 open, `RB-4`/`RB-9`/`RB-10`/`RB-11` Standing, `REQ-12214` implemented/release-unverified, `RR-005` not begun, tags `v0.1.0`/`v0.2.0` only. Independently confirmed against Git: no `v0.3.0` tag exists. ✅ No finding.

## 19. Ranked findings (Phase 26)

### F-1 — `CreateProcessW` command-line construction is entirely unspecified for an image path containing spaces (CRITICAL, BLOCKING)

- **Severity:** Critical.
- **Exact section:** §5.1 (mechanism named, parameterization absent), §5.4 (specifies redirection only), §11 (lists "executable path" and "command-line arguments" as separate parameters without defining how they are combined).
- **Evidence:** A repository-wide search of `tasks/*.md` for `lpCommandLine`, `lpApplicationName`, `lpCurrentDirectory`, `dwCreationFlags`, `STARTUPINFOEX`, `PROC_THREAD_ATTRIBUTE`, and `StringBuilder` returns **zero matches** — no document in the chain, including R3, specifies any of them. The canonical target path verified read-only by this review is `C:\tmp\et114-edc74af-20260817-output\dist\WAR Pro\WAR Pro.exe`, containing two spaces.
- **Failure mode:** With `lpApplicationName = NULL` and an unquoted `lpCommandLine` — the most common P/Invoke formulation and the one an execution agent given no instruction may reasonably write — `CreateProcessW` interprets successive whitespace-delimited prefixes as candidate image paths: `C:\tmp\…\dist\WAR.exe`, then `C:\tmp\…\dist\WAR Pro\WAR.exe`, then the intended path. A wrong-binary launch would be classified under §4 case 5 (image path not canonical) and so would not consume the attempt, but it is discoverable only *during* the single authorized execution session, where §9 prohibits live instrumentation editing and §8.2 prohibits any further decoy invocation — so the session's only lawful outcome is a STOP and a new Work Order. Separately, `lpCommandLine` is an in/out parameter the API may write to, and R3 imposes no mutable-buffer requirement.
- **Why substantive:** R3's entire remediation consists of moving from a managed launcher that constructed and quoted the native command line on the caller's behalf (`Start-Process`) to a raw API where the Work Order is the only thing that can specify it. §5.2 removes all mechanism discretion from the execution agent precisely so nothing is decided at runtime; command-line construction is then left wholly to runtime discretion, at the one point that determines *which binary runs*. The mandatory decoy cannot rehearse it: `C:\Windows\System32\cmd.exe` contains no spaces, so a quoting defect passes preflight silently. This falls squarely within Phase 5's stated blocking criterion and within "native process creation" under Phase 27.
- **Minimum remediation:** Amend §5.4 (or add §5.4a) to fix, deterministically and without execution-agent discretion: that `lpApplicationName` carries the full canonical image path; that `lpCommandLine` is constructed with the image path enclosed in double quotes as `argv[0]` followed by the parameterized arguments; that `lpCommandLine` is supplied in a mutable buffer (e.g. `StringBuilder` / explicitly allocated native buffer) as the API contract requires; and that the exact literal command line used is recorded in evidence per §16 for both invocations.
- **Blocks execution:** **Yes.**

### F-2 — Nothing prohibits forced termination, which can synthesize a full PASS (HIGH, BLOCKING)

- **Severity:** High.
- **Exact section:** §6 (PASS conjunction), §12 items 11–14, §19 (prohibition list).
- **Evidence:** A search of the ET-114 chain for `TerminateProcess`, `Stop-Process`, `.Kill(`, "forced termination", and "force-kill" returns no prohibition in any document. R3 §12 item 11 requires only that `WM_CLOSE` be *posted*; §6 requires `WAIT_OBJECT_0`, `GetExitCodeProcess` returning `TRUE`, and a literal `0`.
- **Failure mode:** An execution session that posts `WM_CLOSE`, observes the window still open, and calls `TerminateProcess(hProcess, 0)` on the canonical handle produces exactly the accepted state: the wait returns `WAIT_OBJECT_0`, `GetExitCodeProcess` returns `TRUE`, and the retrieved literal is `0`. Every §12 criterion is satisfied and a PASS is recorded — while the property the smoke exists to establish (that the frozen `WAR Pro` build shuts down cleanly on `WM_CLOSE` and exits `0` of its own accord) was never demonstrated. This is a fabricated PASS reachable without violating any written clause, on the sole non-repeatable attempt.
- **Why substantive:** Phase 19 requires that forced termination not be usable as a PASS mechanism, and Phase 27 names "exit-code correctness" and "evidence admissibility" as verdict-determining. R3 is also the first cycle to place a kill-capable native handle directly in the instrumentation's P/Invoke surface, which makes the omission materially more reachable than in prior cycles. Recorded honestly: this gap is **inherited across the chain rather than introduced by R3**, and prior reviews did not reach it — but R3 is the document that must now close it.
- **Minimum remediation:** Add to §6 and §19 an explicit prohibition on `TerminateProcess`, `Process.Kill`, `Stop-Process`, and any other forced termination of the canonical target at any point in the cycle; require the evidence record to assert affirmatively that termination followed `WM_CLOSE` alone and that no forced-termination API was invoked; and state that a target which has not exited within the §6 timeout is `WAIT_TIMEOUT` → FAIL, with no kill-and-recheck permitted.
- **Blocks execution:** **Yes.**

### F-3 — `STARTUPINFO` sizing, creation flags, working directory, and environment are unspecified (HIGH, BLOCKING)

- **Severity:** High.
- **Exact section:** §5.4.
- **Evidence:** §5.4 specifies `dwFlags |= STARTF_USESTDHANDLES` and the three std-handle members, and nothing else. `STARTUPINFO` vs `STARTUPINFOEX` selection and the mandatory `cb` size field, `dwCreationFlags`, `lpCurrentDirectory`, and `lpEnvironment` are absent from the document (search evidence as in F-1).
- **Failure mode:** An unset or wrongly-sized `cb` causes `CreateProcessW` to fail or to ignore `STARTF_USESTDHANDLES`, silently discarding the redirection the decoy proved. An unspecified working directory means the frozen one-dir PyInstaller target starts with whatever CWD the host happened to have, which is neither recorded nor reproducible and can alter the application's resource resolution relative to the R1 baseline. Unspecified creation flags leave console-allocation and Unicode-environment behaviour to chance. Each of these is decided at runtime by the execution agent on a non-repeatable attempt, and the target's outcome cannot be distinguished from an application defect afterwards.
- **Why substantive:** Phase 5 requires structure sizing, fixed creation flags, and an explicit working directory as confirmation items; §5.2's own principle is that the execution agent chooses nothing about process creation. The document applies that principle to *mechanism* but not to *parameters*.
- **Minimum remediation:** In the same §5.4 amendment as F-1, fix: the structure variant and that `cb` is set to its exact size before the call; the exact `dwCreationFlags` value (including whether `CREATE_UNICODE_ENVIRONMENT` is set) for both invocations; `lpCurrentDirectory` as an explicit literal (the canonical `dist\WAR Pro\` directory being the natural choice for a one-dir frozen target) rather than inherited; and `lpEnvironment` as `NULL`/inherited, stated explicitly. Require all four to be recorded in evidence.
- **Blocks execution:** **Yes.**

### F-4 — The native wait timeout is undefined and not required to be pre-declared (MEDIUM)

- **Severity:** Medium.
- **Exact section:** §6 step 1 — `WaitForSingleObject(hProcess, <bounded timeout>)`.
- **Evidence:** The placeholder is never resolved anywhere in the document; no value, no derivation rule, and no §16 field requiring the value to be recorded before execution (contrast §10 item 5, which pre-declares script hashes).
- **Failure mode:** The execution session picks the timeout at runtime. Too short and a healthy target yields `WAIT_TIMEOUT` → FAIL on the one authorized attempt for a purely instrumentation-side reason; too long and a hung target consumes the session without a bounded outcome. Either way the acceptance criterion is not deterministic and a successor reviewer cannot tell whether the chosen bound was reasonable at the time or fitted afterwards.
- **Why substantive:** It reintroduces execution-time discretion into a PASS/FAIL determinant on a non-repeatable attempt — the precise class of discretion §4, §5.2, and §8.1 each eliminate elsewhere. Not blocking on its own, because any outcome it produces is fail-closed (FAIL, never a false PASS).
- **Minimum remediation:** State an explicit literal timeout in §6 for each invocation and add it to §16.1/§16.2 as a field recorded before execution.
- **Blocks execution:** No — but it should be fixed in the same amendment.

### F-5 — Shared-implementation identity is asserted by hash without defining what is hashed (MEDIUM)

- **Severity:** Medium.
- **Exact section:** §11; §16.1 bullet 3; §16.2 bullet 4.
- **Evidence:** §16.1 requires "shared-implementation identity (the routine of §11) and its SHA-256" and §16.2 requires "shared-routine SHA-256", but §9 and §16 contemplate two distinct scripts (preflight and attempt), and no clause requires the routine to reside in a single shared file, nor defines the byte boundaries over which "the routine's" hash is computed.
- **Failure mode:** An execution agent writes the routine twice, once in each script — literally the "second exit-code capture path" §11 forbids — and records two hashes computed over two differently-delimited text spans, or over the two containing scripts. A successor reviewer comparing them cannot distinguish "same routine, differently framed" from "two implementations that have already drifted."
- **Why substantive:** §11 is the control that guarantees the decoy actually rehearses the target's capture path; a control whose verification input is undefined is weaker than it reads. It is not blocking because the textual prohibition is unambiguous and a violation would be a recorded governance violation, but the mechanical check the Work Order intends does not yet exist.
- **Minimum remediation:** Require the canonical observation routine to live in exactly one file (e.g. a dot-sourced `.ps1` module) invoked by both the preflight and attempt scripts, and define the recorded SHA-256 as the hash of that whole file, recorded identically in both evidence records.
- **Blocks execution:** No.

### F-6 — Handle-inheritance breadth and two cleanup asymmetries (OBSERVATION)

- **Severity:** Observation.
- **Evidence:** `bInheritHandles = TRUE` (§5.4) inherits every inheritable handle in the host process rather than a `PROC_THREAD_ATTRIBUTE_HANDLE_LIST`-restricted set; §5.3's parent-side close of the redirection handles is conditioned on `CreateProcessW` returning `TRUE`, leaving the `FALSE` path leaking them; and §5.6 defines no disposition for the canonical handle when evidence persistence itself fails (closing is permitted only *after* step 6 completes).
- **Failure mode:** None that affects PASS/FAIL. The parent closes its redirection copies immediately and reads the files only after `WAIT_OBJECT_0`, so no finalization or deadlock hazard follows; both leak paths terminate in a STOP or FAIL after which the host exits.
- **Minimum remediation:** None required. Optionally note the intended `STARTUPINFOEX` restriction and a `finally`-style close for the failure paths in the successor Work Order.
- **Blocks execution:** No.

### F-7 — Evidence remains Git-unbound at review time (OBSERVATION, standing)

- **Severity:** Observation.
- **Evidence:** §14 discloses that evidence and execution records remain untracked until a later `GOV-` cycle, cites the precedent chain (`ET-114-R1` §8, `IR-175` §3, `IR-176` F-3, `IR-177` F-6, `IR-178` §13, `GOV-021`–`GOV-028`), and requires a SHA-256 manifest, a deterministic inventory, and explicit disclosure to the successor reviewer as interim mitigation.
- **Failure mode:** Evidence is not tamper-evident between execution and the `GOV-` cycle. Unchanged from the standing accepted position; no new fail-open is added and the authority model is not expanded.
- **Minimum remediation:** None within this Work Order's authority. The follow-on `GOV-` cycle required by §14 remains the closure path.
- **Blocks execution:** No.

## 20. Verdict (Phase 27)

**The central review question:** *has ET-114-R3 converted exit-code capture from managed-`Process`-object behaviour into a single, holdable, verifiable native process-handle chain with no retry or fallback?*

On **ownership and retry**, the answer is an unqualified yes: §5.1/§5.2 leave exactly one acquisition mechanism with no fallback and no salvage handle; §5.6 mandates an unbroken retention window closing only after evidence persistence; §6/§7 derive the result exclusively from native observable values with no ETS, coercion, or default-zero dependency; §8.1/§8.2 remove the retry allowance entirely, including the session-restart circumvention. **`IR-178` F-A and F-B are both fully closed, by the stricter of the offered remediations in each case.**

On the **chain being fully deterministic**, the answer is not yet yes. The native creation call R3 now makes canonical is specified only on its redirection half; its image-path, command-line, structure-sizing, flags, and working-directory parameters are left to execution-time discretion (F-1, F-3), the mandatory decoy cannot rehearse the one that matters most, and nothing in the chain prevents a forced termination from synthesizing the exact literal `0` the cycle exists to prove (F-2).

Three findings each independently satisfy a Phase 27 rejection category — F-1 and F-3 under "native process creation," F-2 under "exit-code correctness" and "evidence admissibility."

**Verdict = Rejected.**

This is not a rejection of the remediation's design, which this review found correct, minimal, and fully responsive to both of `IR-178`'s blocking findings. It is a rejection of an incompletely specified native-creation surface that R3's own mechanism change created, plus one inherited gap that the same amendment should close. All three are mechanical additions to §5.4, §6, and §19 — no redesign, no reopening of Candidate `C`, no change to §4, §8, §10–§18.

## 21. Review document and commit

- Path: `tasks/IR-179-organization-independent-review-of-et-114-r3-single-canonical-handle-and-single-shot-decoy-preflight-remediation-work-order.md`
- Exactly one file committed. No edit to `ET-114-R3`, to `IR-178`, or to any other prior tracked file. No evidence file created, edited, or touched.

## 22. ET-114-R3 execution authorization

**Not authorized.** No execution session may act on `ET-114-R3` under this review. The §10 precondition 2 ("independent review approval… with no blocking condition") is not satisfied.

## 23. Release authorization

**Not authorized by this review.** No ZIP, signing, checksum publication, tag, push, GitHub Release, publication, readiness review, or blocker discharge. Unchanged: `IR-175` F-1 open; `RB-4`/`RB-9`/`RB-10`/`RB-11` Standing; `REQ-12214` implemented/release-unverified; `RR-005` not begun; no `v0.3.0` tag.

## 24. Next minimum step

Author `ET-114-R4` amending §5.4 to fix the `CreateProcessW` parameterization deterministically (quoted `lpApplicationName`/`lpCommandLine` construction in a mutable buffer, structure variant and `cb`, `dwCreationFlags`, explicit `lpCurrentDirectory`, `lpEnvironment`), §6 to state a literal wait timeout, and §6/§19 to prohibit forced termination of the canonical target — then submit it for a fresh organization-independent review under a freshly re-derived `IR-` identifier before any execution session acts.

## 25. Explicitly not performed by this review

No launch of `WAR Pro.exe`. No decoy launch of any kind — no process was created by this review. No smoke test. No build. No mutation of any evidence file. No edit to `ET-114-R3`, `IR-178`, or any other prior governance document. No `stash`/`reset`/`clean`/`restore`. No ZIP. No signing. No tag. No push. No GitHub Release. No publication. No blocker discharge. No release authorization. The only filesystem operations against ET-114 material were read-only: a size/SHA-256 recomputation of the existing canonical EXE, a directory listing of its parent, and text searches over `tasks/*.md`.
