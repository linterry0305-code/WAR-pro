# ET-114-R3 Single-Canonical-Handle and Single-Shot Decoy Preflight Remediation Work Order

| Field | Value |
| --- | --- |
| Date | 2026-08-17 |
| Form | `ET-114-R3` corrective cycle. Remediates the blocking findings of `IR-178` only. No change to Candidate `C`, to the build design, to the packaging scope, to the release scope, or to any acceptance criterion other than the two clauses `IR-178` rejected. |
| Trigger | `IR-178` **Rejected** (commit `9819b7af112f8e003a735dc54b06c87829a91c94`); blocking findings **F-A** (decoy retry policy has no deterministic, pre-declared noise/defect classification rule) and **F-B** (`Process.Handle` acquisition option does not bind the owning managed object's lifetime) |
| Governance anchor | `9819b7af112f8e003a735dc54b06c87829a91c94` (`IR-178` review commit; `HEAD` at the time this Work Order was authored) |
| Supersedes | `tasks/ET-114-R2-native-handle-retained-exit-code-capture-remediation-work-order.md` (`818c715ab2f2467cd170813e9bdcd152f3d86468`) — superseded **in full and prospectively**, not edited. ET-114-R2 carries no execution authority and never did; it was rejected before execution. |
| Prior chain | `tasks/ET-114-…-work-order.md` (`f6a1f82`) → `IR-174` Approved with Observation (`8315dea`) → `tasks/ET-114-…-execution-record.md` (untracked) → `IR-175` Rejected (`935bacc`) → `tasks/ET-114-R1-…-work-order.md` (`605519a`) → `IR-176` Approved with Observation (`add5a41`) → `tasks/ET-114-R1-…-execution-record.md` (untracked) → `IR-177` Rejected (`cba9d07`) → `tasks/ET-114-R2-…-work-order.md` (`818c715`) → `IR-178` Rejected (`9819b7a`) |
| Prior execution objects | `tasks/ET-114-v0.3.0-fresh-candidate-build-execution-record.md`, `tasks/ET-114-R1-…-execution-record.md`, `evidence/et-114/build-20260817-192841/`, `evidence/et-114/smoke-remediation-20260817T122121Z/` — all untracked; **none** is edited, deleted, merged, overwritten, or superseded by this Work Order |
| Candidate `C` | `edc74af770ff8caa6371535fce778b0e0316c37e`, tree `d86e8eaeabb676b0dcf1212db870408255d86ef2` — unchanged; **not re-opened, not rebuilt** |
| Status | **WORK ORDER ESTABLISHED — ORGANIZATION-INDEPENDENT REVIEW REQUIRED BEFORE EXECUTION** |

---

## 1. Why this is `ET-114-R3`

### 1.1 Form derivation (performed fresh, from repository content)

Repository precedent, stated explicitly by `ET-109-R1` §1 and restated by `ET-114-R1` §1 and `ET-114-R2` §1.1, distinguishes two corrective forms:

- an `-R<n>` suffix where the correction introduces **no new authority model, no new build procedure, and no new artifact**, and only repairs a narrow implementation/capture defect or binds already-reviewed material (`ET-048-R1`, `ET-051-R1`, `ET-061-R1`, `ET-066-R1`, `ET-082-R1`, `ET-106-R1`, `ET-109-R1`, `ET-114-R1`, `ET-114-R2`);
- a fresh sequential `ET-` number where the predecessor review rejected the work for a **substantive design defect requiring a new authority model or a new algorithm** (`ET-107`, `ET-108`, `ET-109`).

`IR-178` rejects ET-114-R2 for neither of the latter reasons, and says so in its own words. `IR-178` §15: *"This is not a rejection of the Work Order's overall design, which this review found unusually rigorous, correctly scoped, and substantively responsive to every blocking finding `IR-177` raised… Both are narrow, mechanical amendments — not a redesign — and do not require reopening Candidate `C`, the build, or any other section of this Work Order."*

Both findings are amendments to two clauses inside an already-reviewed design:

- **F-A** amends §8.5's retry allowance — a policy clause, not an authority model.
- **F-B** amends §5.1's acquisition-mechanism menu — an implementation clause inside an acceptance criterion that already existed (`IR-175` F-1's literal `exit_code`).

No authority model, candidate binding, build procedure, packaging input, or artifact changes in this cycle. The PID / HWND / title / `WM_CLOSE` / residual-process / pre-post-hash checklist inherited from `ET-114` §5 step 4 is reused unchanged, and the `ET-114-R1` §3 attempt-boundary construction, as clarified by ET-114-R2 §4, is carried forward (§4 below). The `-R<n>` form is therefore correct, and `-R3` is the correct increment because `-R1` and `-R2` are occupied by the two immediately preceding corrective cycles in the same `ET-114` chain.

### 1.2 Collision check (performed fresh at authoring time)

