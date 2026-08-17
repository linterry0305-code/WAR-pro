# ET-114-R4 Deterministic Process-Creation Parameterization and Forced-Termination Prohibition Remediation Work Order

| Field | Value |
| --- | --- |
| Date | 2026-08-17 |
| Form | `ET-114-R4` corrective cycle. Remediates the blocking findings of `IR-179` only, and closes the two non-blocking findings `IR-179` directed into the same amendment. No change to Candidate `C`, to the build design, to the packaging scope, to the artifact identity, to the native-handle ownership model, to the decoy exactly-once model, to the attempt boundary, or to the release scope. |
| Trigger | `IR-179` **Rejected** (commit `1ea031d1f013299e3514eefb36bf1e4aa371d5d4`); blocking findings **F-1** (`CreateProcessW` command-line construction entirely unspecified for an image path containing spaces), **F-2** (nothing prohibits forced termination, which can synthesize a full PASS), **F-3** (`STARTUPINFO` sizing, creation flags, working directory, and environment unspecified); non-blocking **F-4** (wait timeout undefined) and **F-5** (shared-routine hash boundary undefined), both of which `IR-179` §24 directs into this same amendment |
| Governance anchor | `1ea031d1f013299e3514eefb36bf1e4aa371d5d4` (`IR-179` review commit; `HEAD` at the time this Work Order was authored) |
| Supersedes | `tasks/ET-114-R3-single-canonical-handle-and-single-shot-decoy-preflight-remediation-work-order.md` (`c6ce5f0a77964b2f26a2e9d6205f79272b4ebfb8`) — superseded **in full and prospectively**, not edited. ET-114-R3 carries no execution authority and never did; it was rejected before execution. |
| Prior chain | `tasks/ET-114-…-work-order.md` (`f6a1f82`) → `IR-174` Approved with Observation (`8315dea`) → `tasks/ET-114-…-execution-record.md` (untracked) → `IR-175` Rejected (`935bacc`) → `tasks/ET-114-R1-…-work-order.md` (`605519a`) → `IR-176` Approved with Observation (`add5a41`) → `tasks/ET-114-R1-…-execution-record.md` (untracked) → `IR-177` Rejected (`cba9d07`) → `tasks/ET-114-R2-…-work-order.md` (`818c715`) → `IR-178` Rejected (`9819b7a`) → `tasks/ET-114-R3-…-work-order.md` (`c6ce5f0`) → `IR-179` Rejected (`1ea031d`) |
| Prior execution objects | `tasks/ET-114-v0.3.0-fresh-candidate-build-execution-record.md`, `tasks/ET-114-R1-…-execution-record.md`, `evidence/et-114/build-20260817-192841/`, `evidence/et-114/smoke-remediation-20260817T122121Z/` — all untracked; **none** is edited, deleted, merged, overwritten, or superseded by this Work Order |
| Candidate `C` | `edc74af770ff8caa6371535fce778b0e0316c37e`, tree `d86e8eaeabb676b0dcf1212db870408255d86ef2` — unchanged; **not re-opened, not rebuilt** |
| Status | **WORK ORDER ESTABLISHED — ORGANIZATION-INDEPENDENT REVIEW REQUIRED BEFORE EXECUTION** |

---

## 1. Why this is `ET-114-R4`

### 1.1 Form derivation (performed fresh, from repository content)

Repository precedent, stated by `ET-109-R1` §1 and restated by `ET-114-R1` §1, `ET-114-R2` §1.1, and `ET-114-R3` §1.1, distinguishes two corrective forms:

- an `-R<n>` suffix where the correction introduces **no new authority model, no new build procedure, and no new artifact**, and only repairs a narrow implementation/specification defect or binds already-reviewed material;
- a fresh sequential `ET-` number where the predecessor review rejected the work for a **substantive design defect requiring a new authority model or a new algorithm**.

`IR-179` rejects ET-114-R3 for neither of the latter reasons, and says so in its own words. `IR-179` §20: *"This is not a rejection of the remediation's design, which this review found correct, minimal, and fully responsive to both of `IR-178`'s blocking findings. It is a rejection of an incompletely specified native-creation surface that R3's own mechanism change created, plus one inherited gap that the same amendment should close. All three are mechanical additions to §5.4, §6, and §19 — no redesign, no reopening of Candidate `C`, no change to §4, §8, §10–§18."*

Every finding this cycle closes is a **parameter specification**, not a mechanism change:

- **F-1** fixes the image-identity and command-line parameters of a `CreateProcessW` call whose mechanism `IR-179` §5 explicitly accepted.
- **F-2** adds a prohibition clause. It removes an execution-session capability; it creates no authority.
- **F-3** fixes four remaining `CreateProcessW` parameters.
- **F-4** replaces a placeholder with a literal derived from repository execution precedent.
- **F-5** defines the byte boundary of a hash the predecessor already required.

No authority model, candidate binding, build procedure, packaging input, or artifact changes in this cycle. The `-R<n>` form is therefore correct, and `-R4` is the correct increment because `-R1`, `-R2`, and `-R3` are occupied by the three immediately preceding corrective cycles in the same `ET-114` chain.

### 1.2 Collision check (performed fresh at authoring time)

- `git ls-files` over the tracked tree: no `ET-114-R4` path, and no `ET-115` path. The highest tracked `ET-` identifier is `ET-114`.
- `git log --all --name-only --pretty=format:` over the entire history: the only `ET-114-R<n>` paths that have ever existed in any commit are `ET-114-R1`, `ET-114-R2`, and `ET-114-R3` work orders. **`R4` returns zero matches anywhere in history.**
- A recursive worktree search for `*ET-114-R4*` returns zero paths, tracked or untracked.
- The convention being extended is "increment `n`". `n = 4` follows `n = 3` by the same rule that produced `n = 3` from `n = 2` and `n = 2` from `n = 1`. This is a one-step extension of an existing convention, not a new convention.
- Taking `ET-115` instead would falsely signal a new design authority, contrary to §1.1 and contrary to `IR-179` §20's own characterization.

### 1.3 Why not a `GOV-` document, and why not an `IR-`

`GOV-` documents in this repository commit execution records and evidence for an already-closed cycle *after the fact*. They do not authorize new pre-execution work. This cycle is pre-execution. The `GOV-` cycle contemplated in §14 and §15 remains a separate, later, independently authorized step.

`IR-` identifiers are reserved for organization-independent reviews. This document is a Work Order, not a review, and this session is the authoring session (§17).

---

## 2. Verified root cause (binding, carried forward unchanged from ET-114-R3 §2)

This Work Order is bound to the root cause as independently reproduced and recorded by `IR-177` §7.2:

> The exit-code capture harness failed to retain a usable **native process handle** across redirected-process execution, while Windows PowerShell's Extended Type System converted the resulting property-access failure into `$null` instead of surfacing a catchable exception.

Supporting facts, re-verified read-only at authoring time against `evidence/et-114/smoke-remediation-20260817T122121Z/attempt-r1.ps1`:

| Fact | Source |
| --- | --- |
| Launch used `Start-Process -PassThru` **with** `-RedirectStandardOutput` / `-RedirectStandardError` | `attempt-r1.ps1` lines 62–63 |
| The **same** `$proc` object served `WaitForExit(20000)`, `HasExited`, and `.ExitCode`; no `Dispose()`, no reassignment | `attempt-r1.ps1` lines 142–159 |
| No native handle (`.Handle` / `.SafeHandle`) was ever cached | `attempt-r1.ps1` — no such access anywhere in the file |
| `.ExitCode` was read inside `try`, produced **no** exception, and yielded literal `$null` | `smoke-result-r1.json` — `exit_code: null`, `exit_code_capture_status: "capture_failed_non_integer"` |
| `.NET Process.ExitCode` itself is **not** defective | `IR-177` §7.2 probes C and E |

**Explicitly rejected characterizations.** The defect is **not**, and must not be described in any successor document as: a `.NET Process.ExitCode` platform anomaly; a PowerShell scheduling or timing race; an unknown environment issue; a property of `WAR Pro`, of the frozen build, of PyInstaller, or of the application's shutdown behaviour; or an independent corroboration across two cycles — the two failures are **one script bug executed twice**.

**Operative consequence, extended by `IR-179`.** ET-114-R3 correctly converted capture into a singular native-handle ownership chain. `IR-179` established the remaining consequence: replacing a managed launcher with a raw `CreateProcessW` moves the burden of specifying *how the process is created* from the platform onto this Work Order. Every parameter the managed launcher used to supply must now be fixed here, in writing, before execution. That is the whole of §5 below.

---

## 3. Existing build-artifact reuse decision

**Reuse authorized. Rebuild prohibited.**

Re-verified fresh, read-only, by this authoring session (no launch, no build, no write, no rebuild):

| Binding | Required value | Verified at authoring |
| --- | --- | --- |
| Candidate `C` commit | `edc74af770ff8caa6371535fce778b0e0316c37e` | ✅ object type `commit`, present |
| Candidate `C` tree | `d86e8eaeabb676b0dcf1212db870408255d86ef2` | ✅ exact match |
| Canonical build evidence identity | `evidence/et-114/build-20260817-192841/` (original; not re-created, not edited) | ✅ present |
| Exact EXE path | `C:\tmp\et114-edc74af-20260817-output\dist\WAR Pro\WAR Pro.exe` | ✅ present on disk |
| Exact EXE size | `2307259` bytes | ✅ `2307259` |
| Exact EXE SHA-256 | `a5e8bc4f80822860c183c032c803ff4223026025bbfa92d043d0effc8bf62dba` | ✅ `A5E8BC4F80822860C183C032C803FF4223026025BBFA92D043D0EFFC8BF62DBA` |

**Prohibited under this Work Order:** any rebuild, re-derivation, re-freeze, re-link, or re-signing of Candidate `C`; any substitution of a different EXE, a copy, a rename, or a hard-link; any edit to `desktop_app.spec` or to packaging hooks; any dependency installation or toolchain alteration; any PyInstaller invocation. A smoke FAIL is **never** grounds to rebuild.

