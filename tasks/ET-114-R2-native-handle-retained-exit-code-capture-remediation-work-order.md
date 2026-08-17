# ET-114-R2 Native-Handle-Retained Exit-Code Capture Remediation Work Order

| Field | Value |
| --- | --- |
| Date | 2026-08-17 |
| Form | `ET-114-R2` corrective cycle. Remediates the blocking findings of `IR-177` only. No change to Candidate `C`, to the build design, or to any acceptance criterion other than the mechanism by which the literal exit code is obtained. |
| Trigger | `IR-177` **Rejected — ET-114-R1 execution result FAIL upheld** (commit `cba9d0727a1af06411b348b211afea8b2c2c648c`); blocking findings **F-1** (literal `exit_code` still not captured; IR-175 F-1 not discharged) and **F-2** (the capture design prescribed by ET-114-R1 §5 is technically insufficient and would fail identically if re-run) |
| Governance anchor | `cba9d0727a1af06411b348b211afea8b2c2c648c` (IR-177 review commit; `HEAD` at the time this Work Order was authored) |
| Prior chain | `tasks/ET-114-v0.3.0-fresh-candidate-build-work-order.md` (`f6a1f82`) → `tasks/IR-174-…md` Approved with Observation (`8315dea`) → `tasks/ET-114-…-execution-record.md` (untracked) → `tasks/IR-175-…md` Rejected (`935bacc`) → `tasks/ET-114-R1-…-work-order.md` (`605519a`) → `tasks/IR-176-…md` Approved with Observation (`add5a41`) → `tasks/ET-114-R1-…-execution-record.md` (untracked) → `tasks/IR-177-…md` Rejected (`cba9d07`) |
| Prior execution objects | `tasks/ET-114-v0.3.0-fresh-candidate-build-execution-record.md`, `tasks/ET-114-R1-…-execution-record.md`, `evidence/et-114/build-20260817-192841/`, `evidence/et-114/smoke-remediation-20260817T122121Z/` — all untracked; **none** is edited, deleted, merged, overwritten, or superseded by this Work Order |
| Candidate `C` | `edc74af770ff8caa6371535fce778b0e0316c37e`, tree `d86e8eaeabb676b0dcf1212db870408255d86ef2` — unchanged; **not re-opened, not rebuilt** |
| Status | **WORK ORDER ESTABLISHED — ORGANIZATION-INDEPENDENT REVIEW REQUIRED BEFORE EXECUTION** |

---

## 1. Why this is `ET-114-R2`

### 1.1 Form derivation

Repository precedent (`ET-109-R1` §1, restated in `ET-114-R1` §1) distinguishes two corrective forms:

- an `-R<n>` suffix where the correction introduces **no new authority model, no new build procedure, and no new artifact**, and only repairs a narrow implementation/capture defect or binds already-reviewed material (`ET-048-R1`, `ET-051-R1`, `ET-061-R1`, `ET-066-R1`, `ET-082-R1`, `ET-106-R1`, `ET-109-R1`, `ET-114-R1`);
- a fresh sequential `ET-` number where the predecessor review rejected the work for a **substantive design defect requiring a new authority model or a new algorithm** (`ET-107`, `ET-108`, `ET-109`).

`IR-177` rejects the ET-114-R1 *execution record* for neither of the latter reasons. Its two blocking findings are:

- **F-1** — the mandatory literal-`exit_code` acceptance criterion is unsatisfied. This is the same open criterion as IR-175 F-1; it is not a new requirement.
- **F-2** — the *capture mechanism* prescribed by ET-114-R1 §5 is insufficient: object retention without **native handle retention** cannot succeed under output redirection. This is an implementation/capture defect inside an already-existing acceptance criterion, not a new authority model, not a new build procedure, and not a new artifact.

No authority model, candidate binding, build procedure, packaging input, or artifact changes in this cycle. The PID / HWND / title / `WM_CLOSE` / residual-process / pre-post-hash checklist inherited from `ET-114` §5 step 4 is reused unchanged, and the `ET-114-R1` §3 attempt-boundary construction is carried forward (§8 below). The `-R<n>` form is therefore correct, and `-R2` is the correct increment because `-R1` is occupied by the immediately preceding corrective cycle in the same `ET-114` chain.

### 1.2 Collision check (performed fresh at authoring time)