- `git log --all --pretty=format: --name-only | sort -u | grep -iE "R3"` over the entire repository history returns **zero** paths.
- A worktree-wide `find . -iname "*R3*" -not -path "./.git/*"` returns only vendored PyInstaller hook files under `.et096/`, `.et098/` (`hook-gi.repository.AppIndicator3.py` and siblings). **No governance identifier collision.**
- `tasks/` contains no `ET-114-R3` file, tracked or untracked.
- The tracked `-R<n>` inventory is `ET-048-R1`, `ET-051-R1`, `ET-061-R1`, `ET-066-R1`, `ET-082-R1`, `ET-106-R1`, `ET-109-R1`, `ET-114-R1`, `ET-114-R2`, `IR-037-R1`, `IR-043-R1`, `IR-046-R1`. `-R2` exists exactly once (`ET-114-R2`); `-R3` would be the first of its kind. This is a one-step extension of an existing convention, not a new convention: the convention is "increment `n`," and `n = 3` follows `n = 2` by the same rule that produced `n = 2` from `n = 1`.
- The highest tracked `ET-` identifier is `ET-114`. Taking `ET-115` instead would falsely signal a new design authority, contrary to §1.1 and contrary to `IR-178` §15's own characterization.

### 1.3 Why not a `GOV-` document, and why not an `IR-`

`GOV-` documents in this repository (`GOV-013`, `GOV-020`, `GOV-021`–`GOV-028`) commit execution records and evidence for an already-closed cycle *after the fact*. They do not authorize new pre-execution work. This cycle is pre-execution. The `GOV-` cycle contemplated in §14 and §15 remains a separate, later, independently authorized step.

`IR-` identifiers are reserved for organization-independent reviews. This document is a Work Order, not a review, and this session is the authoring session (§15).

---

## 2. Verified root cause (binding, carried forward unchanged from ET-114-R2 §2)

This Work Order is bound to the root cause as independently reproduced and recorded by `IR-177` §7.2, and re-confirmed against the retained R1 script:

> The exit-code capture harness failed to retain a usable **native process handle** across redirected-process execution, while Windows PowerShell's Extended Type System converted the resulting property-access failure into `$null` instead of surfacing a catchable exception.

Supporting facts, all re-verified read-only at authoring time against `evidence/et-114/smoke-remediation-20260817T122121Z/`:

| Fact | Source |
| --- | --- |
| Launch used `Start-Process -PassThru` **with** `-RedirectStandardOutput` / `-RedirectStandardError` | `attempt-r1.ps1` lines 62–63 |
| The **same** `$proc` object served `WaitForExit`, `HasExited`, and `.ExitCode`; no `Dispose()`, no reassignment | `attempt-r1.ps1` lines 142–159 |
| No native handle (`.Handle` / `.SafeHandle`) was ever cached | `attempt-r1.ps1` — no such access anywhere in the file |
| `.ExitCode` was read inside `try`, produced **no** exception, and yielded literal `$null` | `smoke-result-r1.json` — `exit_code: null`, `exit_code_capture_status: "capture_failed_non_integer"` |
| The mandated `try/catch` was therefore inoperative | `IR-177` §7.2 probe D |
| `.NET Process.ExitCode` itself is **not** defective | `IR-177` §7.2 probes C and E |

**Explicitly rejected characterizations.** The defect is **not**, and must not be described in any successor document as: a `.NET Process.ExitCode` platform anomaly; a PowerShell scheduling or timing race; an unknown environment issue; a property of `WAR Pro`, of the frozen build, of PyInstaller, or of the application's shutdown behaviour; or an independent corroboration across two cycles — the two failures are **one script bug executed twice**.

**Operative consequence.** Substituting native APIs alone does not fix the defect. A design that called `GetExitCodeProcess` on a handle whose lifetime it did not own would fail identically. §5 is therefore written as a *singular ownership* requirement first and an API requirement second — which is precisely where ET-114-R2 stopped short, and precisely what `IR-178` F-B identified.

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

## 4. Attempt-boundary definition (carried forward from ET-114-R2 §4, unchanged in substance)

**Rule:** a canonical smoke attempt is consumed at, and only at, the instant a process whose executable image path is exactly the canonical EXE bound by §3 is shown to have been created. Nothing before that instant consumes the attempt, no matter how many times repeated; the instant such a process exists, the attempt is consumed irreversibly, no matter what happens afterward.

**Fail-closed margin resolution (machine-observable, no execution-session judgment):**

1. **`CreateProcessW` returned `TRUE`** for the canonical EXE — attempt **CONSUMED**, at that instant, regardless of anything that happens afterward. Under §5 this is the creation event, and it yields the PID and the canonical handle atomically.
2. **A canonical native process handle to a process of the canonical image path exists** — attempt **CONSUMED**, even if no PID, HWND, or evidence write succeeded.
3. **A PID for a process of the canonical image path exists**, by any means including the `Get-Process`-by-path safety net — attempt **CONSUMED**. That safety net exists to *detect* consumption, never to authorize a relaunch.
4. **The target is observably running** by any check (`Get-Process` by name and path, handle validity, window enumeration) — attempt **CONSUMED**.
5. **No process of the canonical image path can be shown to have been created**, and every check above returns negative — attempt **NOT consumed**; classify as `PREFLIGHT_LAUNCH_FAILURE_NOT_AN_ATTEMPT`, log fully, and STOP.

