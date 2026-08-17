# IR-177 Organization-Independent Review of the ET-114-R1 Exit-Code and Smoke-Attempt-Boundary Remediation Execution Record

| Field | Value |
| --- | --- |
| Date | 2026-08-17 |
| Reviewed object | `tasks/ET-114-R1-exit-code-and-smoke-attempt-boundary-remediation-execution-record.md` (untracked at review time) and `evidence/et-114/smoke-remediation-20260817T122121Z/` (untracked at review time) |
| Reviewing authority | ET-114-R1 §9 (successor review must also cover the resulting execution record); ET-114-R1 execution record §15 |
| Review type | Organization-independent, read-only. Not an execution, remediation-authoring, or release session. |
| Review `HEAD` | `add5a41f7c1b970f35312a48be05696915f56d00` |
| Verdict | **Rejected — ET-114-R1 execution result FAIL upheld**, with the execution record's root-cause diagnosis materially corrected |

## 1. Independence gate (Phase 0)

Answered from this session's own state before any substantive evidence was read:

1. Authored the ET-114-R1 Work Order? **No.**
2. Participated in IR-176? **No.**
3. Performed the ET-114-R1 supplemental smoke execution? **No.**
4. Performed the original ET-114 execution? **No.**
5. Participated in IR-175? **No.**
6. Transcript continuity / referenced conversation / memory / prior verdict on any of the above? **No** — newly started session with no memory record of WAR Pro, ET-114, ET-114-R1, IR-174, IR-175, IR-176 or Candidate C.

All six No. **Gate passed.** All SHAs, hashes and verdicts asserted in the initiating prompt were treated as unverified hints and re-derived from the repository.

## 2. Fresh repository baseline (Phase 1)

- Root: `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`.
- `HEAD`: `add5a41f7c1b970f35312a48be05696915f56d00` — `docs(ir-176): organization-independent review of ET-114-R1 exit-code and smoke-attempt-boundary remediation work order`, authored 2026-08-17 20:15:34 +0800.
- Parent: `605519a7f52b681c92a4ef6fa34e6ec878c31721` (ET-114-R1 Work Order commit). Tree: `92066ea76a388cdb15f825fe059441df85b155be`.
- Staged drift: none. Unstaged tracked drift: none. `git diff --check`: clean.
- Untracked paths: 9,625 entries, all pre-existing build/vendor trees (`.et096/`, `.et098/`, `.et103/`, `wheelhouse/`, `.venv/`) plus the governance paths at issue (`tasks/ET-114-…-execution-record.md`, `tasks/ET-114-R1-…-execution-record.md`, `evidence/et-114/**`).
- `origin/main` = `e8e906e` (`docs(v0.2.0): prepare final release commit`); local `main` is **162 ahead, 0 behind**. Nothing under review has ever been published.
- Tags: `v0.1.0`, `v0.2.0` only. **No `v0.3.0` tag.**
- No `stash`, `reset`, `clean`, `restore`, or checkout of any kind was performed by this review.

## 3. Authority chain (Phase 2)

Walked freshly from Git, not from any document's self-description:

| Object | Location | State |
| --- | --- | --- |
| ET-114 Work Order | `tasks/ET-114-v0.3.0-fresh-candidate-build-work-order.md` | tracked; bound at `f6a1f82` |
| IR-174 | `tasks/IR-174-…-work-order.md` | tracked; `8315dea` |
| ET-114 execution record | `tasks/ET-114-v0.3.0-fresh-candidate-build-execution-record.md` | **untracked** |
| IR-175 | `tasks/IR-175-…-execution-record.md` | tracked; `935bacc` (Rejected; F-1/F-2 blocking) |
| ET-114-R1 Work Order | `tasks/ET-114-R1-…-work-order.md` | tracked; `605519a` |
| IR-176 | `tasks/IR-176-…-work-order.md` | tracked; `add5a41` (Approved with Observation) |
| ET-114-R1 execution record | `tasks/ET-114-R1-…-execution-record.md` | **untracked**, 12,950 bytes |
| Supplemental smoke evidence | `evidence/et-114/smoke-remediation-20260817T122121Z/` | **untracked**, 9 files |

