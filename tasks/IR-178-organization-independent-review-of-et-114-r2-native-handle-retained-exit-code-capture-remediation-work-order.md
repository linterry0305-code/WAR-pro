# IR-178 Organization-Independent Review of the ET-114-R2 Native-Handle-Retained Exit-Code Capture Remediation Work Order

| Field | Value |
| --- | --- |
| Date | 2026-08-17 |
| Reviewed object | `tasks/ET-114-R2-native-handle-retained-exit-code-capture-remediation-work-order.md` |
| Reviewing authority | `IR-177` §14 ("Next minimum step"); ET-114-R2 §15 (successor independent review requirement) |
| Review type | Organization-independent, read-only, pre-execution Work Order review. Not an execution, remediation-authoring, or release session. |
| Review `HEAD` | `818c715ab2f2467cd170813e9bdcd152f3d86468` |
| Verdict | **Rejected — blocking findings on the decoy retry policy and the native-handle acquisition clause** |

## 1. Independence gate (Phase 0)

Answered from this session's own state before any substantive content was read:

1. Authored the ET-114-R2 Work Order? **No.**
2. Participated in `IR-177`? **No.**
3. Performed the ET-114-R1 supplemental smoke execution? **No.**
4. Authored the ET-114-R1 Work Order / participated in `IR-176`? **No.**
5. Participated in the original ET-114 build/smoke? **No.**
6. Transcript continuity, referenced-conversation continuity, memory continuity, or prior approval/rejection on any of the above? **No** — this is a newly started session with no memory record of WAR Pro, ET-114, ET-114-R1, ET-114-R2, IR-174 through IR-177, or Candidate `C`. The session's own persistent memory index was checked and contains no entry referencing this repository or any ET-/IR-/GOV- identifier.

All six **No**. **Gate passed.** Every SHA, hash, verdict, and IR-number hint present in the initiating prompt (including the "next review is probably IR-178" hint) was treated as an unverified claim and independently re-derived from Git and from the repository content below.

## 2. Fresh repository baseline (Phase 1)

- Root: `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`.
- `HEAD`: `818c715ab2f2467cd170813e9bdcd152f3d86468` — `docs(et-114-r2): native-handle-retained exit-code capture remediation work order`.
- `HEAD` parent: `cba9d0727a1af06411b348b211afea8b2c2c648c` (the `IR-177` review commit). `HEAD` tree: `424bc5e61bc05c5ffdefc66b328fa63af7e4e344`.
- `git diff-tree --no-commit-id --name-status -r HEAD`: exactly one path, `A tasks/ET-114-R2-native-handle-retained-exit-code-capture-remediation-work-order.md`, 403 insertions, 0 deletions. **Pure documentation commit; adds ET-114-R2 and nothing else.**
- Staged tracked drift: none. Unstaged tracked drift: none (`git status --porcelain` filtered to non-`??` lines is empty). `git diff --check` and `git diff --cached --check`: both clean, no whitespace errors.
- Untracked paths: a large set of pre-existing build/vendor/evidence trees and prior-cycle task files (`.et096/`, `.et103/`, `evidence/et-091/` … `evidence/et-114/`, `packaging-preflight-20260817/`, and numerous `tasks/ET-0*` records) — all pre-existing per the repository's documented deferred-`GOV-`-binding precedent (§13 below), none created or touched by this review.
- `origin/main` = current fetch state shows local `main` **164 ahead, 0 behind**; nothing under review has ever been published. Remote: `https://github.com/linterry0305-code/WAR-pro.git`.
- Tags: `v0.1.0`, `v0.2.0` only. **No `v0.3.0` tag.**
- No `stash`, `reset`, `clean`, `restore`, or checkout of any kind was performed. No unsafe tracked drift was found, so no STOP condition under Phase 1 was triggered.

## 3. Review authority / derived IR ID (Phase 2)