**Governing principle:** any evidence that a process of the canonical EXE was created consumes the attempt. Instrumentation-layer failure — evidence-write failure, HWND delay, handle-diagnostic failure, script error, host crash — is **never** grounds for a relaunch. Where cases 1–4 and case 5 could both be argued, case 5 is unavailable: the boundary is fail-closed toward consumption.

**Explicitly not an attempt** (carried forward unchanged): script authoring, saving, parse/syntax validation; UTF-8/BOM encoding checks; literal-path and file-existence checks; SHA-256 re-hashing of the canonical EXE; Win32 P/Invoke function-loading and signature-availability checks; evidence-directory writeability checks; pre-existing-residual-process checks; and the single mandatory decoy preflight of §8, whose target is `C:\Windows\System32\cmd.exe` and is therefore not the canonical EXE path, not a copy, not a rename, and not a hard-link of the canonical artifact.

**No reclassification authority.** The executing session applies this rule mechanically and may not reinterpret it. If a case arises that this section genuinely does not cover, the session must STOP and record the ambiguity rather than resolve it.

---

## 5. Canonical native handle — singular mechanism, singular ownership (remediates IR-178 F-B)

`IR-178` F-B found that ET-114-R2 §5.1 offered three acquisition mechanisms and that one of them (`System.Diagnostics.Process.Handle`) leaves the OS resource's lifetime owned by a managed object whose survival the Work Order never bound. Its stated minimum remediation was to remove that option or to bind the owning object explicitly.

This Work Order goes to the stricter of the two and additionally removes the remaining choice, so that **no handle-acquisition decision is left to the execution session at runtime**.

### 5.1 The single canonical mechanism

**The canonical process handle is `PROCESS_INFORMATION.hProcess` as returned by a successful `CreateProcessW` call. This is the only permitted mechanism. There is no alternative and no fallback.**

- The instrumentation creates the process by `CreateProcessW` (P/Invoke, `Add-Type`-declared) and by no other means.
- `PROCESS_INFORMATION.dwProcessId` from the same call is the **canonical PID**.
- `PROCESS_INFORMATION.hProcess` from the same call is the **canonical exit-code handle**, from the instant `CreateProcessW` returns `TRUE`.

### 5.2 Explicitly prohibited as the canonical handle

The following may **not** be used to obtain, replace, substitute for, or salvage the canonical handle, and no evidence produced from them may satisfy any acceptance criterion:

- `System.Diagnostics.Process.Handle` and `.SafeHandle` (the `IR-178` F-B gap — removed outright);
- `System.Diagnostics.Process.Start` / `Start-Process` for the canonical or decoy launch;
- `OpenProcess` against a PID — removed because a handle opened from a PID is bound to the PID rather than to the creation event, and `GetProcessId` cannot detect PID reuse (it returns the PID the handle refers to, which by construction is the PID that was opened);
- `DuplicateHandle` of any of the above;
- any second, replacement, or substitute handle acquired after the canonical handle has become invalid.

If the canonical handle is lost, invalidated, or closed at any point before §6 completes, the outcome is **FAIL**. Acquiring a replacement handle to salvage the run is prohibited. §4 independently governs whether the attempt was already consumed.

### 5.3 Non-canonical handles created by the same call

`CreateProcessW` also returns `PROCESS_INFORMATION.hThread`, and the redirection design of §5.4 creates inheritable file handles. These are **explicitly not canonical**, must be recorded as such in evidence, and are governed as follows:

- `hThread` is closed by `CloseHandle` immediately after `CreateProcessW` returns `TRUE`, and is never used for anything.
- The parent's copies of the inheritable stdout/stderr file handles are closed by `CloseHandle` immediately after `CreateProcessW` returns `TRUE` (the child holds its own inherited copies). This is required so the redirection files are readable after termination, and it is never confused with the canonical handle.
- Closing either of these is **not** a violation of §5.6. The canonical handle variable is distinct, separately named, and untouched by these operations.

### 5.4 Redirection under `CreateProcessW`

Output redirection is retained, because `IR-177` §7.2 established redirection as the condition under which the R1 design failed and §8 requires the decoy to rehearse the real configuration.

- stdout and stderr are redirected to **files** (not anonymous pipes), created by `CreateFileW` with a `SECURITY_ATTRIBUTES` structure whose `bInheritHandle` is `TRUE`.
- `STARTUPINFO.dwFlags` includes `STARTF_USESTDHANDLES`; `hStdOutput` and `hStdError` are set to those file handles; `hStdInput` is set to a handle on the null device opened the same way.
- `CreateProcessW` is called with `bInheritHandles = TRUE`.
- File-based redirection is mandated rather than pipe-based specifically to eliminate the full-pipe-buffer deadlock hazard, which would otherwise present as a `WAIT_TIMEOUT` on the sole non-repeatable attempt for a purely instrumentation-side reason.
- Failure of any `CreateFileW` call, or of the `SECURITY_ATTRIBUTES` / `STARTUPINFO` setup, occurs **before** `CreateProcessW` and is therefore pre-boundary under §4; it is a terminal STOP with the attempt unconsumed, recorded with `Marshal.GetLastWin32Error()`.

### 5.5 Handle ↔ PID binding