Chain is intact and unbroken; IR-176 carries no blocking condition, so the execution was properly authorized.

**Next legal IR ID derived fresh:** highest existing is `IR-176`; `IR-177` is unoccupied in both the `HEAD` tree (`git grep` returns no match) and the working tree (no file matches `tasks/IR-177*`). This review is **IR-177**.

## 4. Evidence admissibility (Phase 3)

Nine files present in `evidence/et-114/smoke-remediation-20260817T122121Z/`. Every SHA-256 in `evidence-manifest-sha256.json` was independently recomputed by this review and **all eight manifest entries match exactly**, at matching byte lengths:

| File | Bytes | Manifest = recomputed |
| --- | --- | --- |
| `attempt-boundary-state.json` | 204 | ✅ `56610A14…7083` |
| `attempt-r1.ps1` | 9160 | ✅ `4D1DBF66…1ACE` |
| `pre-launch-record.json` | 1419 | ✅ `E16E821D…E1D7` |
| `preflight-r1-report.json` | 1620 | ✅ `EF6A0755…9CEB` |
| `preflight-r1.ps1` | 6273 | ✅ `05681B59…7A7C` |
| `smoke-result-r1.json` | 1864 | ✅ `20CEC7EF…EF2C` |
| `smoke.stderr.txt` | 0 | ✅ empty-file digest |
| `smoke.stdout.txt` | 0 | ✅ empty-file digest |

`evidence-manifest-sha256.json` itself (1348 bytes, `BE1E9D02…9119`) is necessarily not self-covered.

- The execution record **does bind** the evidence: it cites the directory, the manifest, the canonical EXE hash, PID, HWND, and all timestamps, and every one of those values is reproduced verbatim in the raw JSON.
- The evidence **remained mutable** throughout: no file is tracked in Git, no commit binds any of it, and the manifest carries no external anchor. Deferred `GOV-` binding is, however, this repository's documented and consistently applied precedent (ET-114-R1 §8 citing IR-175 §3; IR-176 recorded it as non-blocking observation F-3). The original ET-114 evidence directory is untracked on the same basis.
- The original `evidence/et-114/build-20260817-192841/` (12 files) is intact and was not merged into, edited, or overwritten by the R1 cycle.

**Admissibility conclusion:** the evidence is internally consistent, hash-verified, and sufficient to review the FAIL result. It is *not* independently anchored, so it is admissible under the same standing caveat previously accepted for this repository — no worse, and no better.

## 5. Attempt-count verification (Phase 4)

Reconstructed from evidence, not from the execution record's narrative:

| Claim | Verification |
| --- | --- |
| First preflight failed on UTF-8-no-BOM / PS 5.1 mojibake | **Unverifiable from evidence.** Only the *successful* `preflight-r1-report.json` (12:23:41.196Z) survives; no artifact of the failed run was retained. Narrative-only. |
| Scripts resaved with BOM | **Verified.** Both `attempt-r1.ps1` and `preflight-r1.ps1` begin `EF BB BF`. `preflight-r1-report.json` records `script_has_utf8_bom: true` and `script_utf8_decodes_without_replacement_char: true`. |
| Second preflight passed | **Verified.** `all_hard_checks_pass: true` across 13 hard checks. |
| No target process launched during preflight | **Verified structurally.** `preflight-r1.ps1` contains no process-creation call against the canonical EXE; its only process calls are `Get-Process -Id 999999` and a `Get-Process \| Where-Object { $false }` probe. `no_process_launched_by_this_script: true`. |
| Exactly one target launch occurred | **Verified structurally and consistent with all artifacts.** `attempt-r1.ps1` contains exactly one `Start-Process` against `$exePath`, on a straight-line path with no loop and an early `return` on every failure branch; `attempt-boundary-state.json` records one consumption (`PID_ACQUIRED_FROM_LAUNCH_CALL`, PID 22740) with `ambiguity_note: null`; `smoke-result-r1.json` records `safety_net_used: false` and the same PID; `pre-launch-record.json` records `attempt_count_before_launch: 0`. |