- `tasks/` contains **no** `ET-114-R2` file, tracked or untracked.
- `git log --all --name-only` returns **no** path containing `ET-114-R2` anywhere in repository history.
- No `-R2` identifier of any kind exists in this repository; this is the first. It extends the existing `-R1` precedent by one increment and creates no new naming convention.
- The highest tracked `ET-` identifier is `ET-114`. Taking `ET-115` instead would falsely signal a new design authority, contrary to §1.1.

### 1.3 Why not a `GOV-` document

`GOV-` documents in this repository (`GOV-013`, `GOV-020`, `GOV-021`–`GOV-028`) commit execution records and evidence for an already-closed cycle *after the fact*. They do not authorize new pre-execution work. This cycle is pre-execution. The `GOV-` cycle contemplated in §14 and §15 remains a separate, later, independently authorized step.

---

## 2. Verified root cause (binding)

This Work Order is bound to the root cause **as independently reproduced and recorded by `IR-177` §7.2**, and re-confirmed against the retained R1 script by this authoring session:

> The exit-code capture harness failed to retain a usable **native process handle** across redirected-process execution, while Windows PowerShell's Extended Type System converted the resulting property-access failure into `$null` instead of surfacing a catchable exception.

Concretely, verified fresh from `evidence/et-114/smoke-remediation-20260817T122121Z/attempt-r1.ps1`:

| Fact | Source | Verified |
| --- | --- | --- |
| Launch used `Start-Process -PassThru` **with** `-RedirectStandardOutput` / `-RedirectStandardError` | `attempt-r1.ps1` lines 62–63 | ✅ |
| The **same** `$proc` object was used for `WaitForExit(20000)`, `HasExited`, and `.ExitCode`; no `Dispose()`, no reassignment, no separate `Get-Process` | `attempt-r1.ps1` lines 142–159 | ✅ |
| No native handle (`.Handle` / `.SafeHandle`) was ever cached | `attempt-r1.ps1` — no such access anywhere in the file | ✅ |
| `.ExitCode` was read inside `try`, produced **no** exception, and yielded literal `$null` | `smoke-result-r1.json` — `exit_code: null`, `exit_code_capture_status: "capture_failed_non_integer"`, `exit_code_raw_value_type: "null"` | ✅ |
| The mandated `try/catch` was therefore inoperative | `IR-177` §7.2 probe D — PowerShell ETS swallows a throwing property getter and yields `$null`, even under `$ErrorActionPreference = "Stop"` | ✅ (accepted from IR-177; not re-probed by this session) |
| `.NET Process.ExitCode` itself is **not** defective | `IR-177` §7.2 probes C and E — the identical property returns the correct literal integer once the native handle is retained, or when redirection is dropped | ✅ (accepted from IR-177) |
| The original ET-114 harness carries the identical defect | `IR-177` §7.2 item 4 — `run-smoke.ps1` lines 30–31, 69–75, same pattern, same `null` | ✅ (accepted from IR-177) |

**Explicitly rejected characterizations.** The defect is **not**, and must not be described in any successor document as:

- a `.NET Process.ExitCode` platform anomaly;
- a PowerShell scheduling or timing race;
- an unknown environment issue;
- a property of `WAR Pro`, of the frozen build, of PyInstaller, or of the application's shutdown behaviour;
- an independent corroboration across two cycles — the two failures are **one script bug executed twice**.

**The operative consequence for this Work Order:** substituting native APIs alone does **not** fix the defect. A design that called `GetExitCodeProcess` on a handle that had already been released would fail identically. The mandatory requirement is **handle retention from creation**, of which the native call is the consumer. §5 and §6 are therefore written as a retention requirement first and an API requirement second.

---

## 3. Existing build-artifact reuse decision

**Reuse authorized. Rebuild prohibited.**

`IR-177` §8 and §11 find the defect entirely in the harness, the EXE unchanged across the R1 smoke, and its hash matching the ET-114-R1 §4 binding and IR-176's independently recomputed value: *"No rebuild is necessary, and none should be performed."*

Re-verified fresh, read-only, by this authoring session (no launch, no build, no write):

| Binding | Required value | Verified at authoring |
| --- | --- | --- |
| Candidate `C` | `edc74af770ff8caa6371535fce778b0e0316c37e`, tree `d86e8eaeabb676b0dcf1212db870408255d86ef2` | ✅ unchanged |
| Canonical build evidence identity | `evidence/et-114/build-20260817-192841/` (original; not re-created, not edited) | ✅ present |
| Exact EXE path | `C:\tmp\et114-edc74af-20260817-output\dist\WAR Pro\WAR Pro.exe` | ✅ present on disk |
| Exact EXE size | `2307259` bytes | ✅ `2307259` |
| Exact EXE SHA-256 | `a5e8bc4f80822860c183c032c803ff4223026025bbfa92d043d0effc8bf62dba` | ✅ `A5E8BC4F80822860C183C032C803FF4223026025BBFA92D043D0EFFC8BF62DBA` |
| R1 pre-launch == post-smoke hash | `pre_launch_hash_matches_expected: true`, `post_smoke_hash_matches_pre_launch: true`, `post_smoke_hash_matches_expected: true` | ✅ in `smoke-result-r1.json` |