- `tasks/IR-177-…-execution-record.md` (commit `cba9d07`, `HEAD^`) explicitly states in its own §14 "Next minimum step": author `ET-114-R2` with specific mandatory content, and requires "its own organization-independent review (`IR-178` by current precedent, to be re-derived freshly at that time)". `IR-177` is a formally rendered verdict (Rejected, with the FAIL upheld and blocking findings F-1/F-2), and its next-step section is the authority requiring an ET-114-R2 remediation. ET-114-R2 exists and states in its own header that it remediates exactly `IR-177` F-1 and F-2. **Remediation authority is established and matched.**
- `tasks/ET-114-R2-…-work-order.md` §15 independently states the same requirement in its own words and explicitly labels the `IR-178` figure "a non-binding hint only," instructing the reviewer to re-derive it fresh — which this review did, without relying on that hint.
- **Fresh ID derivation, performed independently of any hint:** `git ls-tree -r --name-only HEAD | grep -iE "IR-[0-9]+"` was enumerated in full; the highest occupied identifier in the tracked tree is `IR-177` (commit `cba9d07`). A search for `IR-178` by any casing, tracked or untracked (`git ls-tree` and `find . -iname "*IR-178*"`), returned **zero** matches anywhere in the working tree or Git history. **`IR-178` is confirmed unoccupied and is the correct next identifier for this review** — independently confirmed, not assumed from the prompt or from ET-114-R2's own hint (which happens to agree).
- **Naming precedent, derived fresh:** the two extant precedents for "review of an unexecuted `-R<n>` Work Order" are `IR-174-organization-independent-review-of-et-114-v0.3.0-fresh-candidate-build-work-order.md` and `IR-176-organization-independent-review-of-et-114-r1-exit-code-and-smoke-attempt-boundary-remediation-work-order.md`. This review's filename follows that pattern exactly: `IR-178-organization-independent-review-of-et-114-r2-native-handle-retained-exit-code-capture-remediation-work-order.md`.
- Authority and identifier are each unique and non-ambiguous; no STOP condition under Phase 2 applies.

## 4. IR-177 remediation scope coverage (Phase 3)

ET-114-R2 §1.1–§1.3 explicitly argues, and this review independently confirms from the diff (§2 above) and from cross-reading `IR-177`, that:

- Candidate `C` (`edc74af7…`, tree `d86e8eae…`) is **not** rebuilt, re-derived, or re-opened — §3 prohibits it explicitly and independently re-verified (§9 below).
- No new build procedure, packaging input, or artifact is introduced. The PID/HWND/title/`WM_CLOSE`/residual-process/pre-post-hash checklist from `ET-114` §5 step 4 is reused verbatim as §10 items 5, 8–11, 17–18.
- The `ET-114-R1` §3 attempt-boundary construction is carried forward and only its margin ambiguity is closed (§4, reviewed at §10 below) — this is exactly the class of correction `IR-177` §8 recommended carrying forward "unchanged" apart from the preflight gap.
- No expansion of release authority: §16 and §17 both explicitly re-state the full release prohibition list, matching `IR-177` §13 and the entire chain's release boundary.

**Conclusion: ET-114-R2 is a minimal, correctly-scoped `-R2` corrective cycle.** It does not smuggle in a new authority model, a new artifact, or an expanded release scope. No finding under Phase 3.

## 5. Root-cause accuracy (Phase 4)

`IR-177` §7.2–§7.3 (read in full by this review, §7 above) established, from five independent decoy probes on the same host, that: (a) the R1 harness never retained a native handle; (b) `.NET Process.ExitCode` is not itself defective — probes C and E return the correct literal once the handle is retained or redirection is dropped; (c) the `try/catch` in `attempt-r1.ps1` could never fire, because PowerShell's Extended Type System converts the getter's `InvalidOperationException` into `$null` rather than propagating it.

ET-114-R2 §2 restates this root cause and was independently spot-checked by this review against the raw script rather than trusted on citation:

- `evidence/et-114/smoke-remediation-20260817T122121Z/attempt-r1.ps1` lines 62–63 confirmed: `Start-Process -PassThru -RedirectStandardOutput … -RedirectStandardError …`.
- Lines 142–159 confirmed: the same `$proc` object is used for `WaitForExit`, `HasExited`, and `.ExitCode`; no `Dispose()`, no reassignment.
- A full-file grep for `.Handle`, `SafeHandle`, `OpenProcess`, `CreateProcessW` in `attempt-r1.ps1` returned **zero** matches — independently confirming ET-114-R2 §2's claim that "no native handle was ever cached."
- ET-114-R2 §2's "explicitly rejected characterizations" list (not a platform anomaly, not a timing race, not an application property, not independent corroboration) matches `IR-177` §7.3 and §11 verbatim in substance.