A repeated whole-script re-run would have silently overwritten these files, so "exactly one" is **consistent and unrebutted rather than cryptographically provable**. Nothing in the evidence suggests a second launch, and the timestamp span (pre-launch 12:24:15.706Z → launch 12:24:15.944Z → exit 12:24:17.059Z) is a single coherent ~1.4 s sequence.

**ET-114-R1 §3 attempt semantics: complied with.** The boundary rule was implemented literally (consumption at PID acquisition), the pre-boundary preflight failure correctly did *not* consume the attempt, and the §3 item-6 rule (post-boundary instrumentation failure is terminal, not retryable) was honoured — the exit-code capture failure was recorded, not retried.

## 6. Supplemental smoke verification (Phase 5)

Classified against raw `smoke-result-r1.json`, not the execution record's prose:

| Mandatory criterion | Raw evidence | Classification |
| --- | --- | --- |
| Canonical EXE path | `C:\tmp\et114-edc74af-20260817-output\dist\WAR Pro\WAR Pro.exe` | **PASS** |
| Size | `2307259` (pre and post) | **PASS** |
| Pre-launch SHA-256 | `A5E8BC4F…2DBA`, `pre_launch_hash_matches_expected: true` | **PASS** |
| PID | `22740`, obtained from the launch call | **PASS** |
| HWND | `593776`, `window_found: true` | **PASS** |
| HWND ↔ PID binding | `hwnd_bound_pid: 22740`, `hwnd_pid_matches_process_pid: true` (via `GetWindowThreadProcessId`) | **PASS** |
| Exact title `WAR Pro` | `title_exact_match: true` (`-ceq`, case-sensitive) | **PASS** |
| `WM_CLOSE` | `wm_close_posted: true` @ 12:24:16.967Z | **PASS** |
| Termination | `exited_within_timeout: true` @ 12:24:17.059Z, `has_exited_confirmed: true` | **PASS** |
| stdout | captured, 0 bytes, `E3B0C442…B855` | **PASS** |
| stderr | captured, 0 bytes, `E3B0C442…B855` | **PASS** |
| Residual process | `residual_process_by_pid: false`, `residual_process_by_path: false`, empty PID list | **PASS** |
| Post-smoke SHA-256 | `A5E8BC4F…2DBA`, matches pre-launch and expected | **PASS** |
| Attempt count | exactly 1 (see §5) | **PASS** |
| **Literal integer exit code** | `exit_code: null`, `exit_code_capture_status: "capture_failed_non_integer"`, `exit_code_raw_value_type: "null"` | **FAIL** |

`final_result: "FAIL"`, `fail_reasons: ["exit_code_not_captured:capture_failed_non_integer"]`. The script's own classifier (lines 205–220) is correct: `$pass` is set false solely by the exit-code guard, and no criterion was weakened, substituted, or inferred to manufacture a PASS.

## 7. Exit-code failure forensics (Phase 6) — central finding

### 7.1 What the retained evidence actually shows

`attempt-r1.ps1` lines 142–159 are unambiguous. The same `$proc` object returned by `Start-Process -PassThru` is used for `WaitForExit(20000)`, `HasExited`, and `.ExitCode`; there is no intervening `Get-Process`, no `Dispose()`, no reassignment, no separate handle. The record's claim set is therefore verified on the code:

| Execution-record claim | Verified? |
| --- | --- |
| Retained the same process object | **Yes** — single `$proc` throughout. |
| `WaitForExit()` completed | **Yes** — returned `true`. |
| `HasExited == true` | **Yes** — recorded. |
| `.ExitCode` accessed | **Yes** — line 151, inside `try`. |
| No exception | **Yes** — `capture_failed_non_integer`, not `capture_failed_exception`. |
| Returned value was not a well-formed integer | **Yes, and more precisely:** `exit_code_raw_value_type: "null"` proves the value was literally `$null`, not a wrongly-typed value. |