**Prohibited under this Work Order:** any rebuild, re-derivation, re-freeze, re-link, or re-signing of Candidate `C`; any substitution of a different EXE, a copy, a rename, or a hard-link; any edit to `desktop_app.spec` or to packaging hooks; any dependency installation or toolchain alteration. A smoke FAIL is **never** grounds to rebuild.

---

## 4. Attempt-boundary definition (carried forward from ET-114-R1 §3, ambiguity removed)

`IR-177` §5 verified that the ET-114-R1 §3 boundary construction was implemented literally and worked exactly as designed, and §8 recommends carrying it forward unchanged. It is carried forward, with the residual margin cases stated explicitly so no execution session must exercise judgment.

**Rule (unchanged):** a canonical smoke attempt is consumed at, and only at, the instant a PID is successfully obtained for a process whose executable image path is exactly the canonical EXE bound by §3. Nothing before that instant consumes the attempt, no matter how many times repeated; the instant such a PID exists, the attempt is consumed irreversibly, no matter what happens afterward.

**Fail-closed margin resolution (new in R2, machine-observable):**

1. **Native process creation succeeded but the managed wrapper did not return** — attempt **CONSUMED**. Evidence that a process of the canonical image path was created is dispositive, regardless of whether the managed object reached the script.
2. **PID retrieval failed but a process of the canonical image path exists** — attempt **CONSUMED**. The `Get-Process`-by-path safety net inherited from `attempt-r1.ps1` lines 70–87 is retained and remains mandatory; it exists to *detect* consumption, never to authorize a relaunch.
3. **A native handle to a process of the canonical image path exists** — attempt **CONSUMED**, even if no PID, HWND, or managed object was obtained.
4. **The target is observably running** by any check (`Get-Process` by name+path, handle validity, window enumeration) — attempt **CONSUMED**.
5. **No process of the canonical image path can be shown to have been created** and every check returns negative — attempt **NOT consumed**; classify as `PREFLIGHT_LAUNCH_FAILURE_NOT_AN_ATTEMPT`, log fully, and STOP for reassessment under §9's re-entry rule.

**Governing principle:** any evidence that a process of the canonical EXE was created consumes the attempt. Managed-layer retrieval failure is **never** grounds for a relaunch. Where cases 1–4 and case 5 could both be argued, case 5 is unavailable — the boundary is fail-closed toward consumption.

**Explicitly not an attempt** (carried forward from ET-114-R1 §3 item 7, unchanged): script authoring, saving, parse/syntax validation; UTF-8/BOM encoding checks; literal-path and file-existence checks; SHA-256 re-hashing of the canonical EXE; Win32 P/Invoke function-loading checks; evidence-directory writeability checks; pre-existing-residual-process checks; and any process creation whose target is **not** the canonical EXE path — including the mandatory decoy preflight of §7, provided the decoy is not a copy, rename, or hard-link of the canonical artifact.

**No reclassification authority.** The executing session may apply this rule mechanically and may not reinterpret it. If a case arises that this section genuinely does not cover, the session must STOP and record the ambiguity rather than resolve it — the defect this chain has already corrected once.

---

## 5. Native process-handle retention requirement (mandatory — the core clause)

This is the requirement whose absence caused the ET-114-R1 failure. It is stated as a retention obligation, independent of which API consumes the handle.

1. **Acquisition.** At process creation the instrumentation must acquire a genuinely usable **native process handle** to the created process, by an explicitly declared mechanism. Any of the following are acceptable, provided one is named as canonical before launch:
   - `CreateProcessW` returning `PROCESS_INFORMATION.hProcess`;
   - `System.Diagnostics.Process.Handle` / `.SafeHandle`, read **immediately** after the launch call returns and cached into a script-scope variable;
   - `OpenProcess` against the launched PID with at least `SYNCHRONIZE | PROCESS_QUERY_LIMITED_INFORMATION`, called immediately after PID acquisition.