**Conclusion: ET-114-R2 accurately and non-speculatively restates `IR-177`'s root cause**, correctly distinguishing diagnostic inference (rejected) from directly reproduced fact (retained). No finding under Phase 4.

## 6. Native handle retention review (Phase 5) — the most important technical gate

§5 requires: a named canonical acquisition mechanism (one of `CreateProcessW`, `Process.Handle`/`.SafeHandle` cached immediately post-launch, or `OpenProcess` immediately post-PID); a single declared canonical handle; an unbroken retention window from creation through `WM_CLOSE`, termination, native wait, and retrieval; no premature release; and `GetProcessId` binding to the launched PID as a recorded acceptance criterion.

This is well-constructed for two of its three permitted mechanisms:

- **`OpenProcess`:** the "wrong PID" risk this review was specifically asked to check is closed by §5.5's mandatory `GetProcessId(hProcess) == launched PID` binding check, recorded as an acceptance criterion. A handle opened against the wrong PID would fail this check and the cycle would FAIL, not silently pass.
- **`CreateProcessW`:** `PROCESS_INFORMATION.hProcess` is the canonical, unambiguous native handle at the point of creation; no lifetime gap exists between acquisition and any other managed layer.

**Finding F-A (below) identifies a real gap in the third mechanism, `Process.Handle`.** §5.1 permits caching the raw `.Handle` IntPtr "into a script-scope variable," and §5.3–§5.4 require that "the canonical handle" not be disposed, closed, garbage-collected, or allowed to fall out of scope. But `.Handle` is not itself an independently-owned OS resource — it is the numeric value backed by the `Process` object's internal `SafeProcessHandle`. The *value* being retained in a script variable does not keep the *underlying kernel handle* open; that lifetime is owned by the `SafeProcessHandle`/`Process` object. If that owning object is disposed or garbage-collected before retrieval — which §5.3–§5.4 restrict for "the canonical handle" but do not explicitly extend to the object that actually owns it under this specific mechanism — the finalizer closes the same numeric value out from under the cached copy, and in a busy process table that value could subsequently be reissued to an unrelated kernel object (handle recycling) before `GetExitCodeProcess` is called on it.

This is exactly the class of risk this review was instructed to check ("若使用 `.Handle` / `.SafeHandle`，是否真的能保證 lifetime"), and it is real: the clause as written does not close it for the `.Handle` option specifically, even though the document is otherwise unusually careful about precisely this distinction (§5.3 explicitly states that retaining the *managed `Process` object* does not satisfy the *handle*-retention clause — but never states the converse requirement for the `.Handle` mechanism, that the managed object itself must also survive).

See **F-A** in §14 for the ranked finding.

## 7. Native exit-code capture review (Phase 6)

§6 requires, conjunctively for PASS: `WaitForSingleObject == WAIT_OBJECT_0`; `GetExitCodeProcess` `BOOL == true`; and a persisted literal integer `0`. Wait-result and API-return validation are both mandatory and explicitly enumerated (§6.2, §6.4), with `Marshal.GetLastWin32Error()` required on either failure path. The `STILL_ACTIVE` (259) guard (§6.6) is present, though it is largely redundant with §6.2 (any non-`WAIT_OBJECT_0` result is already an unconditional FAIL under item 2, so 259 could only be reached at all in the one branch where it is also accepted as non-disqualifying) — this is harmless double-layering, not a defect, and consistent with the document's generally defensive style. `.NET Process.ExitCode` is explicitly and correctly demoted to a diagnostic-only, non-authoritative signal (§6, final paragraph), with disagreement against the native value required to be recorded as a finding rather than silently discarded. No prohibited substitution path (process absence, empty stdio, event-log silence, timing) is left open as an alternate PASS route (§6, "Prohibited substitutions"). **No finding under Phase 6.**

## 8. PowerShell failure-visibility review (Phase 7)

