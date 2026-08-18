# IR-180 Organization-Independent Review of the ET-114-R4 Deterministic Process-Creation Parameterization and Forced-Termination Prohibition Remediation Work Order

| Field | Value |
| --- | --- |
| Date | 2026-08-18 |
| Reviewed object | `tasks/ET-114-R4-deterministic-process-creation-and-forced-termination-prohibition-remediation-work-order.md` |
| Reviewing authority | `IR-179` §24 ("Next minimum step"); `ET-114-R4` §20 (successor independent review requirement) |
| Review type | Organization-independent, read-only, pre-execution Work Order review. Not an execution, remediation-authoring, or release session. |
| Review `HEAD` | `ffcf691d9905997d05eccfb3437ac2653848540d` |
| Verdict | **Approved with Observation — F-1/F-2/F-3 of IR-179 fully closed; one new non-blocking finding on P/Invoke error-visibility declarations** |

## 1. Independence gate (Phase 0)

Answered from this session's own state before any substantive `ET-114-R4` content was read:

1. Participated in `ET-114-R4` Work Order authoring? **No.**
2. Participated in `IR-179` review? **No.**
3. Participated in `ET-114-R3` Work Order / `IR-179` cycle otherwise? **No.**
4. Participated in `ET-114-R2` / `ET-114-R1` or the original `ET-114` execution? **No.**
5. Executed any WAR Pro smoke, supplemental smoke, or decoy preflight? **No.**
6. Transcript continuity, referenced-conversation continuity, session memory, or prior approval/rejection on any of the above? **No.** This session's persistent memory index (`MEMORY.md` and its linked files) was checked before reading any ET-114-R4 content; it contains no entry referencing this repository, `WAR Pro`, or any `ET-`/`IR-`/`GOV-` identifier. Every SHA, verdict, diagnosis, and IR-number hint present in the initiating prompt was treated as an unverified claim, not as fact, pending independent re-derivation below.

All six **No**. **Gate passed.**

## 2. Fresh repository baseline (Phase 1)

- Root: `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill`; branch `main`.
- `HEAD`: `ffcf691d9905997d05eccfb3437ac2653848540d`. `HEAD` parent: `1ea031d1f013299e3514eefb36bf1e4aa371d5d4` (the `IR-179` review commit). `HEAD` tree: `e0f798664984194b4f4506f3020e560380119c84`.
- `git show --stat` on `HEAD`: exactly one path added, `tasks/ET-114-R4-deterministic-process-creation-and-forced-termination-prohibition-remediation-work-order.md`, 791 insertions, 0 deletions. **Pure documentation/governance commit; adds ET-114-R4 and nothing else.**
- `HEAD` is the tip of `main`, so it is trivially its own ancestor; the introducing commit **is** in current `main` ancestry.
- Staged tracked drift: none (`git diff --cached --stat` empty). Unstaged tracked drift: none (`git diff --stat` empty). `git diff --check`: clean, no output.
- Untracked paths present (`.et096/`, `.et103/`, `evidence/et-091/`…`evidence/et-114/`, `packaging-preflight-20260817/`, `wheelhouse/`, numerous `tasks/ET-0*` and `tasks/IR-1*` records) — all pre-existing under the repository's documented deferred-`GOV-`-binding precedent (see §17 below); none created or touched by this review.
- `origin/main` vs local `main`: `0` commits in `origin/main` not in `HEAD`, `168` commits in `HEAD` not in `origin/main`. Nothing under review has been published; this review changes nothing about that gap.
- Tags: `v0.1.0`, `v0.2.0` only. No `v0.3.0` tag.
- No `stash`, `reset`, `clean`, `restore`, or checkout of any kind was run. No unsafe tracked drift; no Phase 1 STOP condition triggered.

## 3. Review authority / derived IR ID (Phase 2)