`GetProcessId(hProcess)` must be called on the canonical handle and must equal `PROCESS_INFORMATION.dwProcessId`. The call, both values, and the exact-equality result are recorded acceptance criteria. A mismatch, or a `GetProcessId` failure (return `0`, with `Marshal.GetLastWin32Error()` recorded), is **FAIL**. Re-acquiring a different handle after a mismatch is prohibited (§5.2).

### 5.6 Retention window (mandatory, unbroken)

The canonical handle must remain valid, held in a single named script-scope variable that is never reassigned, from the instant `CreateProcessW` returns `TRUE` through **all** of, in order:

1. handle-validity and `GetProcessId`↔PID binding checks;
2. HWND discovery, HWND↔PID binding, and window-title validation (target attempt only);
3. `WM_CLOSE` post;
4. `WaitForSingleObject` on the canonical handle;
5. `GetExitCodeProcess` on the canonical handle;
6. persistence of the literal exit code and of every mandatory evidence field in §16.

Before step 6 completes, the instrumentation must not: call `CloseHandle` on the canonical handle; dispose or release any object that owns it; reassign or overwrite the variable holding it; allow it to be collected; reopen a substitute handle; or acquire a replacement handle to salvage a failure. `CloseHandle` on the canonical handle occurs **only** after step 6 has completed, and its result is recorded.

Because the canonical handle is owned directly by this instrumentation and not by any managed wrapper, there is no managed object whose lifetime must be separately guaranteed. This is the structural reason `CreateProcessW` was selected over the two alternatives, and it is what closes `IR-178` F-B rather than merely patching it.

**Any premature loss of the canonical handle is FAIL.** It is not a retry condition. It does not authorize a second target launch.

### 5.7 Acquisition failure is terminal

If `CreateProcessW` returns `FALSE`, or returns `TRUE` with an invalid `hProcess` (null or `INVALID_HANDLE_VALUE`), the outcome is **FAIL**, recorded with `Marshal.GetLastWin32Error()`. It is not a retry condition. §4 governs attempt consumption; note that a `FALSE` return with every §4 check negative is case 5 (not consumed), while any positive §4 check is consumption.

---

## 6. Native exit-code capture requirement (mandatory)

The canonical exit code is obtained through the canonical handle of §5, by the following sequence, with every step's result validated and persisted:

1. **Native wait** — `WaitForSingleObject(hProcess, <bounded timeout>)` on the canonical handle.
2. **Wait-result validation** — the returned value is recorded as an explicit integer. `WAIT_OBJECT_0` (`0x00000000`) is the **only** value that satisfies termination. `WAIT_TIMEOUT` (`0x00000102`) is **FAIL**. `WAIT_ABANDONED` (`0x00000080`) is **FAIL**. `WAIT_FAILED` (`0xFFFFFFFF`) is **FAIL**, with `Marshal.GetLastWin32Error()` recorded.
3. **Native retrieval** — `GetExitCodeProcess(hProcess, out uint exitCode)` on the same canonical handle.
4. **API return-value validation** — the `BOOL` return is recorded. `FALSE` is **FAIL**, with `Marshal.GetLastWin32Error()` recorded. `TRUE` is a prerequisite for, and never a substitute for, the value check.
5. **Value persistence** — the `out uint` is captured into a durable variable and persisted to the evidence JSON as a **literal integer**, together with its recorded runtime type.
6. **`STILL_ACTIVE` guard** — a retrieved value of `259` is inadmissible after a signaled wait and is **FAIL**.

**PASS requires, literally and conjunctively:**

- `WaitForSingleObject(...) == WAIT_OBJECT_0`, **and**
- `GetExitCodeProcess(...)` returned `BOOL` `TRUE`, **and**
- the persisted `exit_code` is a **literal integer** equal to the expected literal for that invocation (`0` for the target attempt; the non-zero literal of §8.3 for the decoy).

**Prohibited substitutions.** `exit_code == 0` may not be inferred from process absence, `HasExited`, empty stdout/stderr, Windows Event Log silence, `WM_CLOSE`-to-exit timing, residual-process checks, or any other circumstantial signal. Those remain permissible corroborating checks; none may substitute for the literal native value.

**`.NET Process.ExitCode` is diagnostic only.** Under §5.2 no managed `Process` object is created for either invocation, so no managed exit code exists. If any managed value is nonetheless recorded by some incidental path, it is `exit_code_managed_diagnostic`, is non-authoritative, and a disagreement with the native value is recorded as a finding.

---

## 7. Error visibility requirement (mandatory, carried forward from ET-114-R2 §7)