---

## 4. Attempt-boundary definition (carried forward from ET-114-R3 §4, unchanged)

**Rule:** a canonical smoke attempt is consumed at, and only at, the instant a process whose executable image path is exactly the canonical EXE bound by §3 is shown to have been created. Nothing before that instant consumes the attempt, no matter how many times repeated; the instant such a process exists, the attempt is consumed irreversibly, no matter what happens afterward.

**Fail-closed margin resolution (machine-observable, no execution-session judgment):**

1. **`CreateProcessW` returned `TRUE`** for the canonical EXE — attempt **CONSUMED**, at that instant, regardless of anything that happens afterward.
2. **A canonical native process handle to a process of the canonical image path exists** — attempt **CONSUMED**, even if no PID, HWND, or evidence write succeeded.
3. **A PID for a process of the canonical image path exists**, by any means including the `Get-Process`-by-path safety net — attempt **CONSUMED**. That safety net exists to *detect* consumption, never to authorize a relaunch.
4. **The target is observably running** by any check — attempt **CONSUMED**.
5. **No process of the canonical image path can be shown to have been created**, and every check above returns negative — attempt **NOT consumed**; classify as `PREFLIGHT_LAUNCH_FAILURE_NOT_AN_ATTEMPT`, log fully, and STOP.

**Governing principle:** any evidence that a process of the canonical EXE was created consumes the attempt. Instrumentation-layer failure — evidence-write failure, HWND delay, handle-diagnostic failure, script error, host crash — is **never** grounds for a relaunch. Where cases 1–4 and case 5 could both be argued, case 5 is unavailable: the boundary is fail-closed toward consumption.

**Explicitly not an attempt** (carried forward unchanged): script authoring, saving, parse/syntax validation; UTF-8/BOM encoding checks; literal-path and file-existence checks; SHA-256 re-hashing of the canonical EXE; Win32 P/Invoke function-loading and signature-availability checks; evidence-directory writeability checks; pre-existing-residual-process checks; and the single mandatory decoy preflight of §8, whose target is `C:\Windows\System32\cmd.exe` and is therefore not the canonical EXE path, not a copy, not a rename, and not a hard-link of the canonical artifact.

**No reclassification authority.** The executing session applies this rule mechanically and may not reinterpret it. If a case arises that this section genuinely does not cover, the session must STOP and record the ambiguity rather than resolve it.

---

## 5. Canonical native process creation — fully determined parameterization

§5.1–§5.3 and §5.9–§5.11 are carried forward from ET-114-R3 §5 unchanged in substance and remain the accepted model. §5.4 through §5.8 are **new** and constitute the remediation of `IR-179` F-1 and F-3.

**Governing principle of this section, stated once and binding on every clause below:** the execution agent chooses **nothing** about how either process is created. Every argument to `CreateProcessW`, and every field of every structure passed to it, is fixed by this document as a literal or as a deterministic expression over literals fixed by this document. Where this section states a value, that value is mandatory and no equivalent, improvement, or substitution is authorized. If the execution agent finds a parameter it believes this section has not determined, that is a STOP and a new Work Order — not a runtime decision.

### 5.1 The single canonical mechanism (unchanged from R3 §5.1)

**The canonical process handle is `PROCESS_INFORMATION.hProcess` as returned by a successful `CreateProcessW` call. This is the only permitted mechanism. There is no alternative and no fallback.**

- The instrumentation creates the process by `CreateProcessW` (P/Invoke, `Add-Type`-declared) and by no other means.
- `PROCESS_INFORMATION.dwProcessId` from the same call is the **canonical PID**.
- `PROCESS_INFORMATION.hProcess` from the same call is the **canonical exit-code handle**, from the instant `CreateProcessW` returns `TRUE`.

### 5.2 Explicitly prohibited as the canonical handle (unchanged from R3 §5.2)

The following may **not** be used to obtain, replace, substitute for, or salvage the canonical handle, and no evidence produced from them may satisfy any acceptance criterion:

- `System.Diagnostics.Process.Handle` and `.SafeHandle`;
- `System.Diagnostics.Process.Start` / `Start-Process` for the canonical or decoy launch;
- `OpenProcess` against a PID;
- `DuplicateHandle` of any of the above;
- any second, replacement, or substitute handle acquired after the canonical handle has become invalid.

If the canonical handle is lost, invalidated, or closed at any point before §6 completes, the outcome is **FAIL**. Acquiring a replacement handle to salvage the run is prohibited. §4 independently governs whether the attempt was already consumed.

### 5.3 Non-canonical handles created by the same call (carried forward from R3 §5.3, with the F-6 asymmetry closed)

`CreateProcessW` also returns `PROCESS_INFORMATION.hThread`, and the redirection design of §5.7 creates inheritable file handles. These are **explicitly not canonical**, must be recorded as such in evidence, and are governed as follows:

- `hThread` is closed by `CloseHandle` immediately after `CreateProcessW` returns `TRUE`, and is never used for anything.
- The parent's copies of the three inheritable stdio file handles are closed by `CloseHandle` immediately after `CreateProcessW` **returns**, on **both** the `TRUE` and the `FALSE` return path. Closing them on the `TRUE` path is required so the redirection files are readable after termination; closing them on the `FALSE` path closes the leak `IR-179` F-6 recorded. The close result for each of the three handles is recorded in evidence in both cases.
- Closing either of these is **not** a violation of §5.11. The canonical handle variable is distinct, separately named, and untouched by these operations.

### 5.4 Image identity — `lpApplicationName` (remediates IR-179 F-1)

**`lpApplicationName` is non-`NULL` for both invocations and carries the exact full canonical image path. Passing `NULL` in `lpApplicationName` is prohibited.**

| Invocation | `lpApplicationName` (exact literal, unquoted, no trailing or leading whitespace) |
| --- | --- |
| Decoy (§8) | `C:\Windows\System32\cmd.exe` |
| Target (§10) | `C:\tmp\et114-edc74af-20260817-output\dist\WAR Pro\WAR Pro.exe` |

- The target literal is byte-identical to the path bound by §3 and by §12 item 1, and is the path whose size (`2307259`) and SHA-256 (`a5e8bc4f…62dba`) are re-verified immediately before launch under §10 item 4.
- **This is the primary image-identity defence.** When `lpApplicationName` is non-`NULL`, `CreateProcessW` uses it verbatim as the image to execute and performs **no** whitespace-prefix parsing of `lpCommandLine` to select the image. The prefix-hijack failure mode `IR-179` F-1 identified — `…\dist\WAR.exe`, then `…\dist\WAR Pro\WAR.exe`, then the intended path — is structurally unreachable, not merely unlikely.
- The path is absolute, drive-qualified, and contains no relative component, no environment-variable reference, no `~`, no short (8.3) form, no forward slashes, and no wildcard. It is passed to the API exactly as written above.
- **No executable search of any kind is permitted or relied upon.** `PATH` resolution, `PATHEXT` extension appending, current-directory search, `App Paths` registry resolution, and `%ComSpec%` expansion are all irrelevant to this design and must not be introduced. The absence of a `WAR*.exe` anywhere on a search path is **not** a control this Work Order relies on; correctness follows from `lpApplicationName` alone.
- **No shell may be interposed for the target.** `cmd.exe /c`, `cmd.exe /k`, `powershell.exe -Command`, `pwsh -Command`, `ShellExecute`, `ShellExecuteEx`, `Start-Process -UseShellExecute`, `.lnk` shortcuts, batch wrappers, and `conhost.exe` wrappers are each prohibited as a launcher for either invocation. No committed design document states any unavoidable reason for a shell, and none is authorized here.
- The decoy's use of `cmd.exe` is **not** a shell wrapper and must not be confused with one: `cmd.exe` is the decoy's own canonical image, launched directly by `lpApplicationName` on the same terms as any other image, and it launches nothing else. Per §4 the decoy invocation is explicitly not an attempt.

### 5.5 Command line — `lpCommandLine` contents (remediates IR-179 F-1)

**`lpCommandLine` is non-`NULL` for both invocations, and its exact contents are fixed here.**

| Invocation | `lpCommandLine` (exact literal contents, character for character, no trailing whitespace, no trailing NUL written by the instrumentation) | Argument count after `argv[0]` |
| --- | --- | --- |
| Decoy (§8) | `"C:\Windows\System32\cmd.exe" /c exit 7` | 3 |
| Target (§10) | `"C:\tmp\et114-edc74af-20260817-output\dist\WAR Pro\WAR Pro.exe"` | **0** |

Quoting and construction rules, binding:

1. **`argv[0]` is always the full canonical image path enclosed in a leading and a trailing ASCII double-quote (`U+0022`).** This applies to both invocations, including the decoy, whose path contains no space — uniformity is required so the decoy rehearses the target's exact construction path, which `IR-179` F-1 identified as the reason the R3 decoy could not rehearse the defect.
2. The quoted `argv[0]` is followed by **exactly one** ASCII space (`U+0020`) before the first argument, if and only if there is at least one argument.
3. **The target has no arguments.** Its `lpCommandLine` therefore consists of the quoted `argv[0]` and nothing else: no trailing space, no trailing separator, no switch, no diagnostic flag, no evidence path, no log path, no environment-derived token, and no argument introduced for any instrumentation convenience. This is independently correct against the target's own design: `desktop_app/__main__.py` states that the entry point *"parses no argument"*, and no `argparse` or `sys.argv` consumer exists on the frozen entry path. Introducing any unrelated argument is prohibited and is a governance violation.
4. The decoy's three arguments are `/c`, `exit`, and `7`, in that order, each separated by exactly one ASCII space, none quoted, matching `ET-114-R3` §8.3 unchanged.
5. No character outside the literals above may appear in either command line: no embedded NUL, no CR, no LF, no tab, no non-breaking space, no doubled space, no escaped quote, no caret, and no percent-delimited token. The literals contain no character requiring Windows escaping beyond the `argv[0]` quotes specified in rule 1.
6. Neither command line may be built by string interpolation over a runtime-discovered path, by `Join-Path`, by `Resolve-Path`, by `[System.IO.Path]` composition, or by any other derivation. Each is a single literal string constant in the instrumentation source, and the instrumentation asserts, before invocation, that its constructed `lpCommandLine` is exactly equal (ordinal, case-sensitive, `-ceq`) to the literal recorded in evidence under §5.8.