2. **Declaration of canonicity.** The instrumentation must declare, in the persisted evidence, **which single handle is the canonical exit-code handle**. If more than one handle is obtained, exactly one is canonical; the others are diagnostic only and may not satisfy any acceptance criterion.
3. **Retention window.** The canonical handle must be retained continuously and validly from process creation through **all** of: the `WM_CLOSE` post, process termination, the native wait, and native exit-code retrieval. Retaining the managed `System.Diagnostics.Process` object is **explicitly insufficient** and does not satisfy this clause.
4. **No premature release.** The canonical handle must not be disposed, closed, `CloseHandle`-d, garbage-collected, allowed to fall out of scope, or otherwise invalidated at any point before the exit code has been retrieved and persisted. Release, if performed at all, occurs only after persistence.
5. **PID binding.** The canonical handle's identity must be bound to the canonical launched PID and this binding recorded in evidence. Where `GetProcessId(hProcess)` or equivalent is available, it must be called on the canonical handle and must equal the launched PID; the comparison result is a recorded acceptance criterion. A handle that cannot be shown to refer to the canonical launched PID is not a valid canonical handle.
6. **Acquisition failure is terminal.** If the canonical handle cannot be acquired, or is acquired invalid (e.g. `INVALID_HANDLE_VALUE`, null, or a failed `OpenProcess` with its `GetLastWin32Error` recorded), the outcome is **FAIL**. It is not a retry condition; §4 governs whether the attempt was already consumed.

---

## 6. Native exit-code capture requirement (mandatory)

The canonical exit code must be obtained through the canonical native handle of §5, by the following sequence, with every step's result validated and persisted:

1. **Native wait** — `WaitForSingleObject(hProcess, <bounded timeout>)` or an equivalent native wait on the canonical handle.
2. **Wait-result validation** — the returned value must be recorded as an explicit enum/integer. `WAIT_OBJECT_0` is the only acceptable value for PASS. `WAIT_TIMEOUT`, `WAIT_ABANDONED`, and `WAIT_FAILED` (with `Marshal.GetLastWin32Error()` recorded) are each **FAIL**.
3. **Native retrieval** — `GetExitCodeProcess(hProcess, out uint exitCode)` on the same canonical handle.
4. **API return-value validation** — the `BOOL` return must be recorded. A `false` return is **FAIL**, with `Marshal.GetLastWin32Error()` recorded. A `true` return is a prerequisite for, and not a substitute for, the value check.
5. **Value persistence** — the `out uint` must be captured into a durable script variable and persisted to the evidence JSON as a literal integer, together with its recorded runtime type.
6. **`STILL_ACTIVE` guard** — a retrieved value of `259` (`STILL_ACTIVE`) is only acceptable if step 2 returned `WAIT_OBJECT_0`; otherwise it is ambiguous and is **FAIL**.

**PASS requires, literally and conjunctively:**

- `WaitForSingleObject(...) == WAIT_OBJECT_0`, **and**
- `GetExitCodeProcess(...) == success (BOOL true)`, **and**
- the persisted `exit_code` is a **literal integer equal to `0`**.

**Prohibited substitutions.** `exit_code == 0` may not be inferred from process absence, `HasExited`, empty stdout/stderr, Windows Event Log silence, `WM_CLOSE`-to-exit timing, residual-process checks, or any other circumstantial signal. Those remain permissible corroborating checks; none may substitute for the literal native value.

**`.NET Process.ExitCode` is demoted to diagnostic.** The instrumentation **may** additionally read `$proc.ExitCode` and record it as `exit_code_managed_diagnostic`, together with an agreement flag against the native value. It **must not** be the canonical source of truth, and a managed/native disagreement must be recorded as a finding. Per `IR-177` §7.2 probe E, with the handle retained the two are expected to agree; disagreement is a signal worth preserving, but the native value governs.

---

## 7. Error visibility requirement (mandatory)

The ET-114-R1 failure was silent because a throwing property getter was converted to `$null` by PowerShell's ETS, defeating the mandated `try/catch`. This Work Order therefore prohibits reliance on exception propagation anywhere on the canonical path.