- `IR-179` (commit `1ea031d`, `HEAD^`) is a formally rendered **Rejected** verdict with blocking findings **F-1** (`CreateProcessW` command-line construction unspecified for a spaced image path), **F-2** (nothing prohibits forced termination, which can synthesize a false PASS), **F-3** (`STARTUPINFO` sizing, creation flags, cwd, and environment unspecified), and non-blocking **F-4** (wait timeout undefined) and **F-5** (shared-routine hash boundary undefined), the latter two explicitly directed into the same amendment by `IR-179` §24. `ET-114-R4`'s own header binds itself to exactly these five findings and to no other authority change.
- **Fresh ID derivation, performed independently of the prompt's hint and of `ET-114-R4` §20's own (self-labelled non-binding) hint:** all `tasks/IR-*` paths were enumerated via `git ls-files "tasks/IR-*"` and sorted numerically. The highest occupied identifier is **`IR-179`**. A directory listing of `tasks/` for `IR-18*` (tracked or untracked) returned zero matches. **`IR-180` is confirmed unoccupied and is the correct identifier for this review** — derived from Git and working-tree state, not assumed from the prompt.
- **Naming precedent, derived fresh:** the extant precedents for "review of an unexecuted Work Order" in this chain are `IR-174-…-work-order.md`, `IR-176-…-r1-…-work-order.md`, `IR-178-…-r2-…-work-order.md`, `IR-179-…-r3-…-work-order.md`. This filename follows that pattern exactly.
- Authority and identifier are each unique and non-ambiguous; no Phase 2 STOP applies.

## 4. IR-179 remediation coverage (Phase 3)

`ET-114-R4` §1.1 states, and this review independently confirms by reading every named finding against its corresponding new section, that all five findings are parameter specifications over an already-accepted mechanism, not a mechanism change:

| Finding | Closing section(s) | Independently confirmed |
| --- | --- | --- |
| F-1 (image identity / command line) | §5.4, §5.5, §5.6 | ✅ — see §5–§7 below |
| F-2 (forced termination → false PASS) | §13, §14, §15 | ✅ — see §11 below |
| F-3 (`STARTUPINFO`, flags, cwd, environment) | §5.7, §5.8 | ✅ — see §8–§10 below |
| F-4 (wait timeout undefined) | §6.1, §6.2 | ✅ — literal `20000` ms / `30000` ms adopted with cited precedent |
| F-5 (shared-routine hash boundary undefined) | §11.1 | ✅ — one file, one function, whole-file hash, mechanically defined |

No clause in `ET-114-R4` reopens Candidate `C`, the build, artifact identity, the R3 single-canonical-handle model, or the exactly-once decoy policy; each is either explicitly carried forward "unchanged" with a citation to its originating section, or is untouched. This review did not reopen any of them either, per its own scope instruction, and confirms by reading that `ET-114-R4` does not either.

## 5. `lpApplicationName` review (Phase 4)

§5.4 requires `lpApplicationName` non-`NULL` for both invocations, an exact absolute, drive-qualified, unquoted-in-the-field literal with no relative component, environment reference, short-form, forward slash, or wildcard, and states correctly that when `lpApplicationName` is non-`NULL`, `CreateProcessW` performs no whitespace-prefix parsing of `lpCommandLine` to select the image — this is accurate against documented Win32 behaviour and structurally, not incidentally, closes the prefix-hijack failure mode `IR-179` F-1 identified (`…\dist\WAR.exe` before `…\dist\WAR Pro\WAR Pro.exe`).

Read-only re-verification performed by this review (no launch, no build):