This rules out serialization defect (`ConvertTo-Json` never saw an integer), type-conversion defect (`-is [int]` was never the discriminator — `$null -ne $ec` failed first), stream/read race, process-object replacement, and premature disposal.

### 7.2 Independent reproduction — the execution agent's diagnosis is wrong

The execution record §8 characterises this as a *"`.NET Process.ExitCode` capture anomaly"* reproduced *"under materially stricter instrumentation."* This review declined to accept that diagnosis and tested the mechanism directly, using a decoy binary (`cmd.exe`) — a mechanism check that ET-114-R1 §7 explicitly classifies as **not an attempt**, and which touches neither the canonical EXE nor any evidence file. Host: Windows PowerShell **5.1.26100.9168**, identical to the execution host recorded in `pre-launch-record.json`.

| Probe | Configuration | Result |
| --- | --- | --- |
| A | `Start-Process -PassThru` **+ stdout/stderr redirection**, `WaitForExit(20000)`, then `.ExitCode` | `HasExited=true`, **no exception**, `.ExitCode` = **`$null`** |
| B | As A, plus a `.Refresh()` polling loop (mirrors the HWND poll) | **`$null`** |
| C | `Start-Process -PassThru`, **no redirection** | `.ExitCode` = **`7`** (correct) |
| D | `.ExitCode` on a *running* process | **no exception**, **`$null`** |
| E | As A, but `$p.Handle` cached before exit; native `WaitForSingleObject` + `GetExitCodeProcess` | native = **`11`** (correct); `.ExitCode` also = **`11`** |
| F1–F3 | Repeat of A, three times | **`$null`, `$null`, `$null`** |

Findings:

1. **The failure is 100 % deterministic (5/5) and is caused by output redirection combined with a non-retained native process handle** — not by anything about WAR Pro, the frozen build, PyInstaller, or a GUI application.
2. **Probe D explains the "no exception" observation.** `System.Diagnostics.Process.ExitCode` never returns `null` in .NET; it throws `InvalidOperationException`. Windows PowerShell's Extended Type System **swallows a throwing property getter and yields `$null`**, and does so even under `$ErrorActionPreference = "Stop"` — so the `try/catch` at lines 150–165 could never have fired. IR-175 §8B's and ET-114-R1 §5's shared inference — that a non-throwing path "most plausibly evaluated to an uninitialized/`null` value" — is the wrong conclusion drawn from a correct observation. The getter *did* throw; PowerShell hid it.
3. **Probes C and E prove `.NET Process.ExitCode` is not defective.** The identical property returns the correct code the moment the native handle is retained (or redirection is dropped). There is no ".NET anomaly" to work around.
4. **The original ET-114 harness has the identical defect.** `evidence/et-114/build-20260817-192841/run-smoke.ps1` lines 30–31 and 69–75 use the same `Start-Process -PassThru` + redirection pattern with no handle retention, and produced the same `"exit_code": null`. The two failures are not an independent corroboration of an environmental anomaly; they are **one script bug executed twice**.

### 7.3 Classification

**Script logic / implementation defect — specifically a native-handle-retention defect in the exit-code capture path — not a `.NET Process.ExitCode` platform anomaly.** The execution agent's diagnosis is rejected. Its *conduct*, however, was correct: it recorded the failure honestly, refused to coerce `null` to `0`, refused to infer a pass from other signals, and refused to retry.

## 8. Native remediation feasibility (Phase 7 — review only, nothing implemented)