- The canonical exit-code path must derive its success/failure exclusively from **explicit, directly inspectable values**: native `BOOL` return values, wait-result enums, `Marshal.GetLastWin32Error()`, handle validity checks, and explicit integer type/range tests.
- `try/catch` may be present as an additional safety net but may **never** be the sole detector of any failure on the canonical path. The Work Order records as governing fact that **PowerShell property-getter exceptions are not reliably catchable by `try/catch`**, so absence of a caught exception must never be read as success.
- Every one of the following is an unconditional **FAIL**, recorded with its own distinct status string, and none may be substituted, defaulted, coerced, or retried:
  - canonical handle null, invalid, or inaccessible;
  - `OpenProcess` / `CreateProcessW` returning failure;
  - `GetProcessId` mismatch against the canonical launched PID;
  - `WaitForSingleObject` returning `WAIT_FAILED`, `WAIT_TIMEOUT`, or `WAIT_ABANDONED`;
  - `GetExitCodeProcess` returning `false`;
  - a retrieved value that is `$null`, non-integer, or otherwise malformed;
  - `STILL_ACTIVE` without a `WAIT_OBJECT_0` wait result.
- **No defaulting.** No code path may initialize the persisted exit code to `0`, or to any integer, before retrieval. The persisted field must begin as an explicit not-captured sentinel and be assigned only from a validated retrieval. A `0` that could have originated from initialization rather than retrieval is inadmissible.

---

## 8. Mandatory end-to-end decoy preflight (before the attempt boundary)

`IR-177` F-4 found that the R1 preflight rehearsed thirteen mechanisms and **not** the one that had already failed, and that a decoy check would have caught the defect at zero attempt cost. Rehearsing the capture path end-to-end is therefore a mandatory hard check under this Work Order.

### 8.1 Decoy identity

- The decoy must be a benign, OS-provided binary — `C:\Windows\System32\cmd.exe` is the expected choice (the same class of decoy `IR-177` §15 used).
- The decoy must **not** be `WAR Pro.exe`, must **not** be the canonical EXE path, and must **not** be a copy, rename, or hard-link of the canonical artifact. Per §4, a decoy launch is explicitly **not** an attempt and does not consume the sole authorized WAR Pro attempt.

### 8.2 Required proof

The preflight must exercise, against the decoy, the **exact same** code path that will later be applied to the canonical EXE — the same handle acquisition, the same wait, the same retrieval, the same validation and persistence functions — including **output redirection configured identically to the real attempt**, since redirection is the condition under which the R1 design failed.

It must prove, and persist as evidence:

1. decoy launched;
2. canonical native handle acquired, with the acquisition mechanism and `GetProcessId`↔PID binding recorded;
3. native wait performed, with the wait result recorded;
4. `GetExitCodeProcess` called on the retained handle, with its `BOOL` return recorded;
5. a **known non-zero literal exit code** retrieved;
6. the retrieved value **exactly equals** the expected value (e.g. expected `7`, actual must be literal `7` — `cmd.exe /c exit 7`);
7. all of the above persisted, with the preflight script's own path and SHA-256 recorded.

### 8.3 Why the expected value must be non-zero

A decoy that exits `0` cannot distinguish a working capture path from an instrumentation bug that defaults, initializes, or coerces the result to `0` — precisely the class of false PASS this chain exists to prevent. Requiring a specific non-zero literal forces the instrumentation to demonstrate that it **transported a real value** end to end. A run in which the expected value is non-zero and the captured value is `0` is a **capture defect**, not a pass.

### 8.4 Preflight failure is a hard STOP

If any step of §8.2 fails, the executing session **must STOP before any launch of `WAR Pro.exe`**. The canonical EXE must not be launched. The attempt remains unconsumed. Evidence of the preflight failure must be preserved.

### 8.5 Re-entry rule after preflight failure — no live debugging

The following sequence is **prohibited**: decoy fails → edit the script in place → re-run → repeat until it passes → then launch WAR Pro.

- Instrumentation authoring, debugging, and iteration must be **complete before the execution session begins**. Free-form decoy experimentation belongs to the authoring/review phase, not to the execution session.
- The execution session may run only the **fixed, already-reviewed** preflight and attempt scripts, whose paths and SHA-256 values are recorded in the pre-launch evidence before anything is executed.
- The execution session is permitted **at most two** identical, unmodified re-runs of the reviewed preflight, solely to absorb transient environment noise, and only if every re-run writes a **new timestamped, non-overwriting** report (§9 item 4). Any preflight failure that is not cleared by those re-runs of the **unmodified** script is a terminal STOP for the session.
- If the reviewed instrumentation is found defective during the execution session, the session must STOP and record the defect. A corrected script requires a new Work Order and its own independent review before any execution — it may not be authored, patched, or executed under this authorization.

---

## 9. Supplemental smoke authorization — exactly one attempt

Exactly **one** new supplemental WAR Pro frozen-smoke attempt is authorized under this Work Order, bounded by §4, and only after **all four** of the following preconditions are satisfied and recorded:

1. **Independent review approval** — a fresh organization-independent review of this Work Order (§16) has returned `Approved` or `Approved with Observation` with no blocking condition.
2. **Decoy preflight PASS** — §8 satisfied in full, with the known non-zero literal matched exactly.
3. **Canonical EXE hash PASS** — the EXE's SHA-256 recomputed fresh immediately before launch and equal to `a5e8bc4f80822860c183c032c803ff4223026025bbfa92d043d0effc8bf62dba`, at size `2307259`. **Any mismatch: STOP — NO SMOKE.** Do not rebuild. Do not substitute. Preserve the mismatch evidence and seek a new Work Order.
4. **Instrumentation identity PASS** — the preflight and attempt scripts' paths and SHA-256 values are recorded before execution and are unchanged at launch time.

Once the attempt is consumed per §4:

- **no retry**, regardless of outcome;
- **no second launch** of the canonical EXE under any pretext;
- **no script edit followed by re-run**;
- **no rebuild**;
- **no artifact substitution**;
- the failure, if any, **must be preserved and recorded**, never concealed, coerced, or re-characterized.

Additional bounds carried forward: any failure strictly **before** the boundary is a preflight failure governed by §8.4/§8.5 and does not consume the attempt; any failure **at or after** the boundary is final for this authorization; the executing session has no authority to reclassify an event's position relative to the boundary beyond mechanically applying §4.

---

## 10. Target smoke acceptance criteria

PASS requires **all** of the following to hold. Any single failure yields FAIL for the whole cycle.

| # | Mandatory criterion | Required outcome |
| --- | --- | --- |
| 1 | Canonical EXE path | exactly `C:\tmp\et114-edc74af-20260817-output\dist\WAR Pro\WAR Pro.exe` |
| 2 | Pre-launch size | `2307259` bytes |
| 3 | Pre-launch SHA-256 | `a5e8bc4f…62dba`, recomputed fresh |
| 4 | Attempt count | exactly **1**, per §4 |
| 5 | PID | acquired and recorded |
| 6 | Canonical native handle | acquired per §5, mechanism declared, retention window honoured |
| 7 | Handle ↔ PID binding | canonical handle proven to refer to the canonical launched PID |
| 8 | HWND | found and recorded |
| 9 | HWND ↔ PID binding | `GetWindowThreadProcessId` bound PID == launched PID |
| 10 | Window title | exactly `WAR Pro`, case-sensitive (`-ceq`) |
| 11 | `WM_CLOSE` | posted, with timestamp |
| 12 | Native wait | `WaitForSingleObject` returned `WAIT_OBJECT_0` |
| 13 | `GetExitCodeProcess` | returned `BOOL` success |
| 14 | **Literal exit code** | persisted literal integer **`0`**, obtained natively per §6 |
| 15 | stdout | captured and persisted, with SHA-256 and byte count |
| 16 | stderr | captured and persisted, with SHA-256 and byte count |
| 17 | Residual process | none, checked **both** by PID and by image path |
| 18 | Post-smoke SHA-256 | unchanged (§11) |

No criterion may be weakened, substituted, inferred, or waived by the executing session to manufacture a PASS.

---

## 11. Pre / post hash requirement

- Immediately **before** launch: recompute the canonical EXE's SHA-256 fresh and persist it.
- Immediately **after** the smoke completes (including on FAIL): recompute the canonical EXE's SHA-256 fresh and persist it.
- Required: `pre == post == a5e8bc4f80822860c183c032c803ff4223026025bbfa92d043d0effc8bf62dba`.
- Any mismatch in either direction is **FAIL**. Do not rebuild. Do not substitute a different artifact. Preserve the mismatch evidence and seek a new Work Order.

---

## 12. Evidence requirements

New raw evidence goes under a **new** subdirectory, `evidence/et-114/smoke-remediation-r2-<UTC-timestamp>/`, sibling to and never overwriting `evidence/et-114/build-20260817-192841/` or `evidence/et-114/smoke-remediation-20260817T122121Z/`. Neither existing directory may be edited, deleted, merged into, or overwritten.

### 12.1 Decoy preflight evidence

- decoy binary path and arguments;
- expected literal exit code (non-zero) and the reason it was chosen;
- handle-acquisition mechanism and result, including `GetLastWin32Error` on failure;
- handle ↔ PID binding result;
- native wait result (explicit enum/integer);
- `GetExitCodeProcess` `BOOL` return;
- actual literal exit code retrieved, with its recorded runtime type;
- exact-equality comparison result against the expected value;
- overall `PASS` / `FAIL`;
- preflight script path and SHA-256;
- explicit label `NON-LAUNCHING PREFLIGHT (DECOY)` — distinct from the attempt record;
- an explicit assertion that no process of the canonical EXE was created during preflight, verified by `Get-Process` by name and by path.