### 5.6 Command-line buffer representation — mutable Unicode buffer (remediates IR-179 F-1)

`CreateProcessW` documents `lpCommandLine` as an **in/out** parameter: the API may write into the buffer it is given. Passing an immutable string is a contract violation and, in a .NET P/Invoke context, passes a pointer into memory the runtime treats as immutable and may intern and share.

**Binding requirements:**

1. The P/Invoke declaration for `CreateProcessW` must declare `lpCommandLine` as `System.Text.StringBuilder`. **Declaring it as `string`, as `String`, as `[MarshalAs(UnmanagedType.LPWStr)] string`, or as any other immutable representation is prohibited.**
2. The `StringBuilder` must be constructed from the §5.5 literal with an explicit capacity of **at least the literal's length plus one** (`new StringBuilder(commandLine, commandLine.Length + 1)`), so the buffer the marshaller allocates can hold the string and its terminating NUL and can absorb an in-place write by the API.
3. The `StringBuilder` instance must be held in a **named local variable that remains live across the `CreateProcessW` call** and must not be reassigned, cleared, or allowed to go out of scope before the call returns. Its lifetime requirement ends when `CreateProcessW` returns; the canonical handle's separate and longer retention window is governed by §5.11.
4. `Add-Type`-declared entry points must specify `CharSet = CharSet.Unicode` and must bind the `W` entry point (`CreateProcessW`) explicitly. Binding `CreateProcessA`, or relying on `CharSet.Auto` to select the entry point, is prohibited.
5. **Equivalent correct alternatives are not authorized.** A pinned `char[]`, an explicitly allocated `IntPtr` buffer from `Marshal.StringToHGlobalUni`, and a `SafeBuffer` are each a technically valid Win32-compatible mutable buffer, and each is nevertheless **prohibited here**, because leaving a menu open reintroduces exactly the execution-time semantic choice `IR-179` F-1 rejected. `StringBuilder` is the single authorized representation.
6. If `lpCommandLine` requires a distinct declaration or marshalling attribute for it to compile or execute in the host's Windows PowerShell 5.1 / `Add-Type` environment, that is a STOP with a full record, not a runtime substitution.

### 5.7 `STARTUPINFO` structure (remediates IR-179 F-3)

**The structure variant is `STARTUPINFO`. `STARTUPINFOEX` is prohibited.**

- `STARTUPINFOEX` and `PROC_THREAD_ATTRIBUTE_LIST` are **not** authorized by this Work Order. `IR-179` F-6 recorded the handle-inheritance breadth of the plain-`STARTUPINFO` design as an **Observation** with no PASS-affecting failure mode, and did not require its remediation. The execution agent is explicitly **prohibited** from upgrading to `STARTUPINFOEX`, from calling `InitializeProcThreadAttributeList` or `UpdateProcThreadAttributeList`, from setting `EXTENDED_STARTUPINFO_PRESENT`, or from introducing a `PROC_THREAD_ATTRIBUTE_HANDLE_LIST`. Doing so would be a new, unreviewed creation model adopted at execution time. See §5.10 for the standing limitation this accepts.

**Field-by-field specification. Every field is named; no field is left to the execution agent.**

| Field | Required value |
| --- | --- |
| `cb` | `Marshal.SizeOf(typeof(STARTUPINFO))` for the declared managed structure, assigned **before** the `CreateProcessW` call. Recorded in evidence as an integer. A hard-coded byte count is prohibited. |
| `lpReserved` | `IntPtr.Zero` |
| `lpDesktop` | `null` |
| `lpTitle` | `null` |
| `dwX`, `dwY`, `dwXSize`, `dwYSize`, `dwXCountChars`, `dwYCountChars`, `dwFillAttribute` | `0` |
| `dwFlags` | exactly `0x00000100` (`STARTF_USESTDHANDLES`) and **no other bit**. `STARTF_USESHOWWINDOW` is **not** set, so `wShowWindow` is ignored and the target's window is created with its own default show state — required so §12 items 8–10 (HWND, HWND↔PID, exact title `WAR Pro`) remain reachable. |
| `wShowWindow` | `0` (ignored, per `dwFlags`) |
| `cbReserved2` | `0` |
| `lpReserved2` | `IntPtr.Zero` |
| `hStdInput` | the inheritable handle on the null device opened per §5.7.1 |
| `hStdOutput` | the inheritable stdout file handle opened per §5.7.1 |
| `hStdError` | the inheritable stderr file handle opened per §5.7.1 |

The structure instance must be **zero-initialized in full before any field is assigned** (a fresh value-type instance, or an explicit zeroing), so that no uninitialized field can influence creation behaviour. The instrumentation records, in evidence, that this zero-initialization occurred and the final value of `cb` and `dwFlags`.

#### 5.7.1 Redirection (carried forward from ET-114-R3 §5.4, unchanged in substance)

- stdout and stderr are redirected to **files** (not anonymous pipes), created by `CreateFileW` with a `SECURITY_ATTRIBUTES` structure whose `nLength` is set to the structure's exact size, whose `lpSecurityDescriptor` is `IntPtr.Zero`, and whose `bInheritHandle` is `TRUE`.
- `hStdInput` is a handle on the null device (`NUL`) opened by `CreateFileW` with the same `SECURITY_ATTRIBUTES`.
- `CreateProcessW` is called with `bInheritHandles = TRUE`.
- File-based redirection is mandated rather than pipe-based specifically to eliminate the full-pipe-buffer deadlock hazard, which would otherwise present as a `WAIT_TIMEOUT` on the sole non-repeatable attempt for a purely instrumentation-side reason.
- Failure of any `CreateFileW` call, or of the `SECURITY_ATTRIBUTES` / `STARTUPINFO` setup, occurs **before** `CreateProcessW` and is therefore pre-boundary under §4; it is a terminal STOP with the attempt unconsumed, recorded with `Marshal.GetLastWin32Error()`.

### 5.8 Remaining `CreateProcessW` arguments (remediates IR-179 F-3)

The full argument list is fixed as follows for **both** invocations, with only the two rows marked *per-invocation* differing:

| Argument | Required value |
| --- | --- |
| `lpApplicationName` | *per-invocation*, per §5.4 |
| `lpCommandLine` | *per-invocation*, per §5.5, in the `StringBuilder` of §5.6 |
| `lpProcessAttributes` | `IntPtr.Zero` |
| `lpThreadAttributes` | `IntPtr.Zero` |
| `bInheritHandles` | `TRUE` |
| `dwCreationFlags` | **literal `0`** |
| `lpEnvironment` | `IntPtr.Zero` (`NULL`) — **parent environment inherited** |
| `lpCurrentDirectory` | **literal `C:\tmp`** |
| `lpStartupInfo` | reference to the `STARTUPINFO` of §5.7 |
| `lpProcessInformation` | reference to the `PROCESS_INFORMATION` of §5.9 |

**`dwCreationFlags = 0` — derivation.** Zero is the correct literal, not a default left unexamined:

- The target is built with `console = False` in `desktop_app.spec` (windowed subsystem, verified read-only at authoring). It allocates no console, so `CREATE_NO_WINDOW`, `CREATE_NEW_CONSOLE`, and `DETACHED_PROCESS` would each either be inert or would perturb the creation of a process whose window behaviour is the very thing §12 items 8–11 must observe. None is set.
- `CREATE_UNICODE_ENVIRONMENT` is meaningful only when `lpEnvironment` is non-`NULL`. Because `lpEnvironment` is `IntPtr.Zero`, setting it would be meaningless at best. **It is not set.** `IR-179` F-3 raised the question; this is the answer.
- `CREATE_SUSPENDED` is not set: the design closes `hThread` immediately (§5.3) and has no resume step.
- `CREATE_NEW_PROCESS_GROUP` is not set. It exists to enable console-control signalling, which §13 prohibits as a termination path.
- Zero also matches the creation flags used by the managed launcher in both prior smokes (`Start-Process` with redirection and an explicit working directory, no console or window switches), so the target is created under the same flag conditions under which its window, its title, and its clean `WM_CLOSE` shutdown were actually observed in `evidence/et-114/build-20260817-192841/run-smoke.ps1` and `evidence/et-114/smoke-remediation-20260817T122121Z/attempt-r1.ps1`. **The R4 change is to exit-code capture, not to launch conditions.**

**`lpCurrentDirectory = C:\tmp` — derivation.** This literal is derived from repository execution precedent, not chosen for convenience:

- Both prior smoke scripts set an explicit working directory, and both set the **same** literal: `run-smoke.ps1` line 5 and `attempt-r1.ps1` line 9 each declare `$neutralCwd = 'C:\tmp'` and pass it as `-WorkingDirectory`. Every window, title, HWND↔PID binding, and clean `WM_CLOSE` exit this chain has ever observed was observed with the process's current directory set to exactly this value.
- It is verified compatible with the bundle's relative-path behaviour. `desktop_app/resource_locator.py` resolves the four required `config/*.yaml` resources against `sys._MEIPASS`, then the executable's directory, then that directory's `_internal` subdirectory, and states in its own module documentation that *"the process's current working directory is never consulted"* — `Path.cwd()` appears nowhere in it. The one-dir frozen layout therefore resolves its resources identically under any current directory, and `C:\tmp` cannot alter resource resolution.
- Because cwd is provably not consulted by the bundle, the choice is decided on evidential continuity instead, and continuity favours the literal under which the R1 baseline behaviour was established. `IR-179` F-3 offered `…\dist\WAR Pro\` as *"the natural choice"* for a one-dir target; that is an observation, not a directive, and its own stated failure mode is that an unspecified cwd *"can alter the application's resource resolution relative to the R1 baseline."* Adopting `C:\tmp` satisfies F-3's actual requirement — an explicit literal — while holding the R1 baseline fixed. Adopting the `dist` directory instead would satisfy the letter of the suggestion while introducing the exact variable F-3 is concerned with.
- The value is never `NULL`, never inherited, never the execution session's cwd, never the repository root, and never derived at runtime. It is a literal string constant, asserted equal to `C:\tmp` before invocation and recorded in evidence.
- The same literal applies to the decoy, so the decoy rehearses the target's cwd handling exactly.

**`lpEnvironment = IntPtr.Zero` — derivation.** The parent environment is inherited. No custom environment block is constructed, and constructing one is prohibited: no committed document in this chain establishes any environment-identity requirement for the frozen target, and inventing one here would create a new authority this Work Order has no basis to create. Both prior smokes inherited the environment through the managed launcher, so inheritance is also the continuity-preserving choice. The evidence record must state the policy explicitly as `lpEnvironment = NULL (parent environment inherited)` — an unstated policy is a defect even when the behaviour is the default.

**Evidence binding of the creation call.** Before either `CreateProcessW` invocation, the instrumentation must serialize and persist, as literal strings and integers: `lpApplicationName`; `lpCommandLine`; the SHA-256 of the UTF-16LE bytes of `lpCommandLine`; the declared buffer representation (`StringBuilder`) and its constructed capacity; `bInheritHandles`; `dwCreationFlags`; the environment policy string; `lpCurrentDirectory`; `STARTUPINFO.cb`; `STARTUPINFO.dwFlags`; and the inheritance policy of §5.10. The instrumentation then asserts each constructed value equals the persisted literal before invoking the API. A mismatch is a pre-boundary terminal STOP.

### 5.9 `PROCESS_INFORMATION` structure

| Field | Governance |
| --- | --- |
| `hProcess` | **the sole canonical exit-code handle** (§5.1). Recorded, retained per §5.11, closed only per §5.11 step 6. |
| `hThread` | non-canonical; closed immediately per §5.3; never used. |
| `dwProcessId` | the **canonical PID** (§5.1). Recorded. |
| `dwThreadId` | recorded for completeness; used for nothing; no acceptance criterion depends on it. |

The structure is zero-initialized before the call. Its layout is the standard `IntPtr, IntPtr, uint, uint` sequence. **No other source of any of these four values is permitted**, and the model of ET-114-R3 §5.1 — `PROCESS_INFORMATION.hProcess` as sole canonical exit-code handle — is preserved unchanged and is not reopened.

### 5.10 Handle inheritance policy (F-6 concretized; the R3 redirection design preserved)

- Exactly **three** handles are created by this instrumentation with `SECURITY_ATTRIBUTES.bInheritHandle = TRUE`: the stdout file handle, the stderr file handle, and the null-device stdin handle of §5.7.1. These are the only handles the instrumentation intentionally makes inheritable, and each is assigned to its corresponding `STARTUPINFO` std-handle field.
- The instrumentation must **not** create any other handle with `bInheritHandle = TRUE`, must **not** call `SetHandleInformation` to add `HANDLE_FLAG_INHERIT` to any handle, and must record affirmatively in evidence that neither was done.
- The inherit flags of all three handles are established at `CreateFileW` time — before the call, deterministically — and are not modified afterwards.
- Parent-side redirection handles are closed at the deterministic point fixed by §5.3: immediately after `CreateProcessW` returns, on both the `TRUE` and the `FALSE` path, with each close result recorded.
- **Standing limitation, documented and accepted.** Because `bInheritHandles = TRUE` inherits every handle in the host process that is already marked inheritable — not only the three named — an unrelated inheritable handle held by the Windows PowerShell 5.1 host could in principle pass to the child. Restricting the inherited set requires `STARTUPINFOEX` with `PROC_THREAD_ATTRIBUTE_HANDLE_LIST`, which §5.7 prohibits for want of authority. `IR-179` F-6 assessed this as an Observation with no PASS-affecting failure mode, because the parent closes its redirection copies immediately and reads the files only after `WAIT_OBJECT_0`. **This Work Order carries that limitation forward unchanged, discloses it to the successor reviewer, and does not remediate it.** It adds no new fail-open.

### 5.11 Handle ↔ PID binding and retention window (carried forward from ET-114-R3 §5.5 and §5.6, unchanged)

`GetProcessId(hProcess)` must be called on the canonical handle and must equal `PROCESS_INFORMATION.dwProcessId`. The call, both values, and the exact-equality result are recorded acceptance criteria. A mismatch, or a `GetProcessId` failure (return `0`, with `Marshal.GetLastWin32Error()` recorded), is **FAIL**. Re-acquiring a different handle after a mismatch is prohibited (§5.2).

The canonical handle must remain valid, held in a single named script-scope variable that is never reassigned, from the instant `CreateProcessW` returns `TRUE` through **all** of, in order:

1. handle-validity and `GetProcessId`↔PID binding checks;
2. HWND discovery, HWND↔PID binding, and window-title validation (target attempt only);
3. `WM_CLOSE` post;
4. `WaitForSingleObject` on the canonical handle;
5. `GetExitCodeProcess` on the canonical handle;
6. persistence of the literal exit code and of every mandatory evidence field in §16.

Before step 6 completes, the instrumentation must not: call `CloseHandle` on the canonical handle; dispose or release any object that owns it; reassign or overwrite the variable holding it; allow it to be collected; reopen a substitute handle; or acquire a replacement handle to salvage a failure. `CloseHandle` on the canonical handle occurs **only** after step 6 has completed, and its result is recorded.

If evidence persistence at step 6 itself fails, the outcome is **FAIL** under §7, and the canonical handle is simply not closed — it is released when the host process exits. Leaking it is harmless and is preferable to closing it early; closing it in a cleanup path in order to "tidy up" is prohibited, since it would break the one invariant §5.11 exists to guarantee. This resolves the disposition `IR-179` F-6 noted as undefined.

**Any premature loss of the canonical handle is FAIL.** It is not a retry condition. It does not authorize a second target launch.

### 5.12 Acquisition failure is terminal (unchanged from R3 §5.7)

If `CreateProcessW` returns `FALSE`, or returns `TRUE` with an invalid `hProcess` (null or `INVALID_HANDLE_VALUE`), the outcome is **FAIL**, recorded with `Marshal.GetLastWin32Error()`. It is not a retry condition. §4 governs attempt consumption; a `FALSE` return with every §4 check negative is case 5 (not consumed), while any positive §4 check is consumption.

---

## 6. Native exit-code capture requirement (mandatory)

The canonical exit code is obtained through the canonical handle of §5, by the following sequence, with every step's result validated and persisted:

1. **Native wait** — `WaitForSingleObject(hProcess, 20000)` on the canonical handle.
2. **Wait-result validation** — the returned value is recorded as an explicit integer. `WAIT_OBJECT_0` (`0x00000000`) is the **only** value that satisfies termination. `WAIT_TIMEOUT` (`0x00000102`) is **FAIL**. `WAIT_ABANDONED` (`0x00000080`) is **FAIL**. `WAIT_FAILED` (`0xFFFFFFFF`) is **FAIL**, with `Marshal.GetLastWin32Error()` recorded.
3. **Native retrieval** — `GetExitCodeProcess(hProcess, out uint exitCode)` on the same canonical handle.
4. **API return-value validation** — the `BOOL` return is recorded. `FALSE` is **FAIL**, with `Marshal.GetLastWin32Error()` recorded. `TRUE` is a prerequisite for, and never a substitute for, the value check.
5. **Value persistence** — the `out uint` is captured into a durable variable and persisted to the evidence JSON as a **literal integer**, together with its recorded runtime type.
6. **`STILL_ACTIVE` guard** — a retrieved value of `259` is inadmissible after a signaled wait and is **FAIL**.

### 6.1 Literal wait timeout (remediates IR-179 F-4)

**The wait timeout is the literal `20000` milliseconds (20 seconds) for both the decoy invocation and the target attempt.** The placeholder `<bounded timeout>` is removed and must not reappear in any successor instrumentation or document.

**Derivation, from repository execution precedent:**

- `evidence/et-114/build-20260817-192841/run-smoke.ps1` line 69 waits `WaitForExit(20000)`. This is the original ET-114 smoke.
- `evidence/et-114/smoke-remediation-20260817T122121Z/attempt-r1.ps1` line 142 waits `WaitForExit(20000)`. This is the ET-114-R1 smoke.
- `tasks/ET-114-R1-…-execution-record.md` line 93 records the outcome under that bound: *"Exited within timeout (20s) — **true**"*, and `IR-176` §7 independently records the observed `WM_CLOSE`-to-exit interval as roughly **56 milliseconds**.

Every prior invocation in this chain used exactly this bound, and the only measurement the chain has produced puts the actual shutdown three orders of magnitude inside it. `20000` is therefore the value with repository precedent **and** with demonstrated headroom; it is adopted for continuity with the baseline rather than re-derived from first principles. No other value is authorized, and the execution session may not adjust it.

### 6.2 Literal HWND-discovery deadline

`ET-114-R3` left the window-discovery bound as undeclared as it left the wait bound, and window discovery gates `WM_CLOSE`, which gates the wait. Closing F-4 while leaving its immediate upstream open would leave the same class of execution-time discretion one step earlier in the same chain, so the same remediation form is applied: **the HWND-discovery deadline is the literal `30000` milliseconds (30 seconds), with a polling interval of `300` milliseconds.**

Derived from the same two precedent scripts, which each declare `(Get-Date).AddSeconds(30)` with `Start-Sleep -Milliseconds 300` (`run-smoke.ps1` lines 36–46; `attempt-r1.ps1` lines 106–116). This addition is recorded honestly as **not required by any `IR-179` finding**; it is the same mechanical fix applied to the same defect class, and a successor reviewer should evaluate it on that basis.

Expiry of the HWND-discovery deadline without an HWND is **FAIL** under §12 item 8. It is not a retry condition, it does not authorize a relaunch, and per §13 it does not authorize forced termination.

**Discovery must not create a managed `Process` object.** §5.2 prohibits one, so `MainWindowHandle` — the mechanism both precedent scripts used — is unavailable. HWND discovery must proceed by native window enumeration bound to the canonical PID, and the discovered HWND must satisfy §12 item 9 (`GetWindowThreadProcessId` bound PID == canonical PID) and §12 item 10 (case-sensitive exact title `WAR Pro`) before `WM_CLOSE` is posted.

### 6.3 PASS conjunction

**PASS requires, literally and conjunctively:**

- `WaitForSingleObject(...) == WAIT_OBJECT_0`, **and**
- `GetExitCodeProcess(...)` returned `BOOL` `TRUE`, **and**
- the persisted `exit_code` is a **literal integer** equal to the expected literal for that invocation (`0` for the target attempt; `7` for the decoy), **and**
- for the target attempt, the termination was reached by `WM_CLOSE` alone and no forced-termination API was invoked at any point in the cycle (§13).

**Prohibited substitutions.** `exit_code == 0` may not be inferred from process absence, `HasExited`, empty stdout/stderr, Windows Event Log silence, `WM_CLOSE`-to-exit timing, residual-process checks, or any other circumstantial signal. Those remain permissible corroborating checks; none may substitute for the literal native value.

**`.NET Process.ExitCode` is diagnostic only.** Under §5.2 no managed `Process` object is created for either invocation, so no managed exit code exists. If any managed value is nonetheless recorded by some incidental path, it is `exit_code_managed_diagnostic`, is non-authoritative, and a disagreement with the native value is recorded as a finding.

---

## 7. Error visibility requirement (carried forward from ET-114-R3 §7, unchanged)

- The canonical path derives success and failure **exclusively** from explicit, directly inspectable values: native `BOOL` returns, wait-result integers, `Marshal.GetLastWin32Error()`, handle-validity checks, and explicit integer type/range tests.
- `try/catch` may be present as an additional safety net but may **never** be the sole detector of any failure on the canonical path. It is recorded as governing fact that **PowerShell property-getter exceptions are not reliably catchable by `try/catch`** (`IR-177` §7.2 probe D), so absence of a caught exception must never be read as success.
- Each of the following is an unconditional **FAIL**, recorded with its own distinct status string, never substituted, defaulted, coerced, or retried: `CreateProcessW` returning `FALSE`; a null or `INVALID_HANDLE_VALUE` `hProcess`; `GetProcessId` failure or PID mismatch; premature loss of the canonical handle; a constructed-vs-recorded creation-parameter mismatch under §5.8; `WaitForSingleObject` returning anything other than `WAIT_OBJECT_0`; `GetExitCodeProcess` returning `FALSE`; a retrieved value that is `$null`, non-integer, or otherwise malformed; a retrieved value of `259`; any invocation of a forced-termination API (§13); failure of any mandatory evidence write.
- **No defaulting.** No code path may initialize the persisted exit code to `0`, or to any integer, before retrieval. The persisted field begins as an explicit not-captured sentinel and is assigned only from a validated retrieval. A `0` that could have originated from initialization rather than retrieval is inadmissible.

---

## 8. Mandatory decoy preflight — exactly one invocation (carried forward from ET-114-R3 §8, unchanged)

`IR-179` §4 found `IR-178` F-A fully closed by ET-114-R3 §8 and raised no finding against it. **That model is preserved in full and is not reopened. No retry classification of any kind is reintroduced.**

### 8.1 The exactly-one rule

**Exactly one canonical decoy preflight invocation is authorized per execution session. There is no rerun, no retry, no second invocation, and no allowance of any kind.**

- The words "transient environment noise" carry no meaning under this Work Order and may not be used to justify anything.
- No failure of the decoy preflight is retriable. There is no retriable/terminal classification table, because there is no retriable category.
- The execution session has **no** authority to classify, diagnose, excuse, or absorb a decoy failure.

### 8.2 No circumvention of the exactly-one rule

The following are prohibited and each constitutes a governance violation requiring a STOP and a full record:

- a "test," "trial," "warm-up," "preliminary," "smoke," or "dry-run" decoy invocation of any kind, before or after the canonical decoy preflight;
- a second decoy against a different benign binary, different arguments, or a different expected value;
- invoking the shared implementation of §11 against any target other than the one canonical decoy and the one canonical target attempt;
- restarting the execution session in order to obtain a fresh "first" decoy invocation after a decoy failure. A failed decoy preflight terminates the authorization of this Work Order; a further attempt requires a new Work Order and its own independent review.

Static, non-launching validation of the instrumentation (§9) is not a decoy invocation and is not restricted by this section.

### 8.3 Decoy identity and expected value

- Decoy image: `lpApplicationName` = `C:\Windows\System32\cmd.exe`; `lpCommandLine` = `"C:\Windows\System32\cmd.exe" /c exit 7`, per §5.4 and §5.5.
- Expected exit code: the known non-zero literal **`7`**. Chosen because a decoy exiting `0` cannot distinguish a working capture path from an instrumentation bug that defaults, initializes, or coerces the result to `0`.
- The decoy must **not** be `WAR Pro.exe`, must **not** be the canonical EXE path, and must **not** be a copy, rename, or hard-link of the canonical artifact. Per §4 the decoy invocation is explicitly not an attempt.
- The decoy runs under the **identical** creation parameterization of §5.4–§5.8: same quoted-`argv[0]` construction rule, same `StringBuilder` buffer representation, same `STARTUPINFO` variant and `cb` derivation, same `dwFlags`, same `dwCreationFlags = 0`, same `lpEnvironment = NULL`, same `lpCurrentDirectory = C:\tmp`, same `bInheritHandles = TRUE` and file-based redirection, same literal `20000` ms wait. `IR-179` F-1 observed that the R3 decoy could not rehearse the target's command-line construction because `cmd.exe` contains no space; the quoted-`argv[0]` rule of §5.5 rule 1 is uniform precisely so that the construction path itself — including the quoting — is exercised end to end before the target is reached. Window-specific actions remain the sole disabled step (§11).

### 8.4 Required proof

The decoy preflight must exercise the shared implementation of §11 in full and persist, per §16:

1. decoy created by `CreateProcessW` under the full §5.4–§5.8 parameterization, with every creation parameter recorded before invocation;
2. canonical handle acquired as `PROCESS_INFORMATION.hProcess`, declared canonical, with acquisition timestamp;
3. `GetProcessId(hProcess)` ↔ `dwProcessId` exact-equality result;
4. `WaitForSingleObject` result at the literal `20000` ms bound, recorded explicitly;
5. `GetExitCodeProcess` `BOOL` return, recorded explicitly;
6. actual exit code retrieved, persisted as a literal integer with its recorded runtime type;
7. `actual == 7` by exact literal integer comparison;
8. an affirmative assertion that no forced-termination API was invoked against the decoy (§13);
9. evidence persistence completed successfully;
10. the preflight script's path and SHA-256, and the shared-routine file's path and whole-file SHA-256 (§11.1), recorded before execution.

### 8.5 Preflight failure is a terminal STOP before any WAR Pro launch

If **any** of the following occurs, the executing session must **STOP BEFORE ANY LAUNCH OF `WAR Pro.exe`**:

- any §5.8 constructed-vs-recorded creation-parameter mismatch;
- `CreateProcessW` for the decoy fails;
- the canonical handle is not acquired, or is acquired invalid;
- `dwProcessId` is not obtained;
- `GetProcessId` fails or mismatches;
- `WaitForSingleObject` returns anything other than `WAIT_OBJECT_0`;
- `GetExitCodeProcess` returns `FALSE`;
- the actual exit code is missing, `$null`, or not an integer;
- the actual exit code is an integer but `!= 7`;
- any mandatory decoy evidence write fails.

On any of these the session must not: rerun the decoy; edit any script; retry; classify the failure as environmental; proceed to `WAR Pro.exe`. The canonical EXE must not be launched. The attempt remains unconsumed. All preflight evidence, including the failure, must be preserved. The session records the defect and stops; a corrected instrumentation requires a new Work Order and its own independent review.

---

## 9. Authoring-time validation vs. execution-time invocation (carried forward from ET-114-R3 §9, unchanged)

**Permitted at authoring / review time (non-launching, unrestricted):** parsing and syntax validation; linting; SHA-256 hashing of scripts; source inspection and reading; `Add-Type` signature and API-availability inspection that does not create a process; file-existence and path checks; evidence-directory writeability checks.

**Prohibited at authoring / review time:** creating any process by any means, including the decoy, including `cmd.exe`, including `WAR Pro.exe`.

**Permitted at execution time:** exactly one decoy preflight invocation (§8) and, if and only if every precondition of §10 is satisfied, exactly one `WAR Pro.exe` attempt (§10).

Instrumentation authoring, debugging, and iteration must be **complete before the execution session begins**. The execution session may run only the fixed, already-reviewed preflight and attempt scripts and the shared-routine file, whose paths and SHA-256 values are recorded before anything is executed. Live editing of instrumentation during the execution session is prohibited; if the reviewed instrumentation is found defective during execution, the session STOPs and records the defect.

---

## 10. Supplemental smoke authorization — exactly one attempt (carried forward from ET-114-R3 §10, unchanged)

Exactly **one** new supplemental WAR Pro frozen-smoke attempt is authorized under this Work Order, bounded by §4, and only after **all five** of the following preconditions are satisfied and recorded:

1. **Committed Work Order** — this Work Order exists as a committed Git object.
2. **Independent review approval** — a fresh organization-independent review of this Work Order (§17) has returned `Approved` or `Approved with Observation` with no blocking condition.
3. **Decoy preflight PASS** — §8 satisfied in full on its single authorized invocation, with `actual == 7` by exact literal integer comparison.
4. **Canonical EXE identity PASS** — the EXE's SHA-256 recomputed fresh, read-only, immediately before launch, equal to `a5e8bc4f80822860c183c032c803ff4223026025bbfa92d043d0effc8bf62dba`, at size `2307259`, at exactly the path in §3 and §5.4. **Any mismatch: STOP — NO SMOKE.** Do not rebuild. Do not substitute. Preserve the mismatch evidence and seek a new Work Order.
5. **Instrumentation identity PASS** — the preflight script, the attempt script, and the shared-routine file (§11.1) have their paths and SHA-256 values recorded before execution and unchanged at launch time.

Once the attempt is consumed per §4:

- **no retry**, regardless of outcome;
- **no second launch** of the canonical EXE under any pretext;
- **no script edit followed by re-run**;
- **no rebuild**;
- **no artifact substitution**;
- the failure, if any, **must be preserved and recorded**, never concealed, coerced, or re-characterized.

Any failure strictly **before** the boundary is a preflight failure governed by §8.5 and does not consume the attempt. Any failure **at or after** the boundary is final for this authorization — including evidence-write failure, HWND delay, handle-diagnostic failure, and instrumentation error. The executing session has no authority to reclassify an event's position relative to the boundary beyond mechanically applying §4.

---

## 11. Shared implementation requirement — one capture path, parameters only

The decoy and the WAR Pro target must be driven by **one single implementation**. Writing a second exit-code capture path for either is prohibited.

A single function must implement, once: process creation under the full §5.4–§5.8 parameterization; redirection setup and non-canonical handle disposal (§5.3, §5.7.1); canonical handle acquisition and canonicity declaration (§5.1); handle retention logic (§5.11); `GetProcessId` ↔ PID binding (§5.11); native wait at the literal bound (§6 steps 1–2, §6.1); `GetExitCodeProcess` and value validation (§6 steps 3–6); the forced-termination prohibition assertions (§13); error handling and status-string assignment (§7); and evidence serialization (§16).

The **only** permitted differences between the decoy invocation and the target invocation are supplied as parameters:

- `lpApplicationName` literal;
- `lpCommandLine` literal;
- expected literal exit code (`7` for the decoy, `0` for the target);
- window-specific target actions (HWND discovery at the §6.2 bound, HWND↔PID binding, title validation, `WM_CLOSE` post) — enabled for the target, disabled for the decoy;
- evidence output path and record label.

**No other parameter may differ.** In particular `dwCreationFlags`, `lpEnvironment`, `lpCurrentDirectory`, `bInheritHandles`, the `STARTUPINFO` variant, `cb`, `dwFlags`, the `StringBuilder` buffer representation, and the `20000` ms wait bound are identical for both invocations and must not be parameterized.

Any separately written second exit-code capture path, for either invocation, is a governance violation and invalidates the cycle.

### 11.1 Shared-routine identity — mechanical definition (remediates IR-179 F-5)

`IR-179` F-5 found that R3 required a "shared-routine SHA-256" without defining what is hashed. The boundary is now fixed mechanically:

1. **One file.** The canonical observation routine lives in **exactly one** PowerShell script file, at the literal path `evidence/et-114/smoke-remediation-r4-<UTC-timestamp>/capture-core-r4.ps1`, inside the evidence directory of §16.
2. **One function.** That file defines **exactly one** function, named exactly `Invoke-CanonicalObservedProcess`, and defines no other function and no top-level executable statement other than the function definition and the `Add-Type` block declaring the P/Invoke surface.
3. **Dot-sourced by both.** The preflight script and the attempt script each obtain the routine by dot-sourcing that one file (`. <path>\capture-core-r4.ps1`) and each invoke `Invoke-CanonicalObservedProcess` by that exact name. Neither script may define, copy, inline, duplicate, wrap, shadow, or re-implement the routine or any part of it.
4. **Whole-file hash.** The recorded "shared-routine SHA-256" is the SHA-256 of the **entire `capture-core-r4.ps1` file**, byte for byte, computed by `Get-FileHash -LiteralPath … -Algorithm SHA256`. No substring, function-body, token-range, or normalized hashing is used. `IR-179` F-5's minimum remediation named exactly this construction; it is adopted because a whole-file hash over a single-function file is the strongest boundary that is robustly computable in this environment.
5. **Identical in both records.** The decoy evidence record and the target evidence record must each record the routine's file path, its whole-file SHA-256, and the function name, and must each carry an explicit assertion that the invocation was made by dot-sourcing that file and calling `Invoke-CanonicalObservedProcess`. **The two recorded SHA-256 values must be identical.** A successor reviewer can therefore verify the single-implementation control by direct comparison rather than by trusting a textual instruction.
6. A difference between the two recorded hashes, a routine defined in more than one file, more than one function in the file, or an invocation not routed through the dot-sourced function is each a governance violation and invalidates the cycle.

---

## 12. Target smoke acceptance criteria

PASS requires **all** of the following. Any single failure yields FAIL for the whole cycle.

| # | Mandatory criterion | Required outcome |
| --- | --- | --- |
| 1 | Canonical EXE path (`lpApplicationName`) | exactly `C:\tmp\et114-edc74af-20260817-output\dist\WAR Pro\WAR Pro.exe` |
| 2 | Pre-launch size | `2307259` bytes |
| 3 | Pre-launch SHA-256 | `a5e8bc4f…62dba`, recomputed fresh |
| 4 | Attempt count | exactly **1**, per §4 |
| 5 | Creation parameters | every §5.8 parameter recorded before invocation and asserted equal to its constructed value |
| 6 | Canonical PID | `PROCESS_INFORMATION.dwProcessId`, acquired and recorded |
| 7 | Canonical native handle | `PROCESS_INFORMATION.hProcess`, declared canonical, retention window honoured per §5.11 |
| 8 | Handle ↔ PID binding | `GetProcessId(hProcess) == dwProcessId`, exact equality recorded |
| 9 | HWND | found within the literal `30000` ms deadline (§6.2) and recorded |
| 10 | HWND ↔ PID binding | `GetWindowThreadProcessId` bound PID == canonical PID |
| 11 | Window title | exactly `WAR Pro`, case-sensitive (`-ceq`) |
| 12 | `WM_CLOSE` | posted, with timestamp |
| 13 | Termination path | `WM_CLOSE` **only**; `forced_termination_used = false` asserted affirmatively (§13) |
| 14 | Native wait | `WaitForSingleObject` at the literal `20000` ms bound returned `WAIT_OBJECT_0` |
| 15 | `GetExitCodeProcess` | returned `BOOL` `TRUE` |
| 16 | **Literal exit code** | persisted literal integer **`0`**, obtained natively per §6 |
| 17 | stdout | captured and persisted, with SHA-256 and byte count |
| 18 | stderr | captured and persisted, with SHA-256 and byte count |
| 19 | Residual process | none, checked **both** by PID and by image path |
| 20 | Post-smoke SHA-256 | unchanged (§14) |
| 21 | Canonical handle closed only after evidence persistence | recorded, per §5.11 |

No criterion may be weakened, substituted, inferred, or waived by the executing session to manufacture a PASS.

---

## 13. Forced-termination prohibition (remediates IR-179 F-2)

`IR-179` F-2 established that an execution session could post `WM_CLOSE`, observe the window still open, call `TerminateProcess(hProcess, 0)`, and thereby satisfy every written criterion — `WAIT_OBJECT_0`, `GetExitCodeProcess` returning `TRUE`, and the literal `0` — while never demonstrating the property the smoke exists to establish. This section closes that path absolutely.

### 13.1 Absolute prohibition

**No forced termination of the canonical target process, or of the decoy process, may be performed at any point in this cycle, by any means, for any reason.** The following are each prohibited by name, and the list is illustrative of a category, not exhaustive of it:

- `TerminateProcess`
- `TerminateThread`
- `NtTerminateProcess` and any equivalent native or undocumented termination entry point
- `Stop-Process` (with or without `-Force`)
- `taskkill` / `taskkill /F` and any other external kill utility
- `System.Diagnostics.Process.Kill()` and `Kill(bool)`
- `CloseMainWindow()` used as a substitute for the §12 item 12 `WM_CLOSE` post
- job-object termination (`TerminateJobObject`, `AssignProcessToJobObject` with `JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE`)
- console-control termination used as a substitute (`GenerateConsoleCtrlEvent`, `CTRL_C_EVENT`, `CTRL_BREAK_EVENT`, `CTRL_CLOSE_EVENT`)
- `EndTask`, `ExitWindowsEx`, or any window-manager forced close
- debugger-attached termination, `DebugActiveProcess` followed by termination
- suspending the process and terminating it, or any other equivalent forceful process termination

### 13.2 No forced termination may produce or support a PASS

- **No exit code obtained after, or as a consequence of, any operation in §13.1 may be treated as the canonical exit code.** It is not admissible for §6 step 5, §6.3, or §12 item 16.
- **No PASS may be recorded on any run in which any §13.1 operation was invoked against either process**, regardless of what values the APIs subsequently returned. Invocation of any §13.1 operation is itself an unconditional **FAIL** under §7, with its own status string.
- **`WM_CLOSE` is the sole PASS-path termination mechanism** (§15). A `WAIT_TIMEOUT` at the §6.1 bound is `WAIT_TIMEOUT` → **FAIL**. Kill-and-recheck is prohibited. There is no path from a timeout to a PASS.

### 13.3 Affirmative assertion required

The evidence record for both invocations must carry an affirmative, machine-readable assertion — not an omission — that no §13.1 operation was invoked: `forced_termination_used: false`, together with `termination_path: "WM_CLOSE_ONLY"` for the target and `termination_path: "SELF_EXIT"` for the decoy. Absence of the field is treated as failure to establish the criterion, and is **FAIL**.

---

## 14. Failure cleanup semantics — residual process disposition

This section decides what happens when the target does not exit normally within the §6.1 bound. It is written so that no cleanup action, present or future, can alter the smoke result.

### 14.1 The result is fixed at the wait

If `WaitForSingleObject` returns anything other than `WAIT_OBJECT_0`, the smoke result is **FAIL**, and that result is fixed at that instant. Nothing that happens afterward may change it.

### 14.2 This Work Order does not authorize forced cleanup

**Forced cleanup of a residual canonical target process is not authorized under this Work Order.** §13.1 admits no exception for cleanup, tidiness, host stability, or convenience.

On a `WAIT_TIMEOUT`, or on any other condition leaving a process of the canonical image path running, the execution session must:

1. record the **FAIL** with its distinct status string;
2. complete every remaining mandatory evidence write it can complete without touching the residual process, including the residual-process checks by PID and by image path (§12 item 19) and the post-smoke artifact hash (§15/§20 below is unaffected; the EXE is read-only-hashable while the process runs);
3. persist the canonical exit-code field as its explicit not-captured sentinel — never `0`, never any integer (§7);
4. **STOP, with the residual process reported**: its PID, its image path, its start time, and the fact that it is still running at the moment the session stops;
5. **not** terminate it, **not** close its window by any further means, **not** relaunch, **not** edit instrumentation, and **not** attempt any recovery.

Disposition of the residual process is thereby handed to a **new governance action** — a successor Work Order or `GOV-` cycle with its own authority and its own independent review. This Work Order deliberately leaves the process running rather than granting itself a kill authority it has no basis to grant.

### 14.3 If a future action does perform cleanup

Should any later action, human or governed, terminate the residual process, the following hold and must be stated in that action's own record:

- the forced cleanup **does not rewrite** this cycle's smoke result, which remains **FAIL**;
- any exit code produced by or observed after the forced termination is **not** the canonical exit code and is inadmissible for every criterion in §12;
- **no PASS may be produced by cleanup**, in this cycle or retroactively;
- **no second target launch** is authorized by cleanup, under any framing;
- cleanup evidence must be recorded in a **separate, clearly labelled artifact**, outside this cycle's evidence directory, and must never be merged into, appended to, or interleaved with the canonical smoke evidence.

There is no ambiguity to resolve at execution time: the session stops and reports.

---

## 15. `WM_CLOSE` as the sole PASS-path termination

The PASS path requires, in order, with each step recorded:

1. an HWND discovered within the §6.2 literal deadline and **bound to the canonical PID** by `GetWindowThreadProcessId` (§12 items 9–10);
2. that window's title equal to exactly `WAR Pro`, case-sensitive `-ceq` (§12 item 11);
3. `WM_CLOSE` posted to that HWND, with timestamp (§12 item 12);
4. the target then **exiting normally of its own accord** in response to that message;
5. the native wait on the canonical handle returning `WAIT_OBJECT_0` within the literal `20000` ms bound (§12 item 14);
6. `GetExitCodeProcess` returning `BOOL` `TRUE` on the same canonical handle (§12 item 15);
7. the retrieved native exit code being the literal integer `0` (§12 item 16).

**No other termination mechanism may substitute for `WM_CLOSE` on the PASS path**, and per §13 none may be used at all. If the target does not exit in response to `WM_CLOSE` within the bound, the cycle is FAIL and §14 governs.

---

## 16. Pre / post hash requirement (carried forward from ET-114-R3 §13, unchanged)

- Immediately **before** launch: recompute the canonical EXE's SHA-256 fresh, read-only, and persist it.
- Immediately **after** the smoke completes (including on FAIL): recompute the canonical EXE's SHA-256 fresh, read-only, and persist it.
- Required: `pre == post == a5e8bc4f80822860c183c032c803ff4223026025bbfa92d043d0effc8bf62dba`, size `2307259`.
- Any mismatch in either direction is **FAIL**. Do not rebuild. Do not substitute. Preserve the mismatch evidence and seek a new Work Order.

---

## 17. Evidence requirements

New raw evidence goes under a **new** subdirectory, `evidence/et-114/smoke-remediation-r4-<UTC-timestamp>/`, sibling to and never overwriting `evidence/et-114/build-20260817-192841/`, `evidence/et-114/smoke-remediation-20260817T122121Z/`, or any other existing directory. No existing directory may be edited, deleted, merged into, or overwritten. The prior execution scripts (`run-smoke.ps1`, `preflight-r1.ps1`, `attempt-r1.ps1`) must not be modified; the R4 instrumentation must be new files.

### 17.1 Process-creation evidence (mandatory for BOTH invocations; new in R4)

Recorded **before** the corresponding `CreateProcessW` call, and asserted equal to the constructed values immediately before invocation (§5.8):

- `lpApplicationName` — exact literal string;
- `lpCommandLine` — exact literal string, serialized verbatim including its `argv[0]` quotes;
- `lpCommandLine` SHA-256 over its UTF-16LE bytes;
- command-line buffer representation — `"StringBuilder"` — and its constructed capacity;
- argument count after `argv[0]`;
- `lpCurrentDirectory` — exact literal;
- `dwCreationFlags` — literal integer;
- environment policy — `"lpEnvironment = NULL (parent environment inherited)"`;
- `STARTUPINFO` variant — `"STARTUPINFO"` (asserting **not** `STARTUPINFOEX`);
- `STARTUPINFO.cb` — literal integer as computed by `Marshal.SizeOf`;
- `STARTUPINFO.dwFlags` — literal integer (`256` / `0x00000100`);
- inheritance policy — `bInheritHandles = TRUE`, the three inheritable handles named, and an affirmative assertion that no other handle was made inheritable and that `SetHandleInformation` was not called;
- `lpProcessAttributes` / `lpThreadAttributes` — asserted `IntPtr.Zero`;
- the parameter-assertion result (`all_creation_parameters_match_recorded: true|false`).

### 17.2 Termination-policy evidence (mandatory for BOTH invocations; new in R4)

- `wm_close_posted` and its result and timestamp (target only);
- `termination_path` — `"WM_CLOSE_ONLY"` (target) / `"SELF_EXIT"` (decoy);
- `forced_termination_used` — literal `false` for any PASS; the field is mandatory and its absence is FAIL;
- `cleanup_action` — `null` if none, otherwise a description of what was done, per §14;
- `cleanup_excluded_from_canonical_result` — literal `true` whenever `cleanup_action` is non-null;
- `residual_process_reported` — PID, image path, and running-state at STOP, whenever §14.2 applies.

### 17.3 Shared-implementation evidence (mandatory for BOTH invocations; new in R4)

- shared-routine file path (`…/capture-core-r4.ps1`);
- shared-routine **whole-file** SHA-256;
- shared function name (`Invoke-CanonicalObservedProcess`);
- an explicit assertion that this invocation was made by dot-sourcing that file and calling that function, and that no second capture implementation exists in the session.

### 17.4 Wait evidence (mandatory for BOTH invocations; new in R4)

- `wait_timeout_configured_ms` — literal `20000`, recorded **before** execution;
- `hwnd_discovery_deadline_ms` — literal `30000`, recorded before execution (target only);
- `wait_start_utc`;
- `wait_result` — explicit integer;
- `wait_elapsed_ms` — measured elapsed duration.

### 17.5 Decoy preflight evidence (carried forward from ET-114-R3 §16.1, plus §17.1–§17.4)

- explicit label `NON-LAUNCHING PREFLIGHT (DECOY) — SINGLE AUTHORIZED INVOCATION`;
- preflight script path and SHA-256, recorded before execution;
- everything in §17.1, §17.2, §17.3, §17.4;
- expected non-zero literal (`7`) and the reason it was chosen;
- `CreateProcessW` `BOOL` return and, on failure, `Marshal.GetLastWin32Error()`;
- canonical PID (`dwProcessId`) and `dwThreadId`;
- canonical handle source, declared as `PROCESS_INFORMATION.hProcess`, with acquisition timestamp and validity result;
- `hThread` close result and the three redirection-handle close results;
- `GetProcessId(hProcess)` value and exact-equality result against the canonical PID;
- `GetExitCodeProcess` `BOOL` return;
- actual literal exit code, with its recorded runtime type;
- exact-equality comparison result against `7`;
- every Win32 error encountered, with the API that produced it;
- `PASS` / `FAIL`;
- an explicit assertion that no process of the canonical EXE was created during preflight, verified by `Get-Process` by name and by path;
- an explicit assertion that this was invocation **1 of 1** and that no other decoy invocation occurred in the session.

### 17.6 WAR Pro attempt evidence (carried forward from ET-114-R3 §16.2, plus §17.1–§17.4)

- authority chain (this Work Order, its independent review, and the prior chain);
- canonical artifact identity (Candidate `C` commit and tree, exact path, size, expected SHA-256);
- pre-launch SHA-256 and size, recomputed fresh;
- instrumentation identity (attempt script path and SHA-256, shared-routine file path and whole-file SHA-256), recorded before execution;
- attempt-boundary state file, written `attempt_consumed: false` before launch and rewritten at consumption, with the consuming event named per §4;
- everything in §17.1, §17.2, §17.3, §17.4;
- `CreateProcessW` `BOOL` return and, on failure, `Marshal.GetLastWin32Error()`;
- canonical PID and `dwThreadId`;
- canonical handle source, declared as `PROCESS_INFORMATION.hProcess`, acquisition timestamp, validity result;
- `hThread` close result and the three redirection-handle close results;
- `GetProcessId(hProcess)` ↔ canonical PID exact-equality result;
- HWND, HWND ↔ PID binding result, window title with case-sensitive comparison result, and the elapsed time to HWND discovery;
- `GetExitCodeProcess` `BOOL` return;
- literal exit code with recorded runtime type;
- stdout and stderr files, byte counts, SHA-256;
- residual-process check by PID and by image path;
- post-smoke SHA-256 and size;
- canonical-handle `CloseHandle` result and the confirmation that it occurred only after evidence persistence;
- final result and, on FAIL, explicit machine-readable fail reasons;
- a **SHA-256 manifest** covering every file in the evidence directory, and a **deterministic evidence inventory** of every file the cycle was required to produce, with a present/absent result for each.

### 17.7 Non-overwriting reports (carried forward from IR-177 F-5)

Every report written by the execution session — including failure reports — must be a **new timestamped file**. Overwrite-in-place reporting is prohibited. Under §8.1 there is at most one decoy report per session; this clause guarantees that a failed one is durable rather than discarded.

---

## 18. Evidence immutability and binding sequence (carried forward from ET-114-R3 §14, unchanged)

**Target sequence:** execution generates raw evidence → the execution record is created → an authorized `GOV-` reconciliation commits and immutably binds the evidence and execution records → the successor organization-independent review examines the Git-bound object.

**Recorded limitation.** This repository's established and consistently applied precedent (`ET-114-R1` §8 citing `IR-175` §3; `IR-176` F-3; `IR-177` F-6; `IR-178` §13; `IR-179` F-7; the `GOV-021`–`GOV-028` pattern) is that `evidence/et-XXX/` and execution records remain untracked at execution time and are committed later by a follow-on `GOV-` cycle that is itself gated on the successor review. Under that precedent, binding cannot precede the successor review without a new authority model, which this Work Order has no authority to create and does not create. `IR-179` F-7 assessed this as a standing Observation adding no new fail-open; it is carried forward unchanged and disclosed to the successor reviewer.

**Required within existing authority:**

- a complete SHA-256 **hash manifest** of every evidence file, produced at write time (§17);
- a deterministic **evidence inventory** listing every file the cycle is expected to produce;
- an **execution record** stating plainly that its evidence is untracked and therefore not tamper-evident until the `GOV-` cycle, and telling its successor reviewer so explicitly;
- the follow-on `GOV-` cycle must commit, in one operation and without editing any of them in place: the `ET-114` execution record, the `ET-114-R1` execution record, this cycle's execution record, all evidence directories, and `IR-177`, `IR-178`, and `IR-179` alongside them.

No release decision may rely on unbound evidence as durable proof in the interim.

---

## 19. Correction of the prior root-cause diagnosis (additive only; carried forward from ET-114-R3 §15, unchanged)

- **The original raw evidence is never rewritten.** No file under `evidence/et-114/smoke-remediation-20260817T122121Z/` or `evidence/et-114/build-20260817-192841/` may be edited, regenerated, repaired, or deleted. Backdating history so that it appears the root cause was known at the time is expressly prohibited.
- **The `ET-114-R1` execution record is not edited in place.** Its **FAIL verdict stands and remains valid**; the evidence supporting it is unimpeached.
- **No prior `IR-` is edited.** Neither `IR-174`, `IR-175`, `IR-176`, `IR-177`, `IR-178`, nor `IR-179`; nor `ET-114`, `ET-114-R1`, `ET-114-R2`, or `ET-114-R3`.
- The follow-on `GOV-` reconciliation must bind `IR-177`, `IR-178`, and `IR-179` alongside the `ET-114-R1` execution record and carry an explicit correction note stating that: (a) the prior root-cause diagnosis was incorrect; (b) the execution **result** FAIL remains valid and is unaffected; (c) no evidence is rewritten; (d) only the causal interpretation is corrected, to the §2 root cause; and (e) the "reproduced twice" framing is superseded — the two failures were one script bug executed twice, not independent corroboration.
- This Work Order does **not** itself perform that correction; it binds the requirement onto the future `GOV-` cycle.

---

## 20. Successor independent review requirement

This Work Order **must not be executed** by the session that authored it, and must not be executed at all until a **fresh, organization-independent review** of it has returned `Approved` or `Approved with Observation` with no blocking condition.

That reviewer must not: have authored this Work Order (this session did; it therefore cannot perform that review); perform, or later perform, the supplemental smoke authorized here; have transcript continuity, referenced-conversation continuity, or memory continuity with this session, the `ET-114` execution session, or the `ET-114-R1` execution session; or have already rendered any approval or rejection judgment on this Work Order.

**Review class:** organization-independent, read-only, pre-execution review of a Work Order — the same class on which `IR-174` reviewed `ET-114`, `IR-176` reviewed `ET-114-R1`, `IR-178` reviewed `ET-114-R2`, and `IR-179` reviewed `ET-114-R3`.

**Identifier:** derived fresh at authoring time, the highest occupied `IR-` identifier in the tracked tree, in the working tree, and across the entire history is `IR-179`, and no `IR-180` path exists anywhere — so by current precedent the next unoccupied identifier is `IR-180`. **This is a non-binding hint only.** No commit SHA for that review is predicted or encoded here, and no SHA of this Work Order's own future commit is referenced anywhere in this document. The reviewing session must freshly re-derive the next unoccupied `IR-` identifier from Git state at the time it begins.

Only after that review clears may a **separately independent execution session** carry out §8–§17.

---

## 21. Release boundary

This Work Order does not authorize, and **no outcome of executing it authorizes**: any release ZIP, signing, checksum publication, release notes or declaration, tag, push, GitHub Release, publication, readiness review, blocker discharge, `RR-005` release authorization, or any declaration that `v0.3.0` is released.

Even a full `PASS` on the R4 supplemental smoke means only: **remediation evidence for `IR-175` F-1 and `IR-177` F-1/F-2 is complete; successor independent review required.**

Governance state carried forward unchanged: `IR-175` F-1 remains open until an R4 PASS is independently reviewed; `RB-4`, `RB-9`, `RB-10`, `RB-11` remain **Standing**; `REQ-12214` remains `implemented (engineering-complete), release-unverified`; `RR-005` has not begun; tags in this repository are `v0.1.0` and `v0.2.0` only — **no `v0.3.0` tag exists**, independently re-verified against Git at authoring time.

---

## 22. Explicit prohibitions

This Work Order does not authorize: any rebuild, re-derivation, re-freeze, re-link, or re-signing of Candidate `C`; any edit to `C`'s artifact-affecting tracked files; any edit to `desktop_app.spec`, packaging hooks, or build inputs; any PyInstaller invocation; any dependency installation or toolchain alteration; any edit to `ET-114`, `ET-114-R1`, `ET-114-R2`, `ET-114-R3`, `IR-174`, `IR-175`, `IR-176`, `IR-177`, `IR-178`, or `IR-179`; any edit, repair, regeneration, or deletion of any existing `evidence/et-114/**` directory or any prior execution record; any modification of the prior execution scripts (`run-smoke.ps1`, `preflight-r1.ps1`, `attempt-r1.ps1`) — the R4 instrumentation must be new files, leaving the prior ones intact as evidence; more than one decoy preflight invocation; more than one supplemental smoke attempt; live editing of instrumentation during the execution session; a second exit-code capture path; any handle-acquisition mechanism other than `CreateProcessW`; any `TerminateProcess`, `Stop-Process`, `taskkill`, `Process.Kill`, job-object kill, console-control termination, or any other forced termination of either process at any point (§13); `lpApplicationName = NULL`; an immutable `string` `lpCommandLine`; `STARTUPINFOEX`, `PROC_THREAD_ATTRIBUTE_LIST`, or `EXTENDED_STARTUPINFO_PRESENT`; any `dwCreationFlags` value other than literal `0`; any `lpCurrentDirectory` other than literal `C:\tmp`; any non-`NULL` `lpEnvironment`; any wait bound other than literal `20000` ms; any HWND-discovery bound other than literal `30000` ms; any shell, `cmd.exe /c` wrapper, PowerShell wrapper, `ShellExecute`, or `PATH`/`PATHEXT` search for the target; ZIP creation; signing; checksum publication; release notes or declaration; readiness review; blocker discharge; tag; push; GitHub Release; publication; or any release authorization.

---

## 23. Acceptance conditions

1. A fresh organization-independent review (§20) evaluates this Work Order and clears it **before** any execution.
2. The decoy preflight (§8) is invoked **exactly once**, against `cmd.exe /c exit 7`, through the shared implementation of §11 under the identical §5.4–§5.8 creation parameterization, and returns the literal integer `7` by exact comparison. Any failure is a terminal STOP before any `WAR Pro.exe` launch, with no rerun of any kind.
3. The EXE identity preconditions (§10 item 4, §16) pass fresh before launch; a mismatch is a hard STOP with no rebuild and no substitution.
4. Exactly one supplemental smoke attempt occurs, bounded by §4, with no relaunch after consumption for any reason.
5. Every `CreateProcessW` parameter is the literal fixed by §5.4–§5.8, is recorded before invocation, and is asserted equal to its constructed value; `lpApplicationName` carries the full canonical path, `lpCommandLine` carries the quoted `argv[0]` with zero arguments for the target, and the buffer is a `StringBuilder` of capacity ≥ length + 1.
6. The canonical native handle is `PROCESS_INFORMATION.hProcess` from `CreateProcessW`, is the only handle used, is PID-bound by `GetProcessId`, and is retained unbroken through native wait, `GetExitCodeProcess`, and evidence persistence, being closed only afterwards (§5).
7. Termination on the PASS path is by `WM_CLOSE` alone (§15); `forced_termination_used: false` is affirmatively asserted; no §13.1 operation is invoked against either process at any point.
8. The native wait uses the literal `20000` ms bound and HWND discovery the literal `30000` ms bound, both recorded before execution alongside the measured elapsed durations.
9. The shared routine lives in exactly one dot-sourced file with exactly one function, and both evidence records carry the identical whole-file SHA-256 (§11.1).
10. The literal integer `exit_code` is captured natively per §6 — or the capture failure is honestly recorded as such, never fabricated as `0` and never inferred circumstantially.
11. All criteria in §12 are recorded; PASS requires every one of them.
12. On any non-`WAIT_OBJECT_0` outcome, §14 is followed: FAIL recorded, no forced cleanup, residual process reported, STOP.
13. Evidence is durably recorded per §17, with a complete SHA-256 manifest, a deterministic evidence inventory, and non-overwriting reports, without touching any prior evidence or execution record.
14. The additive diagnostic correction of §19 is carried into the follow-on `GOV-` cycle, with no rewriting of history and no edit to any prior `IR-`.
15. No ZIP, tag, push, release, publication, or blocker discharge occurs under this cycle.