- The canonical path derives success and failure **exclusively** from explicit, directly inspectable values: native `BOOL` returns, wait-result integers, `Marshal.GetLastWin32Error()`, handle-validity checks, and explicit integer type/range tests.
- `try/catch` may be present as an additional safety net but may **never** be the sole detector of any failure on the canonical path. It is recorded as governing fact that **PowerShell property-getter exceptions are not reliably catchable by `try/catch`** (`IR-177` §7.2 probe D), so absence of a caught exception must never be read as success.
- Each of the following is an unconditional **FAIL**, recorded with its own distinct status string, never substituted, defaulted, coerced, or retried: `CreateProcessW` returning `FALSE`; a null or `INVALID_HANDLE_VALUE` `hProcess`; `GetProcessId` failure or PID mismatch; premature loss of the canonical handle; `WaitForSingleObject` returning anything other than `WAIT_OBJECT_0`; `GetExitCodeProcess` returning `FALSE`; a retrieved value that is `$null`, non-integer, or otherwise malformed; a retrieved value of `259`; failure of any mandatory evidence write.
- **No defaulting.** No code path may initialize the persisted exit code to `0`, or to any integer, before retrieval. The persisted field begins as an explicit not-captured sentinel and is assigned only from a validated retrieval. A `0` that could have originated from initialization rather than retrieval is inadmissible.

---

## 8. Mandatory decoy preflight — exactly one invocation (remediates IR-178 F-A)

`IR-178` F-A found that ET-114-R2 §8.5's two-rerun allowance had no definition of "transient environment noise," no mapping from any enumerated FAIL status to retriable or terminal, and no requirement to diagnose a failed run before treating a later identical run as dispositive — producing exactly the `fail → retry → pass` pattern in which the first failure is absorbed without investigation.

**This Work Order adopts the first of `IR-178` F-A's two stated minimum remediations: the retry allowance is removed entirely.**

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

- Decoy binary: `C:\Windows\System32\cmd.exe`, arguments `/c exit 7`.
- Expected exit code: the known non-zero literal **`7`**. Chosen because a decoy exiting `0` cannot distinguish a working capture path from an instrumentation bug that defaults, initializes, or coerces the result to `0` — precisely the class of false PASS this chain exists to prevent.
- The decoy must **not** be `WAR Pro.exe`, must **not** be the canonical EXE path, and must **not** be a copy, rename, or hard-link of the canonical artifact. Per §4 the decoy invocation is explicitly not an attempt.

### 8.4 Required proof

The decoy preflight must exercise the shared implementation of §11 in full and persist, per §16:

1. decoy created by `CreateProcessW`, with `bInheritHandles = TRUE` and the identical file-based redirection configuration of §5.4;
2. canonical handle acquired as `PROCESS_INFORMATION.hProcess`, declared canonical, with acquisition timestamp;
3. `GetProcessId(hProcess)` ↔ `dwProcessId` exact-equality result;
4. `WaitForSingleObject` result, recorded explicitly;
5. `GetExitCodeProcess` `BOOL` return, recorded explicitly;
6. actual exit code retrieved, persisted as a literal integer with its recorded runtime type;
7. `actual == 7` by exact literal integer comparison;
8. evidence persistence completed successfully;
9. the preflight script's path and SHA-256, recorded before execution.

### 8.5 Preflight failure is a terminal STOP before any WAR Pro launch

If **any** of the following occurs, the executing session must **STOP BEFORE ANY LAUNCH OF `WAR Pro.exe`**:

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

## 9. Authoring-time validation vs. execution-time invocation

A hard boundary is drawn between what may be done while authoring or reviewing, and what may be done while executing.

**Permitted at authoring / review time (non-launching, unrestricted):** parsing and syntax validation; linting; SHA-256 hashing of scripts; source inspection and reading; `Add-Type` signature and API-availability inspection that does not create a process; file-existence and path checks; evidence-directory writeability checks.

**Prohibited at authoring / review time:** creating any process by any means, including the decoy, including `cmd.exe`, including `WAR Pro.exe`.

**Permitted at execution time:** exactly one decoy preflight invocation (§8) and, if and only if every precondition of §10 is satisfied, exactly one `WAR Pro.exe` attempt (§10).

Instrumentation authoring, debugging, and iteration must be **complete before the execution session begins**. The execution session may run only the fixed, already-reviewed preflight and attempt scripts, whose paths and SHA-256 values are recorded before anything is executed. Live editing of instrumentation during the execution session is prohibited; if the reviewed instrumentation is found defective during execution, the session STOPs and records the defect.

---

## 10. Supplemental smoke authorization — exactly one attempt

Exactly **one** new supplemental WAR Pro frozen-smoke attempt is authorized under this Work Order, bounded by §4, and only after **all five** of the following preconditions are satisfied and recorded:

1. **Committed Work Order** — this Work Order exists as a committed Git object.
2. **Independent review approval** — a fresh organization-independent review of this Work Order (§17) has returned `Approved` or `Approved with Observation` with no blocking condition.
3. **Decoy preflight PASS** — §8 satisfied in full on its single authorized invocation, with `actual == 7` by exact literal integer comparison.
4. **Canonical EXE identity PASS** — the EXE's SHA-256 recomputed fresh, read-only, immediately before launch, equal to `a5e8bc4f80822860c183c032c803ff4223026025bbfa92d043d0effc8bf62dba`, at size `2307259`, at exactly the path in §3. **Any mismatch: STOP — NO SMOKE.** Do not rebuild. Do not substitute. Preserve the mismatch evidence and seek a new Work Order.
5. **Instrumentation identity PASS** — the preflight and attempt scripts' paths and SHA-256 values are recorded before execution and are unchanged at launch time.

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

A single function — referred to here as the canonical observation routine — must implement, once:

- process creation (`CreateProcessW`, §5.1);
- redirection setup and non-canonical handle disposal (§5.3, §5.4);
- canonical handle acquisition and canonicity declaration (§5.1);
- handle retention logic (§5.6);
- `GetProcessId` ↔ PID binding (§5.5);
- native wait (§6 step 1–2);
- `GetExitCodeProcess` and value validation (§6 steps 3–6);
- error handling and status-string assignment (§7);
- evidence serialization (§16).

The **only** permitted differences between the decoy invocation and the target invocation are supplied as parameters:

- executable path;
- command-line arguments;
- expected literal exit code (`7` for the decoy, `0` for the target);
- window-specific target actions (HWND discovery, HWND↔PID binding, title validation, `WM_CLOSE` post) — enabled for the target, disabled for the decoy;
- evidence output path and record label.

Any separately written second exit-code capture path, for either invocation, is a governance violation and invalidates the cycle.

---

## 12. Target smoke acceptance criteria

PASS requires **all** of the following. Any single failure yields FAIL for the whole cycle.

| # | Mandatory criterion | Required outcome |
| --- | --- | --- |
| 1 | Canonical EXE path | exactly `C:\tmp\et114-edc74af-20260817-output\dist\WAR Pro\WAR Pro.exe` |
| 2 | Pre-launch size | `2307259` bytes |
| 3 | Pre-launch SHA-256 | `a5e8bc4f…62dba`, recomputed fresh |
| 4 | Attempt count | exactly **1**, per §4 |
| 5 | Canonical PID | `PROCESS_INFORMATION.dwProcessId`, acquired and recorded |
| 6 | Canonical native handle | `PROCESS_INFORMATION.hProcess`, declared canonical, retention window honoured per §5.6 |
| 7 | Handle ↔ PID binding | `GetProcessId(hProcess) == dwProcessId`, exact equality recorded |
| 8 | HWND | found and recorded |
| 9 | HWND ↔ PID binding | `GetWindowThreadProcessId` bound PID == canonical PID |
| 10 | Window title | exactly `WAR Pro`, case-sensitive (`-ceq`) |
| 11 | `WM_CLOSE` | posted, with timestamp |
| 12 | Native wait | `WaitForSingleObject` returned `WAIT_OBJECT_0` |
| 13 | `GetExitCodeProcess` | returned `BOOL` `TRUE` |
| 14 | **Literal exit code** | persisted literal integer **`0`**, obtained natively per §6 |
| 15 | stdout | captured and persisted, with SHA-256 and byte count |
| 16 | stderr | captured and persisted, with SHA-256 and byte count |
| 17 | Residual process | none, checked **both** by PID and by image path |
| 18 | Post-smoke SHA-256 | unchanged (§13) |
| 19 | Canonical handle closed only after evidence persistence | recorded, per §5.6 |

No criterion may be weakened, substituted, inferred, or waived by the executing session to manufacture a PASS.

---

## 13. Pre / post hash requirement

- Immediately **before** launch: recompute the canonical EXE's SHA-256 fresh, read-only, and persist it.
- Immediately **after** the smoke completes (including on FAIL): recompute the canonical EXE's SHA-256 fresh, read-only, and persist it.
- Required: `pre == post == a5e8bc4f80822860c183c032c803ff4223026025bbfa92d043d0effc8bf62dba`, size `2307259`.
- Any mismatch in either direction is **FAIL**. Do not rebuild. Do not substitute. Preserve the mismatch evidence and seek a new Work Order.

---

## 14. Evidence immutability and binding sequence

`IR-177` F-6 and `IR-178` §13 record that this is now the third consecutive cycle in which a reviewer examined fully mutable, Git-unbound evidence. This Work Order states the target sequence and, where the repository's current governance cannot deliver it, records the limitation rather than inventing a new authority model. **It does not worsen the existing position and does not expand the authority model.**

**Target sequence:** execution generates raw evidence → the execution record is created → an authorized `GOV-` reconciliation commits and immutably binds the evidence and execution records → the successor organization-independent review examines the Git-bound object.

**Recorded limitation.** This repository's established and consistently applied precedent (`ET-114-R1` §8 citing `IR-175` §3; `IR-176` F-3; `IR-177` F-6; `IR-178` §13; the `GOV-021`–`GOV-028` pattern) is that `evidence/et-XXX/` and execution records remain untracked at execution time and are committed later by a follow-on `GOV-` cycle that is itself gated on the successor review. Under that precedent, binding cannot precede the successor review without a new authority model, which this Work Order has no authority to create and does not create.

**Required within existing authority:**

- a complete SHA-256 **hash manifest** of every evidence file, produced at write time (§16), so the reviewer can reconcile hashes absent Git binding — the mechanism `IR-177` §4 used successfully;
- a deterministic **evidence inventory** listing every file the cycle is expected to produce, so an omission is detectable rather than invisible;
- an **execution record** stating plainly that its evidence is untracked and therefore not tamper-evident until the `GOV-` cycle, and telling its successor reviewer so explicitly;
- the follow-on `GOV-` cycle must commit, in one operation and without editing any of them in place: the `ET-114` execution record, the `ET-114-R1` execution record, this cycle's execution record, all evidence directories, and `IR-177` and `IR-178` alongside them.