### 12.2 WAR Pro attempt evidence

- authority chain (this Work Order, its review, and the prior chain);
- canonical artifact identity (Candidate `C`, path, size, expected SHA-256);
- instrumentation identity (attempt script path and SHA-256, recorded before execution);
- attempt-boundary state file, written `attempt_consumed: false` before launch and rewritten at consumption, with the consuming event named;
- PID;
- native handle acquisition evidence (mechanism, canonicity declaration, validity, `GetProcessId` binding);
- HWND, window title, HWND ↔ PID binding;
- `WM_CLOSE` post result and timestamp;
- native wait result;
- `GetExitCodeProcess` `BOOL` return;
- literal exit code with recorded runtime type;
- `exit_code_managed_diagnostic` and its agreement flag (diagnostic only, per §6);
- stdout / stderr files, byte counts, SHA-256;
- residual-process check by PID and by path;
- pre-launch and post-smoke SHA-256 and size;
- final result and, on FAIL, explicit machine-readable fail reasons;
- a SHA-256 manifest covering every evidence file in the directory.

### 12.3 Non-overwriting reports (remediates IR-177 F-5)

Every preflight run — including failures — must write a **new timestamped report file**. Overwrite-in-place reporting is prohibited, so that every pre-boundary attempt leaves a durable artifact.

---

## 13. Evidence immutability and binding sequence

`IR-177` F-6 records that this is the **third consecutive cycle** in which the reviewer examined fully mutable, Git-unbound evidence. This Work Order states the target sequence and, where the repository's current governance cannot deliver it, records the limitation rather than inventing a new authority model.

**Target sequence:**

1. execution generates raw evidence;
2. the execution record is created;
3. an authorized `GOV-` reconciliation commits and immutably binds the evidence and execution records;
4. the successor organization-independent review examines the Git-bound object.

**Recorded limitation.** This repository's established and consistently applied precedent (`ET-114-R1` §8 citing `IR-175` §3; `IR-176` F-3; `IR-177` F-6; the `GOV-021`–`GOV-028` pattern) is that `evidence/et-XXX/` and execution records remain untracked at execution time and are committed later by a follow-on `GOV-` cycle that is itself gated on the successor review. Under that precedent, **step 3 cannot precede step 4** without a new authority model, which this Work Order has no authority to create and does not create.

**What this Work Order does require, within existing authority:**

- the executing session must produce a complete SHA-256 manifest of every evidence file at write time (§12.2), so the reviewer can reconcile hashes even absent Git binding — the mechanism `IR-177` §4 used successfully;
- the resulting execution record must state plainly that its evidence is untracked and therefore not tamper-evident until the `GOV-` cycle;
- the successor review must be told, in the execution record, that it is reviewing mutable evidence, so the limitation is disclosed rather than assumed;
- the follow-on `GOV-` cycle must commit, in one operation and without editing any of them in place: the `ET-114` execution record, the `ET-114-R1` execution record, this cycle's execution record, all three evidence directories, and `IR-177` alongside them.

No release decision may rely on unbound evidence as durable proof in the interim.

---

## 14. Correction of the prior root-cause diagnosis (remediates IR-177 F-3)

The `ET-114-R1` execution record §8 characterises the failure as a *"`.NET Process.ExitCode` capture anomaly"* reproduced *"under materially stricter instrumentation"*. `IR-177` §7.2 probes C and E refute that framing. The correction is mandated as follows:

- **The original raw evidence is never rewritten.** No file under `evidence/et-114/smoke-remediation-20260817T122121Z/` or `evidence/et-114/build-20260817-192841/` may be edited, regenerated, repaired, or deleted. Backdating history so that it appears the root cause was known at the time is expressly prohibited.
- **The `ET-114-R1` execution record is not edited in place.** Its FAIL verdict stands and remains valid; the evidence supporting it is unimpeached.
- **The correction is additive.** The follow-on `GOV-` reconciliation must bind `IR-177` alongside the `ET-114-R1` execution record and must carry an explicit correction note stating that: (a) the prior root-cause diagnosis was incorrect; (b) the execution **result** FAIL remains valid and is unaffected; (c) no evidence is rewritten; (d) only the causal interpretation is corrected, to the §2 root cause; and (e) the "reproduced twice" framing is superseded — the two failures were one script bug executed twice, not independent corroboration.
- This Work Order does **not** itself perform that correction; it binds the requirement onto the future `GOV-` cycle.