- **A native mechanism would work.** Probe E confirms on this exact host that a handle retained from creation, waited with `WaitForSingleObject`, and read with `GetExitCodeProcess`, returns the literal integer exit code under the same redirection configuration that defeats the current design.
- **It removes the dependence on `.NET Process.ExitCode`** and, just as importantly, on PowerShell's exception-swallowing ETS layer: `GetExitCodeProcess` returns a `bool` success flag and an `out uint`, both directly inspectable, with `Marshal.GetLastWin32Error()` available on failure. The failure mode becomes observable rather than silent.
- **A minimal non-native fix also exists** and should be evaluated alongside it: cache `$proc.Handle` (or `$proc.SafeHandle`) immediately after launch, before the process can exit. Probe E shows this alone restores `.ExitCode`. Belt-and-braces (retain the handle *and* read the code natively, cross-checking the two) is the most defensible option for a single non-repeatable attempt.
- **The existing EXE may be reused.** Its SHA-256 is identical pre-launch and post-smoke (`A5E8BC4F…2DBA`) and matches the ET-114-R1 §4 binding and IR-176's independently recomputed value. The defect is entirely in the harness. **No rebuild is necessary, and none should be performed** — rebuilding would gratuitously discard the established Candidate `C` binding.
- **Another smoke launch requires new governance authorization.** ET-114-R1's authorization is spent: §3 item 6 makes post-boundary instrumentation failure terminal for that authorization, and §5 caps the cycle at exactly one attempt. A new Work Order (`ET-114-R2` by naming precedent) and its own independent review are prerequisites.
- **A prospective, fail-closed attempt boundary remains achievable.** The R1 boundary construction (`attempt-boundary-state.json` written `attempt_consumed: false` before launch, rewritten at PID acquisition, with a post-failure `Get-Process` safety net) worked exactly as designed and can be carried forward unchanged. What must change is the preflight: it must exercise the exit-code capture path end-to-end against a decoy binary — which ET-114-R1 §7 already permits — before the attempt boundary is crossed.

**None of this is authorized or performed by this review.**

## 9. Ranked findings

### F-1 — Literal exit code not captured (BLOCKING, upheld from IR-175 F-1)

- **Severity:** Blocking.
- **Evidence:** `smoke-result-r1.json` — `exit_code: null`, `exit_code_capture_status: "capture_failed_non_integer"`, `fail_reasons: ["exit_code_not_captured:capture_failed_non_integer"]`.
- **Failure mode:** A mandatory ET-114 §5 / ET-114-R1 §5 acceptance criterion is unsatisfied. The frozen build's clean-exit behaviour is therefore **unproven**, and IR-175 F-1 is **not** discharged.
- **Minimum remediation:** A new Work Order authorizing exactly one further supplemental smoke against the same unmodified EXE with a corrected capture mechanism (§9 F-2), plus its own independent review before execution.

### F-2 — The prescribed capture design is technically insufficient (BLOCKING, new)

- **Severity:** Blocking — this is the actual root cause and it is currently mis-recorded.
- **Evidence:** ET-114-R1 §5 requires only that the *process object* be "retained (not disposed or dereferenced)". Probes A/B/F show object retention is insufficient: with output redirection, the native handle is not retained and `.ExitCode` yields `$null` deterministically, 5/5. Probe D shows the mandated exception-handling clause is inoperative, because PowerShell swallows the getter's `InvalidOperationException`. Probes C/E show the property is sound once the handle is retained. `run-smoke.ps1` lines 30/69–75 carry the same defect.
- **Failure mode:** ET-114-R1 §5 was drafted against a misdiagnosis inherited from IR-175 §8B, IR-176 approved it, and the execution faithfully implemented a design that could not succeed. Re-running the same design produces the same `null` with certainty. Left uncorrected, an `ET-114-R2` written to §5's wording would burn a third non-repeatable attempt for nothing.
- **Minimum remediation:** The successor Work Order must mandate handle retention from creation (`$proc.Handle`/`SafeHandle` cached immediately post-launch) and/or native `GetExitCodeProcess` on that handle, and must require the preflight to prove the capture path returns a known non-zero literal from a decoy binary before the attempt boundary is crossed. It must additionally record that PowerShell property-getter exceptions are not catchable by `try/catch`, so a `$null` result must be treated as capture failure by explicit test — as `attempt-r1.ps1` correctly already does.

### F-3 — Execution record states an incorrect root cause (Non-blocking, must be corrected before `GOV-` binding)