§7 correctly generalizes `IR-177`'s central forensic finding (probe D: PowerShell's ETS swallows a throwing property getter into `$null`, defeating `try/catch` even under `$ErrorActionPreference = "Stop"`) into a standing prohibition: `try/catch` may be present as a secondary safety net but may never be the sole detector on the canonical path, and every canonical failure mode is required to have its own explicit, directly-inspectable status (`BOOL`, wait-result enum, `Marshal.GetLastWin32Error()`, explicit type/range test). §7's final paragraph — "No defaulting… a `0` that could have originated from initialization rather than retrieval is inadmissible" — closes the specific coercion risk that produced the original `null`-read misdiagnosis. **No finding under Phase 7.**

## 9. Decoy end-to-end preflight review (Phase 8)

§8.1 correctly identifies the decoy as a non-canonical, non-copy, non-hard-link OS binary (`cmd.exe`), consistent with the mechanism `IR-177` §15 itself used and which ET-114-R1 §7 already classified as not an attempt. §8.2 requires the decoy to exercise "the exact same code path" including "output redirection configured identically to the real attempt" — this directly targets the actual R1 root cause (redirection was the precondition for the defect) rather than a superficially similar but non-reproducing configuration. §8.3 explicitly reasons through why the expected value must be non-zero: a `0`-exiting decoy cannot distinguish a working capture path from a defaulting/coercing one, which is precisely the failure mode this whole chain exists to prevent. §8.4 makes any preflight failure a hard STOP before any `WAR Pro.exe` launch, with the attempt remaining unconsumed. **The end-to-end decoy design itself is sound and correctly targeted at the reproduced defect.** No finding on §8.1–§8.4 in isolation; the retry provision within the same section is treated separately below because it raises a distinct, more serious concern.

## 10. Decoy retry policy review (Phase 9) — the central concern of this review

§8.5 explicitly prohibits the worse pattern — edit-in-place-and-rerun ("decoy fails → edit the script in place → re-run → repeat until it passes → then launch WAR Pro" is named and forbidden) — and confines any permitted reruns to the *identical, unmodified, already-reviewed* script, capped at two, each writing its own non-overwriting timestamped report.

This review does not accept that framing as sufficient, and instead asked the four questions the task specifically posed:

1. **Why would two reruns ever be needed?** §8.5 offers only "solely to absorb transient environment noise" — a category that is never defined anywhere in the document (no example, no enumerated status code, no environmental signal that would qualify).
2. **Which failures are "environmental noise" vs. an instrumentation defect?** **Not specified anywhere.** No mapping exists from any of the explicit FAIL statuses enumerated in §7 (`WAIT_FAILED`, `WAIT_TIMEOUT`, `WAIT_ABANDONED`, `GetExitCodeProcess` returning `false`, a malformed retrieved value, `GetProcessId` mismatch, handle-acquisition failure) to "retriable" or "not retriable." Every one of them is silently eligible for the same two-rerun allowance under the current wording.
3. **Who has authority to decide a rerun is warranted, and under what rule?** The clause reads as unconditional permission ("the execution session may run… at most two…") rather than a judgment call gated on a diagnosed cause — which removes discretionary *classification* but replaces it with unconditional retry eligibility for *any* decoy failure, for any reason, with zero diagnostic requirement before the second or third run.
4. **Does this form `fail → retry → pass`, with the first failure absorbed as noise without investigation?** **Yes, exactly this**, and by the document's own design: run 1 may fail for any reason, including a genuine but non-deterministic native-handle timing defect; run 2 (byte-for-byte identical script) is then permitted to run; if it passes, §9 precondition 2 ("Decoy preflight PASS") is satisfied and the sole, non-repeatable `WAR Pro.exe` attempt proceeds — with no requirement anywhere in §8.5 or §9 to determine *why* run 1 failed before treating run 2's pass as dispositive.

The non-overwriting report requirement (§8.5, §12.3) is a genuine, valuable mitigation: the failed run's raw data is preserved and available to a *later* reviewer. But that is a forensic safeguard, not a decision-time safeguard — it does not stop the execution session from proceeding to the one-shot WAR Pro attempt on the strength of an unexplained pass-after-fail, at exactly the moment `IR-177` §7.2 demonstrated the underlying defect class (native-handle-retention timing under redirection) is capable of producing.