---

## 15. Successor independent review requirement

This Work Order **must not be executed** by the session that authored it, and must not be executed at all until a **fresh, organization-independent review** of it has returned `Approved` or `Approved with Observation` with no blocking condition.

That reviewer must not:

- have authored this Work Order (this session did; it therefore cannot perform that review);
- perform, or later perform, the supplemental smoke authorized here;
- have transcript continuity, referenced-conversation continuity, or memory continuity with this session, the `ET-114` execution session, or the `ET-114-R1` execution session;
- have already rendered any approval or rejection judgment on this Work Order.

**Review class:** organization-independent review of a Work Order, on the same terms `IR-174` reviewed `ET-114` and `IR-176` reviewed `ET-114-R1`.

**Identifier:** by current precedent the next unoccupied review identifier is `IR-178` (`IR-177` is the highest occupied; no `tasks/IR-178*` path exists tracked or untracked at authoring time). **This is a non-binding hint only.** No commit SHA for that review is predicted or encoded here. The reviewing session must freshly re-derive the next unoccupied `IR-` identifier from Git state at the time it begins, exactly as `IR-175` §2 and `IR-177` §3 did for themselves.

Only after that review clears may a **separately independent execution session** carry out §8–§12.

---

## 16. Release boundary

This Work Order does not authorize, and **no outcome of executing it authorizes**: any release ZIP, signing, checksum publication, release notes or declaration, tag, push, GitHub Release, publication, readiness review, blocker discharge, `RR-005` release authorization, or any declaration that `v0.3.0` is released.

Even a full `PASS` on the R2 supplemental smoke means only: **remediation evidence for IR-175 F-1 and IR-177 F-1/F-2 is complete; successor independent review required.**

Governance state carried forward unchanged from `IR-177` §10: `IR-175` F-1 remains open until an R2 PASS is independently reviewed; `RB-4`, `RB-9`, `RB-10`, `RB-11` remain **Standing**; `REQ-12214` remains `implemented (engineering-complete), release-unverified`; `RR-005` has not begun; no `v0.3.0` tag exists.

---

## 17. Explicit prohibitions

This Work Order does not authorize: any rebuild or re-derivation of Candidate `C`; any edit to `C`'s artifact-affecting tracked files; any edit to `desktop_app.spec`, packaging hooks, or build inputs; any dependency installation or toolchain alteration; any edit to `ET-114`, `ET-114-R1`, `IR-174`, `IR-175`, `IR-176`, or `IR-177`; any edit, repair, regeneration, or deletion of either existing `evidence/et-114/**` directory or either prior execution record; any modification of the prior execution scripts (`run-smoke.ps1`, `preflight-r1.ps1`, `attempt-r1.ps1`) — the R2 instrumentation must be new files, leaving the prior ones intact as evidence; more than one supplemental smoke attempt; live editing of instrumentation during the execution session; ZIP creation; signing; checksum publication; release notes or declaration; readiness review; blocker discharge; tag; push; GitHub Release; publication; or any release authorization.

---

## 18. Acceptance conditions

1. A fresh organization-independent review (§15) evaluates this Work Order and clears it **before** any execution.
2. The decoy preflight (§8) passes end-to-end against a known **non-zero** literal, using the identical capture code path and identical redirection configuration; failure is a hard STOP before any `WAR Pro.exe` launch.
3. The EXE hash and size preconditions (§9 item 3, §11) pass fresh before launch; a mismatch is a hard STOP with no rebuild and no substitution.
4. Exactly one supplemental smoke attempt occurs, bounded by §4, with no relaunch after consumption.
5. A canonical native process handle is acquired at creation, declared canonical, PID-bound, and retained unbroken through wait and retrieval (§5).
6. The literal integer `exit_code` is captured natively per §6 with validated wait result and validated API return — or the capture failure is honestly recorded as such, never fabricated as `0` and never inferred circumstantially.
7. All criteria in §10 are recorded; PASS requires every one of them.
8. Evidence is durably recorded per §12, with a complete SHA-256 manifest and non-overwriting preflight reports, without touching any prior evidence or execution record.
9. The diagnostic correction requirement of §14 is carried into the follow-on `GOV-` cycle, additively, with no rewriting of history.
10. No ZIP, tag, push, release, publication, or blocker discharge occurs under this cycle.