No release decision may rely on unbound evidence as durable proof in the interim.

---

## 15. Correction of the prior root-cause diagnosis (additive only)

The `ET-114-R1` execution record §8 characterises the failure as a *"`.NET Process.ExitCode` capture anomaly"* reproduced *"under materially stricter instrumentation"*. `IR-177` §7.2 probes C and E refute that framing. The correction is mandated as follows and is **additive only**:

- **The original raw evidence is never rewritten.** No file under `evidence/et-114/smoke-remediation-20260817T122121Z/` or `evidence/et-114/build-20260817-192841/` may be edited, regenerated, repaired, or deleted. Backdating history so that it appears the root cause was known at the time is expressly prohibited.
- **The `ET-114-R1` execution record is not edited in place.** Its **FAIL verdict stands and remains valid**; the evidence supporting it is unimpeached.
- **`IR-177` is not edited.** Neither is `IR-178`, `IR-174`, `IR-175`, `IR-176`, `ET-114`, `ET-114-R1`, or `ET-114-R2`.
- The follow-on `GOV-` reconciliation must bind `IR-177` and `IR-178` alongside the `ET-114-R1` execution record and carry an explicit correction note stating that: (a) the prior root-cause diagnosis was incorrect; (b) the execution **result** FAIL remains valid and is unaffected; (c) no evidence is rewritten; (d) only the causal interpretation is corrected, to the §2 root cause; and (e) the "reproduced twice" framing is superseded — the two failures were one script bug executed twice, not independent corroboration.
- This Work Order does **not** itself perform that correction; it binds the requirement onto the future `GOV-` cycle.

---

## 16. Evidence requirements

New raw evidence goes under a **new** subdirectory, `evidence/et-114/smoke-remediation-r3-<UTC-timestamp>/`, sibling to and never overwriting `evidence/et-114/build-20260817-192841/`, `evidence/et-114/smoke-remediation-20260817T122121Z/`, or any other existing directory. No existing directory may be edited, deleted, merged into, or overwritten. The prior execution scripts (`run-smoke.ps1`, `preflight-r1.ps1`, `attempt-r1.ps1`) must not be modified; the R3 instrumentation must be new files.

### 16.1 Decoy preflight evidence (mandatory fields)

- explicit label `NON-LAUNCHING PREFLIGHT (DECOY) — SINGLE AUTHORIZED INVOCATION`;
- preflight script path and SHA-256, recorded before execution;
- shared-implementation identity (the routine of §11) and its SHA-256;
- decoy executable path and arguments;
- expected non-zero literal (`7`) and the reason it was chosen;
- `CreateProcessW` `BOOL` return and, on failure, `Marshal.GetLastWin32Error()`;
- canonical PID (`dwProcessId`);
- canonical handle source, declared as `PROCESS_INFORMATION.hProcess`, with acquisition timestamp and validity result;
- `GetProcessId(hProcess)` value and exact-equality result against the canonical PID;
- `WaitForSingleObject` result, as an explicit integer;
- `GetExitCodeProcess` `BOOL` return;
- actual literal exit code, with its recorded runtime type;
- exact-equality comparison result against `7`;
- every Win32 error encountered, with the API that produced it;
- `PASS` / `FAIL`;
- an explicit assertion that no process of the canonical EXE was created during preflight, verified by `Get-Process` by name and by path;
- an explicit assertion that this was invocation **1 of 1** and that no other decoy invocation occurred in the session.

### 16.2 WAR Pro attempt evidence (mandatory fields)

- authority chain (this Work Order, its independent review, and the prior chain);
- canonical artifact identity (Candidate `C` commit and tree, exact path, size, expected SHA-256);
- pre-launch SHA-256 and size, recomputed fresh;
- instrumentation identity (attempt script path and SHA-256, shared-routine SHA-256), recorded before execution;
- attempt-boundary state file, written `attempt_consumed: false` before launch and rewritten at consumption, with the consuming event named per §4;
- `CreateProcessW` `BOOL` return and, on failure, `Marshal.GetLastWin32Error()`;
- canonical PID;
- canonical handle source, declared as `PROCESS_INFORMATION.hProcess`, acquisition timestamp, validity result;
- `GetProcessId(hProcess)` ↔ canonical PID exact-equality result;
- HWND, HWND ↔ PID binding result, window title with case-sensitive comparison result;
- `WM_CLOSE` post result and timestamp;
- `WaitForSingleObject` result as an explicit integer;
- `GetExitCodeProcess` `BOOL` return;
- literal exit code with recorded runtime type;
- stdout and stderr files, byte counts, SHA-256;
- residual-process check by PID and by image path;
- post-smoke SHA-256 and size;
- canonical-handle `CloseHandle` result and the confirmation that it occurred only after evidence persistence;
- final result and, on FAIL, explicit machine-readable fail reasons;
- a **SHA-256 manifest** covering every file in the evidence directory, and a **deterministic evidence inventory** of every file the cycle was required to produce, with a present/absent result for each.

### 16.3 Non-overwriting reports (carried forward from IR-177 F-5)