This is materially inconsistent with the document's own standard elsewhere. §4 ("No reclassification authority") explicitly strips the executing session of judgment on attempt-boundary margin cases and instead enumerates every case mechanically. §8.5 does the opposite for retry eligibility: it removes judgment about *whether* to retry (any failure qualifies, up to twice) but supplies no mechanical, pre-declared rule for what a "cleared" failure means beyond "the identical script eventually returned PASS" — silently treating recurrence-free success as proof of noise, which is precisely the unproven inference the task instructions warned against.

**This is a substantive governance defect, matching the task's own Phase 9 red flag ("fail → retry → pass" with "第一筆 failure被淡化").** It directly affects "decoy preflight validity" and "retry/no-retry semantics," both explicitly named in Phase 20 as verdict-determining. See **F-B** in §14.

## 11. Attempt boundary review (Phase 10–11)

§4 enumerates five machine-observable margin cases (native creation succeeded but managed wrapper didn't return; PID retrieval failed but the canonical image exists; a native handle exists with no PID/HWND; the target is observably running by any check; no evidence of creation at all), fail-closed toward consumption in every ambiguous case, and explicitly denies the executing session any reclassification authority — matching this review's independent read of `IR-177` §5's finding that the R1 boundary worked exactly as designed and should be carried forward with only its margin gaps closed. §9 additionally states unconditionally that once consumed there is no retry, no second launch, no script-edit-then-rerun, no rebuild, and no substitution "under any pretext." The decoy launch is explicitly and correctly excluded from attempt consumption (§4, "Explicitly not an attempt," and §8.1) provided it is not a copy/rename/hard-link of the canonical artifact — independently confirmed real by nothing in ET-114-R2 that would permit such a substitution. **No finding under Phase 10–11**, other than the retry-related concern already raised at §10 above, which pertains to the *decoy* attempt gate rather than the *target* attempt boundary itself.

## 12. Existing artifact reuse review (Phase 12)

§3 authorizes reuse and explicitly prohibits rebuild, re-derivation, re-freezing, re-linking, re-signing, or any substitution, copy, rename, or hard-link of Candidate `C`. This review independently re-verified, read-only, without launching anything:

| Check | Result |
| --- | --- |
| File exists at `C:\tmp\et114-edc74af-20260817-output\dist\WAR Pro\WAR Pro.exe` | ✅ present |
| Size | ✅ `2307259` bytes, matches §3's binding table exactly |
| SHA-256 (freshly recomputed by this review) | ✅ `a5e8bc4f80822860c183c032c803ff4223026025bbfa92d043d0effc8bf62dba` — matches §3, §9 item 3, and §11 exactly |

§9 item 3 and §11 both correctly make a fresh pre-launch hash mismatch an unconditional STOP with no rebuild and no substitution authorized. **The hash-mismatch stop rule is fail-closed as written.** No finding under Phase 12.

## 13. Evidence design and immutability review (Phases 14–15)

§12.1–§12.2 enumerate an evidence schema that, cross-checked field-by-field against this review's own understanding of what forensic reconstruction requires (mechanism, canonicity declaration, PID binding, wait result, API `BOOL`, literal value with runtime type, stdout/stderr hashes, residual checks, pre/post hash, manifest), is complete for both the decoy and the target attempt, and closes `IR-177` F-5 (non-overwriting preflight reports, §12.3) explicitly.

§13 discloses, rather than papers over, the standing limitation that evidence remains untracked and Git-unbound until a later `GOV-` cycle, cites the precise precedent chain (`ET-114-R1` §8, `IR-175` §3, `IR-176` F-3, `IR-177` F-6) that establishes this as consistently applied repository practice, and explicitly declines to invent a new authority model to close it — correctly recognizing that a Work Order lacks the authority to do so. It requires the manifest-hash reconciliation mechanism that `IR-177` §4 already used successfully as the interim mitigation, and requires the execution record to disclose the limitation to its own successor reviewer rather than assume it away. This is an **honest, non-worsening restatement of an already-accepted standing limitation** — Observation-level per this review's own instructions ("如果這是standing accepted limitation，可作 observation"), not blocking. No finding under Phase 15 beyond what ET-114-R2 already discloses.

§14's correction of the prior root-cause diagnosis is additive only: it does not touch either existing evidence directory, does not edit the ET-114-R1 execution record's FAIL verdict, and defers the actual correction to a future `GOV-` cycle rather than performing it now. **No finding under Phase 16.**

## 14. Ranked findings

### F-A — Decoy retry policy has no deterministic, pre-declared noise/defect classification rule (BLOCKING)

- **Severity:** Blocking.
- **Exact section:** ET-114-R2 §8.5, third and fourth bullets.
- **Evidence:** §8.5 permits "at most two identical, unmodified re-runs of the reviewed preflight, solely to absorb transient environment noise," with no definition of "transient environment noise," no mapping from any of §7's enumerated FAIL statuses to retriable/non-retriable, and no requirement to diagnose the cause of a failed run before a subsequent identical run is treated as dispositive.
- **Failure mode:** Run 1 of the decoy preflight fails for any reason — including a genuine, non-deterministic instance of the exact native-handle-retention timing defect this whole remediation chain exists to close. Run 2 (byte-identical script) happens to pass. Under §8.5 and §9 precondition 2 as written, this satisfies "Decoy preflight PASS" and authorizes the sole, non-repeatable `WAR Pro.exe` attempt to proceed, with the first failure preserved only as a forensic artifact for a later reviewer — never examined at decision time. This is the literal `fail → retry → pass` pattern, with the first failure absorbed rather than investigated.
- **Why substantive:** The rest of this Work Order (§4, "No reclassification authority") is unusually disciplined about removing exactly this kind of execution-time judgment from every other margin case in the document. §8.5 reintroduces it, silently, in the one place — decoy validity — that gates the entire sole-attempt authorization. It directly matches Phase 9's own definition of a governance defect this review was instructed to treat as substantive.
- **Minimum remediation:** Either (a) reduce §8.5 to exactly one canonical, unmodified decoy preflight run with a terminal STOP on any failure and no rerun allowance at all, matching the strictness of §4 and §9; or (b) if a rerun allowance is retained, replace "solely to absorb transient environment noise" with an exhaustive, pre-declared table mapping each of §7's specific FAIL statuses to "retriable" or "terminal," remove all execution-time judgment about *why* a run failed, and require every retry to record which pre-declared category applied — before this Work Order may be re-submitted for review.
- **Blocks execution:** Yes.

### F-B — §5.1's `Process.Handle` acquisition option does not bind the owning managed object's lifetime (BLOCKING)

- **Severity:** Blocking as worded, though avoidable by choosing either of the other two permitted mechanisms.
- **Exact section:** ET-114-R2 §5.1 (second bullet) and §5.3–§5.4.
- **Evidence:** §5.1 permits caching `System.Diagnostics.Process.Handle` (a raw `IntPtr`) "into a script-scope variable" as a canonical acquisition mechanism. §5.3–§5.4 require that "the canonical handle" not be disposed, closed, garbage-collected, or allowed to fall out of scope before retrieval, and explicitly state that retaining the managed `Process` object alone does not satisfy the *handle*-retention requirement — but nowhere state the converse: that under the `.Handle` mechanism specifically, the *owning* `Process`/`SafeProcessHandle` object must itself also be kept alive (undisposed, unreferenced-for-GC) for the same window, since it is that object — not the cached numeric value — that actually owns the OS resource's lifetime.
- **Failure mode:** An implementer following §5.1's `.Handle` option literally could cache the IntPtr, let the originating `Process` object go out of scope or be replaced, and have the finalizer close the same numeric handle value out from under the cached copy — potentially before `GetExitCodeProcess` is called on it, and in principle allowing the value to be reissued to an unrelated kernel object in between (classic handle-recycling hazard). Most realizations of this would fail closed (an invalid-handle error rather than a false PASS), but it could also produce a spurious FAIL on the sole non-repeatable target attempt for a purely instrumentation-side reason the Work Order was specifically written to eliminate.
- **Why substantive:** The document is demonstrably aware of the object-vs-handle distinction (§5.3's explicit carve-out) but does not close the gap for the one mechanism most likely to be reached for first, since it is the path closest to what the already-reviewed `attempt-r1.ps1` already does (`Start-Process -PassThru`).
- **Minimum remediation:** Either remove the `.Handle` option from §5.1 and require only `CreateProcessW` or `OpenProcess` (both of which are already correctly specified with no equivalent gap), or add an explicit clause requiring that whichever managed object backs the cached `.Handle` value must independently satisfy §5.3/§5.4's retention-window and no-premature-release requirements for the same window, with `GC.KeepAlive()` called on that object immediately after the final native use of the handle.
- **Blocks execution:** Yes, unless the executing session is independently instructed (outside this Work Order's own text) to use only `CreateProcessW` or `OpenProcess` — which the Work Order as written does not require.

### F-C — `STILL_ACTIVE` guard in §6.6 is redundant with §6.2 (Observation, not blocking)

- **Severity:** Observation.
- **Evidence:** §6.2 already makes any `WaitForSingleObject` result other than `WAIT_OBJECT_0` an unconditional FAIL. §6.6's guard on a `259` value therefore can only be reached in the one branch where it is also treated as non-disqualifying, making the clause logically inert rather than an added safeguard.
- **Failure mode:** None — this is harmless double-layering consistent with the rest of the document's defensive style, not a defect.
- **Minimum remediation:** None required; noted for the successor Work Order's authors as a possible simplification, not a blocking condition.

## 15. Verdict (Phase 20)

Two blocking findings (F-A, F-B) each independently satisfy a Phase-20 rejection category — F-A affects "decoy preflight validity" and "retry/no-retry semantics" directly; F-B affects "native handle correctness."

**Verdict = Rejected.**

This is not a rejection of the Work Order's overall design, which this review found unusually rigorous, correctly scoped, and substantively responsive to every blocking finding `IR-177` raised (§4–§13 above all closed without a new finding). It is a rejection of two specific clauses that reintroduce, in a narrower form, the same class of silent-failure risk this remediation chain exists to eliminate. Both are narrow, mechanical amendments — not a redesign — and do not require reopening Candidate `C`, the build, or any other section of this Work Order.

## 16. Review document and commit

- Path: `tasks/IR-178-organization-independent-review-of-et-114-r2-native-handle-retained-exit-code-capture-remediation-work-order.md`
- Exactly one file to be committed. No edit to ET-114-R2, to `IR-177`, or to any other prior tracked file. No evidence file created, edited, or touched.

## 17. Release authorization

**Not authorized by this review.** No ZIP, no tag, no push, no GitHub Release, no publication, no blocker discharge. This verdict does not change: `IR-175` F-1 remains open, `RB-4`/`RB-9`/`RB-10`/`RB-11` remain Standing, `REQ-12214` remains implemented/release-unverified, `RR-005` has not begun, no `v0.3.0` tag exists.

## 18. Next minimum step

Amend `ET-114-R2` §8.5 to remove undefined discretionary retry authority (adopt exactly-one-decoy-run-with-terminal-STOP, or supply a deterministic pre-declared retriable/terminal classification table keyed to §7's enumerated FAIL statuses) and amend §5.1 to either drop the `Process.Handle` acquisition option or explicitly bind the owning managed object's lifetime to the same retention-window and no-premature-release requirements as the handle itself. Re-submit the corrected Work Order for a fresh organization-independent review, with its own freshly re-derived IR identifier, before any execution session may act.

## 19. Explicitly not performed by this review

No launch of `WAR Pro.exe`. No decoy execution of any kind — the read-only SHA-256 recomputation of the existing canonical EXE (§12 above) and the read-only inspection of `attempt-r1.ps1` (§5 above) were the only filesystem operations against ET-114-related material, and neither created, launched, or modified a process. No smoke test. No build. No mutation of any evidence file. No edit to `ET-114-R2`, `IR-177`, or any other prior governance document. No `stash`/`reset`/`clean`/`restore`. No ZIP. No tag. No push. No GitHub Release. No publication. No blocker discharge. No release authorization.