- **Severity:** Non-blocking for the FAIL verdict; blocking for the accuracy of the permanent record.
- **Evidence:** Execution record §8 asserts a *"`.NET Process.ExitCode` capture anomaly"* reproduced *"under materially stricter instrumentation"*; §15 frames the open question as whether F-1 needs further work. Probes C and E refute the anomaly framing directly.
- **Failure mode:** If committed as written in the follow-on `GOV-` cycle, the repository would permanently record an environmental anomaly where an avoidable harness bug occurred, and the "reproduced twice" framing would lend false weight to the wrong hypothesis.
- **Minimum remediation:** The successor Work Order should require the `GOV-` cycle to bind this review alongside the execution record, so the corrected diagnosis travels with it. The execution record itself must **not** be edited by this review or retroactively rewritten.

### F-4 — Preflight validated every mechanism except the one that had already failed (Non-blocking, process)

- **Severity:** Non-blocking, but causally decisive.
- **Evidence:** `preflight-r1.ps1` performs 13 hard checks — parse, BOM, UTF-8, EXE hash/size, P/Invoke load, four writability checks, timestamps, `Get-Process` by ID and by path, HWND/title/`WM_CLOSE` helper availability. **None exercises exit-code capture.** ET-114-R1 §7 explicitly permits a decoy binary for exactly this purpose.
- **Failure mode:** The sole criterion that failed in ET-114 was the sole criterion the R1 preflight did not rehearse. A five-line decoy check would have caught F-2 at zero attempt cost.
- **Minimum remediation:** Make end-to-end capture-path rehearsal against a decoy binary a mandatory preflight hard check in any successor Work Order.

### F-5 — First preflight failure is narrative-only (Observation)

- **Severity:** Observation.
- **Evidence:** Execution record §5 describes a first preflight run that failed on UTF-8-no-BOM mojibake; only the successful 12:23:41.196Z report survives. `preflight-r1-report.json` is single-run and overwrite-in-place.
- **Failure mode:** A pre-boundary failure — the one class of event the boundary rules permit to be retried — left no artifact. The claim is plausible, self-consistent with the surviving BOM evidence, and against the executor's own interest to invent, but it is not independently verifiable.
- **Minimum remediation:** Successor preflights should write timestamped, non-overwriting report files so that every pre-boundary attempt is retained.

### F-6 — Evidence immutability / deferred binding (Observation, carried forward unchanged)

- **Severity:** Observation. Third consecutive cycle (IR-175 §3, IR-176 F-3, here).
- **Evidence:** Both `evidence/et-114/**` directories and both execution records are untracked; no Git object binds any of them; the manifest is unanchored.
- **Failure mode:** Between execution and `GOV-` binding, all evidence is silently mutable. This review found zero indication of tampering — all eight manifest hashes reconcile exactly — but absence of tampering is being asserted, not proven.
- **Minimum remediation:** Unchanged from IR-176 F-3 — close the window in the follow-on `GOV-` cycle, committing the ET-114 execution record, the ET-114-R1 execution record, both evidence directories and this review together, without editing any of them in place.

## 10. Verdict

The conditions the Work Order sets for upholding a FAIL are all met and independently verified: exactly one authorized attempt was consumed, every mandatory criterion except the literal exit code passed, the literal exit-code requirement failed, and no retry was authorized or performed.

**ET-114-R1 execution: Rejected / FAIL — upheld.**

This review **does not** downgrade the exit-code requirement to an observation. The requirement is mandatory under ET-114 §5 and ET-114-R1 §5, and the fact that the cause is now known to be a harness defect rather than product behaviour makes the criterion *more* tractable, not less binding — the frozen build's clean-exit behaviour still has no evidence behind it.

The executing session's **conduct** is commended without qualification: independence gate honoured, attempt boundary honoured under pressure, honest FAIL recorded, no coercion of `null` to `0`, no inference of a pass from the other passing signals, no retry, no rebuild, no reuse of the inadmissible `frozen-build-smoke-20260817-attempt1/`, no release action, no commit. Its **diagnosis** is rejected on the evidence (§7.2, F-3).