Every report written by the execution session — including failure reports — must be a **new timestamped file**. Overwrite-in-place reporting is prohibited. Under §8.1 there is at most one decoy report per session; this clause guarantees that a failed one is durable rather than discarded.

---

## 17. Successor independent review requirement

This Work Order **must not be executed** by the session that authored it, and must not be executed at all until a **fresh, organization-independent review** of it has returned `Approved` or `Approved with Observation` with no blocking condition.

That reviewer must not: have authored this Work Order (this session did; it therefore cannot perform that review); perform, or later perform, the supplemental smoke authorized here; have transcript continuity, referenced-conversation continuity, or memory continuity with this session, the `ET-114` execution session, or the `ET-114-R1` execution session; or have already rendered any approval or rejection judgment on this Work Order.

**Review class:** organization-independent, read-only, pre-execution review of a Work Order — the same class on which `IR-174` reviewed `ET-114`, `IR-176` reviewed `ET-114-R1`, and `IR-178` reviewed `ET-114-R2`.

**Identifier:** derived fresh at authoring time, the highest occupied `IR-` identifier in the tracked tree is `IR-178`, and no `IR-179` path exists tracked, untracked, or anywhere in history — so by current precedent the next unoccupied identifier is `IR-179`. **This is a non-binding hint only.** No commit SHA for that review is predicted or encoded here, and no SHA of this Work Order's own future commit is referenced anywhere in this document. The reviewing session must freshly re-derive the next unoccupied `IR-` identifier from Git state at the time it begins.

Only after that review clears may a **separately independent execution session** carry out §8–§16.

---

## 18. Release boundary

This Work Order does not authorize, and **no outcome of executing it authorizes**: any release ZIP, signing, checksum publication, release notes or declaration, tag, push, GitHub Release, publication, readiness review, blocker discharge, `RR-005` release authorization, or any declaration that `v0.3.0` is released.

Even a full `PASS` on the R3 supplemental smoke means only: **remediation evidence for `IR-175` F-1 and `IR-177` F-1/F-2 is complete; successor independent review required.**

Governance state carried forward unchanged: `IR-175` F-1 remains open until an R3 PASS is independently reviewed; `RB-4`, `RB-9`, `RB-10`, `RB-11` remain **Standing**; `REQ-12214` remains `implemented (engineering-complete), release-unverified`; `RR-005` has not begun; tags in this repository are `v0.1.0` and `v0.2.0` only — **no `v0.3.0` tag exists**.

---

## 19. Explicit prohibitions

This Work Order does not authorize: any rebuild, re-derivation, re-freeze, re-link, or re-signing of Candidate `C`; any edit to `C`'s artifact-affecting tracked files; any edit to `desktop_app.spec`, packaging hooks, or build inputs; any PyInstaller invocation; any dependency installation or toolchain alteration; any edit to `ET-114`, `ET-114-R1`, `ET-114-R2`, `IR-174`, `IR-175`, `IR-176`, `IR-177`, or `IR-178`; any edit, repair, regeneration, or deletion of any existing `evidence/et-114/**` directory or any prior execution record; any modification of the prior execution scripts (`run-smoke.ps1`, `preflight-r1.ps1`, `attempt-r1.ps1`) — the R3 instrumentation must be new files, leaving the prior ones intact as evidence; more than one decoy preflight invocation; more than one supplemental smoke attempt; live editing of instrumentation during the execution session; a second exit-code capture path; any handle-acquisition mechanism other than `CreateProcessW`; ZIP creation; signing; checksum publication; release notes or declaration; readiness review; blocker discharge; tag; push; GitHub Release; publication; or any release authorization.

---

## 20. Acceptance conditions

1. A fresh organization-independent review (§17) evaluates this Work Order and clears it **before** any execution.
2. The decoy preflight (§8) is invoked **exactly once**, against `cmd.exe /c exit 7`, through the shared implementation of §11 with the identical redirection configuration, and returns the literal integer `7` by exact comparison. Any failure is a terminal STOP before any `WAR Pro.exe` launch, with no rerun of any kind.
3. The EXE identity preconditions (§10 item 4, §13) pass fresh before launch; a mismatch is a hard STOP with no rebuild and no substitution.
4. Exactly one supplemental smoke attempt occurs, bounded by §4, with no relaunch after consumption for any reason.
5. The canonical native handle is `PROCESS_INFORMATION.hProcess` from `CreateProcessW`, is the only handle used, is PID-bound by `GetProcessId`, and is retained unbroken through native wait, `GetExitCodeProcess`, and evidence persistence, being closed only afterwards (§5).
6. The literal integer `exit_code` is captured natively per §6 with validated wait result and validated API return — or the capture failure is honestly recorded as such, never fabricated as `0` and never inferred circumstantially.
7. All criteria in §12 are recorded; PASS requires every one of them.
8. Evidence is durably recorded per §16, with a complete SHA-256 manifest, a deterministic evidence inventory, and non-overwriting reports, without touching any prior evidence or execution record.
9. The additive diagnostic correction of §15 is carried into the follow-on `GOV-` cycle, with no rewriting of history and no edit to `IR-177`.
10. No ZIP, tag, push, release, publication, or blocker discharge occurs under this cycle.