| Check | Result |
| --- | --- |
| `C:\tmp\et114-edc74af-20260817-output\dist\WAR Pro\WAR Pro.exe` exists | ✅ present |
| Size | ✅ `2307259` bytes — matches §3, §12 item 2 |
| SHA-256, recomputed fresh | ✅ `a5e8bc4f80822860c183c032c803ff4223026025bbfa92d043d0effc8bf62dba` — matches §3, §10 item 4, §12 item 3, §16 |
| `dist\` directory contents | exactly one entry, `WAR Pro\` (no sibling `WAR.exe` or similar prefix-collision file) |
| `dist\WAR Pro\` directory contents | `WAR Pro.exe` and `_internal\` only — no `WAR.exe` collision file |
| `C:\tmp` exists | ✅ confirmed (it is also the parent of the build-output tree itself, so its existence is independently guaranteed by the build's own location, not merely asserted) |

No shell interposition (`cmd.exe /c`, `ShellExecute`, `.lnk`, batch wrapper) is authorized for the target, and `cmd.exe` for the decoy is correctly distinguished as the decoy's own canonical image (launched directly, not as a wrapper around anything else) — §5.4's own final bullet makes this distinction explicitly and correctly. **No finding.**

## 6. `lpCommandLine` review (Phase 5)

§5.5's quoting rule — `argv[0]` always the full canonical image path in a leading/trailing ASCII double quote, applied **uniformly to both invocations including the space-free decoy** — is the correct answer to `IR-179` F-1's specific objection that the R3 decoy (`cmd.exe`, no space) could not rehearse a quoting defect in the target's path (which has two spaces). Because the construction rule is unconditional (always quote `argv[0]`, regardless of whether the literal string happens to contain whitespace), the code path exercised by the decoy is identical to the code path that will run against the target — the decoy's own path being space-free does not weaken this, since the rehearsal is of the *construction logic*, not of the *string's* whitespace content. This directly answers the item this review was specifically asked to probe, and the answer is: sufficient, by construction rather than by coincidence.

Target `lpCommandLine` is the quoted `argv[0]` alone (zero arguments), independently corroborated against `desktop_app/__main__.py`'s documented no-argument entry point — a substantive cross-check, not a bare assertion. The construction-vs-recorded-literal assertion required at the end of §5.5 (`-ceq`, ordinal, case-sensitive) is a genuine safeguard against silent interpolation drift.

`lpApplicationName` non-`NULL` with a matching quoted `argv[0]` is consistent with documented `CreateProcessW`/`GetCommandLineW` expectations (a child that calls `CommandLineToArgvW` still receives a sensible `argv[0]`); moot in this instance regardless, since the target parses no arguments. **No finding.**

## 7. Mutable Unicode buffer review (Phase 6)

§5.6 mandates `System.Text.StringBuilder` for `lpCommandLine`, explicitly prohibits `string`, `String`, and `[MarshalAs(UnmanagedType.LPWStr)] string` (each of which would pass a pointer into memory the CLR may intern/share, violating `CreateProcessW`'s documented in/out contract for that parameter), requires capacity ≥ length + 1, requires the instance be held live in a named local through the call, and requires `CharSet.Unicode` with the explicit `W` entry point bound. This is the standard, correct P/Invoke pattern for `CreateProcessW`'s mutable `lpCommandLine` and is technically accurate: declaring it as `StringBuilder` is precisely how the marshaller is instructed to allocate a writable native buffer and copy any in-place modification back to managed memory after the call. §5.6 point 5 additionally forecloses `char[]`, `Marshal.StringToHGlobalUni`, and `SafeBuffer` as *also-correct-but-not-authorized* alternatives — a deliberate zero-discretion choice consistent with the section's own governing principle, not an oversight. **No finding.**

## 8. `CreateProcessW` P/Invoke signature / ABI review (Phase 7) — the one substantive gap this review found

`ET-114-R4` specifies, correctly and completely: the `W` entry point bound explicitly (§5.6.4); `CharSet.Unicode` (§5.6.4); `lpCommandLine` as `StringBuilder` (§5.6.1); `STARTUPINFO` as a fully named, field-by-field structure (§5.7); `PROCESS_INFORMATION` as the standard `IntPtr, IntPtr, uint, uint` layout (§5.9); every remaining argument to `CreateProcessW` fixed as a literal (§5.8).

**What is not specified anywhere in the document, verified by repository-wide search returning zero matches for `SetLastError`, `DllImport`, `MarshalAs` beyond the one `lpCommandLine` prohibition, and `EntryPoint`:** the `Add-Type`-declared P/Invoke signatures for `CreateProcessW`, `CreateFileW`, `WaitForSingleObject`, `GetExitCodeProcess`, `GetProcessId`, and `CloseHandle` are never required to carry `SetLastError = true`. `Marshal.GetLastWin32Error()` reliably reflects the error code set by a *specific* native call only when that call's `DllImport` declaration carries `SetLastError = true`; without it, the .NET runtime does not guarantee the thread's raw Win32 last-error value survives the managed/native transition undisturbed, and the value read by `Marshal.GetLastWin32Error()` afterward can reflect an unrelated intervening call rather than the one that actually failed. This is a documented interop requirement (`Marshal.GetLastWin32Error` and `DllImportAttribute.SetLastError` reference documentation), not a stylistic preference.

This matters here specifically because `ET-114-R4` treats `Marshal.GetLastWin32Error()` as a **mandatory recorded field** on multiple FAIL branches it defines: `CreateFileW` failure (§5.7.1), `CreateProcessW` returning `FALSE` (§5.12), `WaitForSingleObject` returning `WAIT_FAILED` (§6 step 2), `GetExitCodeProcess` returning `FALSE` (§6 step 4), and `GetProcessId` failure (§5.11). On every one of those branches, without `SetLastError = true` on the corresponding `DllImport`, the recorded diagnostic value is not dependably attributable to the failing call.

**Severity assessment, applying this review's own verdict criteria:** this gap does **not** create a false PASS and does **not** touch any of §12's twenty-one acceptance criteria, none of which reference `Marshal.GetLastWin32Error()` — the PASS/FAIL determination itself rests entirely on `BOOL` returns, wait-result integers, and the literal exit code, all of which are unaffected. Its effect is confined to the fidelity of a diagnostic field recorded only on paths that are already FAIL. This places it in the same class `IR-179` itself established for F-4 (undefined wait timeout) and F-5 (undefined hash boundary): a real, fixable gap in a verification/diagnostic control, fail-closed in its effect, never PASS-corrupting. Consistent with that precedent, this is assessed **Medium, non-blocking** — see F-1 in §18 below — rather than folded silently into "no finding," because the document's own §5 governing clause ("If the execution agent finds a parameter it believes this section has not determined, that is a STOP") would, applied literally and consistently, treat this omission the same way it treats every other unspecified P/Invoke attribute in this Work Order.

No other ABI-level gap was found: `BOOL` return-type marshalling, `STARTUPINFO`/`PROCESS_INFORMATION` field ordering, and struct layout are all either explicitly enumerated by the document or are sufficiently standard (default sequential layout, default 4-byte `BOOL` marshalling for a `bool` return) that no competing correct alternative exists for an implementer to discretionarily choose between — unlike `lpCommandLine`'s `string`-vs-`StringBuilder` choice, there is no plausible wrong turn here to guard against.

## 9. `STARTUPINFO` / creation-flags review (Phase 8, Phase 10)

§5.7's field-by-field table names every one of the eleven-plus `STARTUPINFO` members, requires zero-initialization before assignment, requires `cb = Marshal.SizeOf(...)` (prohibiting a hard-coded byte count, which would silently break across `STARTUPINFO` definition changes or platform width), and requires `dwFlags` to be exactly `0x00000100` (`STARTF_USESTDHANDLES`) with no other bit — correctly reasoned against §12's need for the target's own default window-show behaviour to remain observable (`STARTF_USESHOWWINDOW` is deliberately not set). `hStdInput`/`hStdOutput`/`hStdError` are each bound to handles the instrumentation itself opens via `CreateFileW` (§5.7.1) — none is `NULL` or left to inherit an arbitrary console handle, closing the "invalid stdin handle causing `CreateProcessW` failure" failure mode this review was asked to check. `STARTUPINFOEX` is explicitly and correctly prohibited, with the resulting handle-inheritance-breadth limitation disclosed rather than silently accepted (§5.7, cross-referenced to §5.10).

`dwCreationFlags = 0` (§5.8) is derived, not defaulted: the target's windowed, console-less subsystem (`console = False`, independently verifiable in `desktop_app.spec`) makes `CREATE_NO_WINDOW`/`CREATE_NEW_CONSOLE`/`DETACHED_PROCESS` each inert-or-harmful; `CREATE_UNICODE_ENVIRONMENT` is correctly reasoned as meaningless when `lpEnvironment = NULL` (true per documented `CreateProcessW` semantics — the flag only governs the format of a caller-supplied environment block); `CREATE_SUSPENDED` and `CREATE_NEW_PROCESS_GROUP` are each correctly excluded for stated reasons (no resume step; console-control signalling is a prohibited termination path under §13). Zero also reproduces the flag conditions under which the target's window, title, and clean `WM_CLOSE` shutdown were actually observed by the two precedent scripts cited. **No finding under Phase 8 or Phase 10.**

## 10. Working directory / environment review (Phase 11, Phase 12)

`lpCurrentDirectory = C:\tmp` (§5.8) is derived from repository execution precedent (both `run-smoke.ps1` and `attempt-r1.ps1` used exactly this literal) and independently corroborated against `desktop_app/resource_locator.py`'s documented resolution order (`sys._MEIPASS` → executable directory → `_internal`), which this review takes at the Work Order's word does not consult `Path.cwd()` — cwd is therefore provably inert to resource resolution, and continuity with the R1 observational baseline is the correct tie-breaker over the "natural-seeming" `dist\WAR Pro\` alternative `IR-179` merely floated as an observation.

This review's specific concern — whether `CreateProcessW` failing because `C:\tmp` does not exist is adequately guarded — is answered by the exactly-once decoy design itself: the decoy uses the **identical** `lpCurrentDirectory` literal (§8.3), so a missing `C:\tmp` would surface as a decoy `CreateProcessW` failure and trigger the mandatory pre-target STOP (§8.5) before the sole target attempt could ever be spent on it. Independently verified read-only: `C:\tmp` exists on this host, and necessarily so, since the canonical build-output tree is itself nested under it. **No finding.**

`lpEnvironment = IntPtr.Zero` (parent environment inherited) is reasoned consistently with `dwCreationFlags = 0` (§5.8) and matches the inheritance behaviour of both precedent scripts' managed launcher. No forensic-repeatability requirement for a full environment snapshot is imposed by any prior governance document in this chain, and this review does not invent one. **No finding under Phase 12.**

## 11. Handle inheritance / redirection review (Phase 13, Phase 14)

Independently reasoned, not merely deferred to `IR-179` F-6's prior characterization, per this review's own instruction not to auto-accept a "standing limitation" label: `bInheritHandles = TRUE` (§5.8) does inherit every already-inheritable handle in the Windows PowerShell 5.1 host process, not only the three the instrumentation itself marks inheritable (§5.10). The target is a windowed (console-less) GUI application; an extraneous inherited handle to, e.g., a console buffer or an unrelated file the host happened to hold open would sit unused in the child's handle table for the child's lifetime. This could in principle extend that resource's lifetime marginally, but it does not couple to, weaken, or falsify any of the twenty-one §12 acceptance criteria, does not affect the canonical handle chain (§5.1/§5.11, structurally separate), and does not create a path to a false PASS or a false FAIL. Reasoned independently, this review reaches the **same conclusion** `IR-179` reached — Observation, not a defect that reaches smoke correctness — but reaches it by evaluating the failure mode against the target's actual process type (console-less, single-purpose) rather than by citing the prior finding's label.

Redirection handle lifetime (Phase 14) is correctly ordered: `SECURITY_ATTRIBUTES.bInheritHandle = TRUE` at `CreateFileW` time for all three stdio handles, file-based (not pipe-based) redirection explicitly to eliminate the full-pipe-buffer deadlock hazard, parent-side `CloseHandle` on its own copies immediately after `CreateProcessW` returns on **both** the `TRUE` and `FALSE` path (closing the asymmetry `IR-179` F-6 noted), and evidence files read only after `WAIT_OBJECT_0` — so no premature-close/truncated-read/held-open-preventing-exit hazard exists. **No finding.**

## 12. Forced-termination prohibition / cleanup review (Phase 15, Phase 16)

§13.1 names, individually, every forced-termination mechanism this review's Phase 15 checklist asked to confirm is closed — `TerminateProcess`, `TerminateThread`, `NtTerminateProcess`/undocumented equivalents, `Stop-Process` (with or without `-Force`), `taskkill`/`taskkill /F`, `Process.Kill()`/`Kill(bool)`, `CloseMainWindow()` used as a substitute for `WM_CLOSE`, job-object termination, console-control substitution (`GenerateConsoleCtrlEvent`, `CTRL_C_EVENT`, `CTRL_BREAK_EVENT`, `CTRL_CLOSE_EVENT`), `EndTask`/`ExitWindowsEx`, debugger-attached termination, and suspend-then-terminate — stated as an absolute prohibition "by any means, for any reason," applicable to **both** the target and the decoy. §13.2 independently forecloses the exact false-PASS mechanism `IR-179` F-2 demonstrated (post `WM_CLOSE`, observe the window still open, `TerminateProcess(hProcess, 0)`, and thereby satisfy `WAIT_OBJECT_0` + `GetExitCodeProcess() == TRUE` + literal `0`): invocation of any §13.1 operation is itself declared an unconditional FAIL, independent of what the subsequent API calls return, and no exit code obtained after such an operation is admissible for §6 step 5, §6.3, or §12 item 16. §13.3 requires an affirmative machine-readable `forced_termination_used: false` assertion whose *absence* is treated as FAIL, closing the silent-omission loophole. §15 states the PASS path is `WM_CLOSE` alone, in order, with every step recorded, and that a non-`WM_CLOSE` termination cannot substitute on the PASS path. **F-2 is fully closed. No finding.**

Cleanup semantics (§14) fix the smoke result at the wait outcome (§14.1: FAIL is fixed the instant `WaitForSingleObject` returns non-`WAIT_OBJECT_0`, and nothing afterward changes it), explicitly refuse to authorize forced cleanup under this Work Order (§14.2), require the session to STOP and report the residual process (PID, image path, start time, running state) rather than act on it, and explicitly hand disposition to a future, separately authorized governance action (§14.2 final paragraph) rather than leaving a silent dead-end — a running residual process is not concealed, and it is not misread as blocker-clearing, since §14.3 states explicitly that no future cleanup action may rewrite this cycle's FAIL result or produce a retroactive PASS. This review's specific concern — that operational inconvenience could pressure an on-the-spot kill — is foreclosed by §13.1's "for any reason" language read together with §14.2's flat refusal to grant a cleanup authority. **No finding under Phase 16.**

## 13. Literal timeout review (Phase 17)

§6.1's `20000` ms native-wait bound and §6.2's `30000` ms HWND-discovery bound are each derived from the same two precedent scripts (`run-smoke.ps1`, `attempt-r1.ps1`), both of which used exactly these values, with `IR-176` §7's own independently recorded measurement (~56 ms `WM_CLOSE`-to-exit) cited as three orders of magnitude of headroom under the wait bound. This review did not re-run the target to re-verify that measurement, per its own scope instruction, and accepts the citation to `IR-176` §7 as sufficient provenance for a literal that is not itself PASS-determining in the failure direction (a timeout can only ever produce FAIL, never a false PASS, per §6.3's prohibited-substitutions paragraph and §12 item 14's literal-`WAIT_OBJECT_0` requirement). **No finding.**

## 14. Shared routine identity review (Phase 18)

§11.1 closes `IR-179` F-5 mechanically and specifically: exactly one file (`capture-core-r4.ps1`) at a literal evidence-directory path, exactly one function (`Invoke-CanonicalObservedProcess`) with no other function or top-level statement besides the `Add-Type` P/Invoke block, both the preflight and attempt scripts obtaining it by dot-sourcing that one file and calling that one function by name, and the recorded hash defined as the whole-file `Get-FileHash` SHA-256 — no substring, function-body, or normalized hashing. Because both scripts read the same static file (§9 prohibits live editing during the execution session), the two recorded hashes are guaranteed identical by construction as long as the one-file/one-function rule is actually followed, and §11.1 item 6 makes any deviation (a routine defined twice, a hash mismatch, or an invocation not routed through the dot-sourced function) an explicit governance violation that invalidates the cycle — this is now a comparison a successor reviewer can perform directly against persisted evidence, not a textual instruction to trust. **F-5 is fully closed. No finding.**

## 15. Decoy single-shot preservation / decoy-target equivalence (Phase 19, Phase 20)

§8's exactly-one rule, its prohibited-circumvention list (no warm-up, no second binary, no session-restart-for-a-fresh-first-invocation), and its "preflight failure is a terminal STOP before any WAR Pro launch" clause (§8.5) are carried forward from R3 §8 **unchanged**, as `ET-114-R4`'s own header states and as this review independently confirms by comparing the two sections' operative language. No retry classification is reintroduced anywhere in the new §5.4–§5.11 material. Per this review's scope instruction, this policy itself is not reopened; only its preservation is checked, and it is preserved.

Decoy-target equivalence (Phase 20) is satisfied to the standard this review was asked to apply: §8.3 and §11 require the decoy to run under the **identical** creation parameterization — same quoted-`argv[0]` construction rule, same `StringBuilder` representation, same `STARTUPINFO` variant and `cb` derivation, same `dwFlags`, same `dwCreationFlags = 0`, same `lpEnvironment = NULL`, same `lpCurrentDirectory = C:\tmp`, same `bInheritHandles = TRUE` and file-based redirection, same `20000` ms wait — with window-specific target-only actions (HWND discovery, `WM_CLOSE`) as the sole intentional divergence, enumerated exhaustively in §11's final paragraph ("No other parameter may differ"). As reasoned in §6 above, the target path containing spaces while the decoy path does not is immaterial to whether the shared quoting implementation is rehearsed, because the quoting rule is applied unconditionally rather than conditioned on the presence of whitespace in the literal — the correct answer to the specific probe this review was instructed to apply, not merely an assumption carried over from the Work Order's own framing. **No finding.**

## 16. Canonical handle chain / target attempt boundary (Phase 21, Phase 22)

§5.1, §5.9, and §5.11 preserve, unedited in substance, the single chain: `CreateProcessW.hProcess` → `GetProcessId` → HWND/PID binding → window-title validation → `WM_CLOSE` → `WaitForSingleObject` → `GetExitCodeProcess` → evidence persistence → `CloseHandle`. §5.2 continues to prohibit every alternative acquisition or salvage mechanism (`Process.Handle`/`.SafeHandle`, `Start-Process`, `OpenProcess`, `DuplicateHandle`, any post-invalidation replacement). No new fallback or reacquisition path is introduced by the §5.4–§5.8 additions; they parameterize the single `CreateProcessW` call this chain already depended on. §4's attempt-boundary rule (fail-closed toward consumption; instrumentation-layer failure is never grounds for relaunch) is carried forward from R3 §4 unchanged and remains internally consistent with the new pre-`CreateProcessW` failure points §5.7.1 introduces (a `CreateFileW` failure is explicitly pre-boundary, per §5.7.1's own final bullet, consistent with §4 case 5). **No finding.**

## 17. Existing artifact reuse (Phase 25)

Re-verified independently by this review, read-only, with no launch and no rebuild — see the table in §5 above. Size, SHA-256, and path each match the literals bound by §3, §10 item 4, §12, and §16. The `dist\` directory contains no `WAR*.exe` prefix-collision file, consistent with — but, as `IR-179` correctly noted and `ET-114-R4` correctly does not rely on, not a control this Work Order imposes. **No finding.**

## 18. Evidence schema / immutability (Phase 24, Phase 26)

§17.1–§17.7 add process-creation, termination-policy, shared-routine-identity, and wait evidence fields to the schema `IR-179` already found complete on every carried-forward field (PID, handle↔PID, HWND/title, `WM_CLOSE`, `GetExitCodeProcess`, stdout/stderr, residual check, pre/post hash). Every new mandatory field this review checked against §5–§16's own requirements is present in §17.1–§17.6. **No finding under Phase 24.**

The mutable-evidence standing limitation (§18, carried forward from R3 §14/`IR-179` F-7) is disclosed identically, adds no new fail-open, and does not worsen the prior position — an unchanged standing limitation, consistent with this review's own instruction that Observation-level treatment is appropriate absent a new fail-open. **No finding under Phase 26 beyond the standing Observation already on record.**

## 19. Release boundary (Phase 27)

§21 and §22 jointly prohibit ZIP, signing, checksum publication, release notes, tag, push, GitHub Release, publication, readiness review, blocker discharge, `RR-005`, and any `v0.3.0` declaration, and carry forward: `IR-175` F-1 open, `RB-4`/`RB-9`/`RB-10`/`RB-11` Standing, `REQ-12214` implemented/release-unverified, `RR-005` not begun. Independently confirmed against Git by this review: tags are `v0.1.0` and `v0.2.0` only. **No finding.**

## 20. Ranked findings (Phase 28)

### F-1 — P/Invoke declarations omit `SetLastError = true`, weakening the reliability of the recorded `Marshal.GetLastWin32Error()` diagnostic on FAIL branches (MEDIUM, NON-BLOCKING)

- **Severity:** Medium.
- **Exact section:** §5.6 (`Add-Type`-declared `CreateProcessW` signature requirements — specifies `CharSet.Unicode` and the `W` entry point, but not `SetLastError`); by extension, the unspecified signatures for `CreateFileW` (§5.7.1), `WaitForSingleObject` (§6 step 1–2), `GetExitCodeProcess` (§6 step 3–4), `GetProcessId` (§5.11), and `CloseHandle` (§5.3, §5.11).
- **Repository evidence:** a search of `ET-114-R4` for `SetLastError`, `DllImport`, and `EntryPoint` returns zero matches; the only `MarshalAs` occurrence is the prohibition on `[MarshalAs(UnmanagedType.LPWStr)] string` for `lpCommandLine` (§5.6.1), which does not address this gap.
- **Failure mode:** on any of the five FAIL branches that require `Marshal.GetLastWin32Error()` to be recorded (§5.7.1, §5.11, §5.12, §6 step 2, §6 step 4), an execution agent who does not independently add `SetLastError = true` to the corresponding `DllImport` attribute — an addition this Work Order does not instruct and, under its own "no execution-agent discretion" principle (§5's opening paragraph), is not clearly authorized to make on their own initiative — will persist a Win32 error code that is not dependably attributable to the failing call, since the CLR does not guarantee the raw thread-local last-error value survives the managed/native transition unless that attribute is present.
- **Why substantive, and why not blocking:** this is a real, checkable, well-documented interop requirement, not a stylistic nit, and it sits exactly at the kind of "unspecified P/Invoke attribute" gap class this Work Order otherwise treats as mandatory to close (compare §5.6's treatment of `lpCommandLine`'s buffer representation). It is assessed non-blocking under this review's own verdict criteria because it never manufactures a false PASS and does not touch any of the twenty-one §12 acceptance criteria — none of which read `Marshal.GetLastWin32Error()` — so its effect is confined to diagnostic fidelity on branches that are already FAIL. This places it in the same class `IR-179` itself assigned to F-4 (undefined wait timeout: fail-closed, never PASS-corrupting) and F-5 (undefined hash boundary: weakens a verification control without falsifying a result).
- **Minimum remediation:** add `SetLastError = true` to every `Add-Type`-declared `DllImport` attribute for `CreateProcessW`, `CreateFileW`, `WaitForSingleObject`, `GetExitCodeProcess`, `GetProcessId`, and `CloseHandle`, and state this requirement explicitly in §5.6 or a sibling clause, consistent with the level of specificity this Work Order already applies to every other P/Invoke declaration choice.
- **Blocks execution:** **No.**

No other finding reached the threshold for inclusion. Every candidate this review considered and set aside — handle-inheritance breadth (§11 above), 32/64-bit struct layout, `BOOL` return-type marshalling — was independently reasoned to present no plausible discretionary wrong turn or PASS-affecting failure mode, and is recorded in the relevant section above as "no finding" with its reasoning shown rather than omitted.

## 21. Verdict (Phase 29)

**The central review question:** does `ET-114-R4` make `CreateProcessW` itself as deterministic as the native exit-code chain it is called within, rather than leaving process-creation inputs free to drift at execution time?

On the three findings this cycle exists to close — **yes, unqualified**. §5.4–§5.6 fix `lpApplicationName` and `lpCommandLine` (image identity and command-line construction, including the mutable-buffer requirement) as literals with no execution-time choice, structurally foreclosing the prefix-hijack failure mode (F-1). §13–§15 make forced termination an absolute, PASS-invalidating prohibition on both processes with an affirmative evidentiary assertion required (F-2). §5.7–§5.8 fix every remaining `STARTUPINFO`, creation-flag, working-directory, and environment parameter as a derived literal, none left to inherit a default or to be chosen at runtime (F-3). The two non-blocking findings are each closed by a mechanical, independently-checkable rule rather than a restated instruction (F-4's literal timeouts; F-5's one-file/one-function/whole-file-hash definition).

The one gap this review found — omission of `SetLastError = true` across the P/Invoke surface — is real and should be fixed, but by this review's own application of the verdict criteria it does not affect exact process identity, `CreateProcessW` correctness, command-line semantics, handle ownership, forced-termination exclusion, native exit-code proof, decoy equivalence, exactly-once target semantics, or the admissibility of the PASS-path evidence; it degrades only the diagnostic fidelity of already-FAIL branches.

**Verdict = Approved with Observation.**

This is not a finding that the remediation's design is incomplete in the way `IR-179` found R3 incomplete — every parameter `IR-179` required to be fixed is fixed, as a literal, with a stated derivation, and with the execution agent left no runtime choice among them. It is one narrower, non-blocking gap in the completeness of the P/Invoke error-visibility declarations, which the next amendment (or the executing session's own instrumentation, if the executing session judges §5.6's existing "STOP on undetermined parameter" principle to already cover it) should close.

## 22. Review document and commit

- Path: `tasks/IR-180-organization-independent-review-of-et-114-r4-deterministic-process-creation-and-forced-termination-prohibition-remediation-work-order.md`
- Exactly one file to be committed. No edit to `ET-114-R4`, to `IR-179`, or to any other prior tracked file. No evidence file created, edited, or touched. No process created by this review.

## 23. ET-114-R4 execution authorization

**Authorized next**, subject to `ET-114-R4` §10's own five preconditions being satisfied at execution time (committed Work Order — satisfied by `HEAD`; this review clearing with no blocking condition — satisfied; decoy preflight PASS; canonical EXE identity PASS; instrumentation identity PASS) and to §20's requirement that the executing session have no transcript, memory, or approval continuity with this review, with the `ET-114-R4` authoring session, or with the `ET-114`/`ET-114-R1` execution sessions.

## 24. Release authorization

**Not authorized by this review.** No ZIP, signing, checksum publication, tag, push, GitHub Release, publication, readiness review, or blocker discharge. Unchanged: `IR-175` F-1 open; `RB-4`/`RB-9`/`RB-10`/`RB-11` Standing; `REQ-12214` implemented/release-unverified; `RR-005` not begun; no `v0.3.0` tag.

## 25. Next minimum step

A separately independent execution session may carry out `ET-114-R4` §8–§17 (decoy preflight, then — only if the decoy PASSes — the single supplemental smoke attempt), subject to that session satisfying `ET-114-R4` §10's five preconditions and §20's independence requirements. No new Work Order is required to proceed; F-1 of this review is a recommended amendment, not a precondition to execution.

## 26. Explicitly not performed by this review

No launch of `WAR Pro.exe`. No decoy launch of any kind — no process was created by this review. No smoke test. No build. No mutation of any evidence file. No edit to `ET-114-R4`, `IR-179`, or any other prior governance document. No `stash`/`reset`/`clean`/`restore`. No ZIP. No signing. No tag. No push. No GitHub Release. No publication. No blocker discharge. The only filesystem operations against ET-114 material were read-only: a size/SHA-256 recomputation of the existing canonical EXE, a directory listing of its parent and sibling paths, and text searches over `tasks/ET-114-R4-…-work-order.md`.