IR-175 F-1 remains open. `RB-4`, `RB-9`, `RB-10`, `RB-11` remain Standing. `REQ-12214` remains implemented, release-unverified. `RR-005` has not begun.

## 11. The precise technical question posed to this review

> Does the evidence show that the remaining defect is specifically the `.NET Process.ExitCode` capture mechanism, such that the minimum next remediation should replace that mechanism with native process-exit-code capture while reusing the same immutable EXE?

**Partly — and the distinction matters enough to change the successor Work Order.**

- **Yes** as to *localization*: the sole remaining defect is in the exit-code capture path of the smoke harness. It is not in the EXE, not in the build, not in PyInstaller, not in the application's shutdown behaviour, and not in any other acceptance criterion — all thirteen others passed.
- **Yes** as to *reusing the same immutable EXE*: pre- and post-smoke SHA-256 are identical and match the ET-114-R1 §4 binding. No rebuild is needed or warranted.
- **No** as to *`.NET Process.ExitCode` being the faulty component*. Probes C and E demonstrate on the identical host that the property returns the correct literal integer once the native process handle is retained. The defect is that the harness used `Start-Process -PassThru` with output redirection and never retained the handle — compounded by PowerShell's ETS silently converting the resulting `InvalidOperationException` into `$null`, which defeated the mandated `try/catch` and produced the misleading "no exception, yet not an integer" signature that has now been misread twice.
- **Therefore the minimum next remediation is handle retention, not merely mechanism substitution.** Native `WaitForSingleObject` + `GetExitCodeProcess` on a handle retained from creation is a sound and recommended way to achieve it, and has the additional virtue of surfacing failures explicitly instead of silently. But an `ET-114-R2` that swapped in native APIs while still allowing the handle to be released would fail identically. The successor Work Order must state the requirement as *handle retention from creation*, verify it in preflight against a decoy binary, and treat a `$null` read as capture failure by explicit test rather than by `try/catch`.

## 12. Review document and commit

- Path: `tasks/IR-177-organization-independent-review-of-et-114-r1-exit-code-and-smoke-attempt-boundary-remediation-execution-record.md`
- Exactly one file committed. No execution record, no evidence file, and no previously tracked file is included in the commit.
- No modification to ET-114, ET-114-R1, IR-174, IR-175, IR-176, either execution record, or either evidence directory.

## 13. Release authorization

**Not authorized by this review.** No ZIP, no tag, no push, no GitHub Release, no publication, no blocker discharge.

## 14. Next minimum step

Author `ET-114-R2` — a Work Order authorizing exactly one further supplemental smoke against the **same unmodified** canonical EXE (`A5E8BC4F…2DBA`), with:

1. the exit-code capture requirement restated as **native handle retention from creation** plus `GetExitCodeProcess` (and/or a handle-retained `.ExitCode`, cross-checked);
2. a mandatory preflight hard check proving the capture path returns a known non-zero literal from a decoy binary, before the attempt boundary;
3. the R1 attempt-boundary construction carried forward unchanged;
4. timestamped non-overwriting preflight reports;
5. a note that F-3's diagnostic correction must accompany the execution record into the `GOV-` cycle.

That Work Order then requires its own organization-independent review (`IR-178` by current precedent, to be re-derived freshly at that time) returning Approved or Approved with Observation with no blocking condition, before any execution session may act.

## 15. Explicitly not performed by this review

No launch of `WAR Pro.exe`. No smoke retry. No rebuild. No repair, edit, deletion, or regeneration of any evidence file. No modification to any execution script. No modification to ET-114-R1 or any prior governance document. No `stash`/`reset`/`clean`/`restore`. No release ZIP. No tag. No push. No GitHub Release. No publication. No blocker discharge. No release authorization. The only process creations performed were four short-lived `cmd.exe` decoy invocations in a scratch directory, used solely to characterize the exit-code capture mechanism — explicitly not an attempt under ET-114-R1 §7 — with their scratch files removed afterward.
