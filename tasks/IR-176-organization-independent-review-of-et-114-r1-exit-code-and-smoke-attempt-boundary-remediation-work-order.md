# IR-176 Organization-Independent Review of ET-114-R1 Exit-Code Capture and Smoke-Attempt-Boundary Remediation Work Order

| Field | Value |
| --- | --- |
| Date | 2026-08-17 |
| Reviewed object | `tasks/ET-114-R1-exit-code-and-smoke-attempt-boundary-remediation-work-order.md`, introduced by commit `605519a7f52b681c92a4ef6fa34e6ec878c31721` |
| Reviewed-object parent | `935bacc6f267e9a8625dad0e11a112ba2f6fee3d` (IR-175 review commit) |
| Commit subject | `docs(et-114-r1): exit-code capture and smoke-attempt-boundary remediation work order` |
| Formal verdict | **Approved with Observation** |

## 1. Independence gate

Answered from this session's actual state, not from the review request's assertions:

1. Did the reviewer author the ET-114-R1 Work Order? **No.**
2. Did the reviewer participate in the original ET-114 execution? **No.**
3. Did the reviewer perform IR-175? **No.**
4. Did the reviewer design/implement Candidate `C` source or packaging remediation? **No.**
5. Has the reviewer performed any supplemental smoke under this or any prior cycle? **No.**
6. Does the reviewer have transcript continuity, referenced-conversation content, prior-session memory, or a prior approval/rejection judgment for any of the above? **No** — this session's memory index contains no ET-114/ET-114-R1/IR-175/WAR Pro/Candidate-C record, and this is a newly started session.

Gate passed. All SHAs, verdicts, and the expected-`IR-176` identifier stated in the review request were treated as unverified hints only, pending independent re-derivation below.

## 2. Fresh repository baseline

- Root: `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill`; branch `main`.
- Pre-review `HEAD`: `605519a7f52b681c92a4ef6fa34e6ec878c31721` (`docs(et-114-r1): exit-code capture and smoke-attempt-boundary remediation work order`), parent `935bacc6f267e9a8625dad0e11a112ba2f6fee3d` (IR-175, Rejected), tree `d72096c0f29104a56f568a40ca16136844df65ac`.
- `git status --short`: no staged or unstaged changes to any tracked file. Only untracked (`??`) paths — pre-existing historical material (`evidence/et-091`…`et-103`, `evidence/et-114/`, `.et096/`, `.et103/`, `packaging-preflight-20260817/`, `wheelhouse/`, `tasks/ET-091`…`ET-102`, `tasks/ET-114-...-execution-record.md`, `tasks/IR-147-…`, `tasks/IR-156-…`). No tracked drift — the Phase 1 STOP condition does not apply.
- `git diff --check` and `git diff --cached --check`: both pass with no output.
- `origin/main` (`e8e906ec94ffb15f0606f0400c67a2b3685e8c35` at last fetch, 2026-08-17 19:25:42+08:00): local `main` is 161 commits ahead, 0 behind — unpublished-ahead only, no divergence. Confirmed via `git merge-base --is-ancestor origin/main HEAD`.
- Local tags: `v0.1.0`, `v0.2.0` only. No `v0.3.0` tag exists.
- `IR-176` independently confirmed unoccupied: exhaustive `git ls-tree -r HEAD --name-only` and working-tree `find`/`git status` search found no tracked or untracked path containing `IR-176` anywhere. Highest tracked `IR-` document is `IR-175`. The Work Order's own §9 hint (`IR-176`) is corroborated by this independent derivation, not relied upon for it.

## 3. Governance authority reconstruction

- The ET-114-R1 introducing commit (`605519a7...`) is a pure, single-file documentation commit: `git diff-tree --no-commit-id --name-status -r 605519a7...` shows exactly one path added (`tasks/ET-114-R1-...-work-order.md`, 146 insertions), no other file touched.
- Its parent is exactly `935bacc6...`, the IR-175 review commit (current pre-review `HEAD` at the time it was written) — confirmed by direct SHA comparison, not by trusting the Work Order's own citation.
- IR-175's committed verdict is independently re-read (§9 below) as **Rejected**, blocking on F-1 (exit code not captured) and F-2 (smoke-attempt boundary resolved unilaterally). ET-114-R1's stated trigger matches exactly.
- Naming-form precedent (§1 of the reviewed Work Order) was independently checked, not taken on faith: `tasks/ET-109-R1-...md` §1 and `tasks/ET-106-R1-...md` establish the cited distinction (an `-R1` suffix for corrections that introduce no new technical design vs. a new sequential number for corrections requiring a new authority model/algorithm), and `tasks/IR-164-...md` / `tasks/IR-168-...md` establish the cited reviewer-numbering precedent (a fresh sequential `IR-` number reviews an `-R1`-suffixed object; the review itself is not `-R1`-suffixed). Both citations are accurate and the `ET-114-R1` / `IR-176` naming choice is consistent with them.
- No `GOV-` document was substituted for a Work Order here; that form is precedented in this repository (`GOV-021`–`GOV-028`) for committing already-closed cycles after the fact, not for authorizing new pre-execution work, which is what this cycle is.

## 4. IR-175 finding remediation coverage

Independently re-read `tasks/IR-175-...md` in full (not summarized from the Work Order's characterization of it):

- **F-1 (Critical, Blocking — exit code `0` not captured).** ET-114-R1 §4/§5 authorizes exactly one supplemental, differently-instrumented smoke against the existing, unmodified, re-hash-verified artifact, with explicit new capture requirements (retained process handle, `WaitForExit()` strictly before `.ExitCode` read, no intervening separate-handle `Refresh()`/`Get-Process`, exceptions caught/logged/never coerced to `0` or silently discarded, literal `exit_code == 0` as the only PASS criterion — see §5 of this review for a substantive evaluation of whether this design actually closes the original gap).
- **F-2 (Critical, Blocking — smoke-attempt boundary resolved unilaterally).** ET-114-R1 §3 supplies a prospective, governance-authored definition (PID acquisition against the canonical EXE), explicitly scoped to not retroactively reclassify the original ET-114 dispute (which IR-175 left as a disclosed, unresolved ambiguity) and explicitly removing the executing session's authority to adjudicate this itself going forward (§7: "the execution session does not have authority to reclassify an event's position relative to the attempt boundary beyond mechanically applying §3"). This is the correct remedy for what IR-175 §6 identified as the actual defect — not that the session's classification was wrong, but that no authority had established the rule it applied.
- **F-3 (Medium, non-blocking — evidence untracked/uncommitted).** ET-114-R1 §8 explicitly preserves the original untracked evidence unedited and defers commit of both old and new evidence to a follow-on `GOV-` cycle, matching the pattern IR-175 itself accepted as non-blocking. See §7 of this review for a forward-looking note on this recurring.
- **F-4 and F-5 (Low, Observation).** Not blocking findings in IR-175; not independently re-litigated here as they impose no remediation obligation on this Work Order.

No finding IR-175 marked Blocking is left unaddressed by ET-114-R1's design as written. Whether the *design* is technically sufficient to reliably succeed is evaluated substantively below, not merely checked for the presence of a remediation clause.

## 5. Smoke attempt-boundary review (Phase 4)

**Rule reviewed (§3):** attempt is consumed at, and only at, the instant a PID is successfully obtained for a process whose image path is the exact canonical EXE; nothing before that consumes it; the instant it exists, consumption is irreversible regardless of outcome.

Independently examined the seven governing sub-answers against the underlying Win32/.NET mechanics:

1. **Is PID acquisition too late a boundary, i.e. can the target process actually be running before a PID is "obtained"?** For the ordinary case (`Start-Process -PassThru` or direct `Process.Start()`), the underlying `CreateProcess` Win32 call and the managed PID assignment are effectively the same synchronous event — there is no realistic window where the OS has created the target process but the calling code has not yet been handed a PID, *provided* the launch call returns normally. The genuinely narrow edge case is: native `CreateProcess` succeeds, but the managed wrapper (`Process.Start()`/`Start-Process`) throws *after* that success and *before* returning a `Process` object/PID to the harness (e.g., an out-of-memory or stream-setup failure while wiring up redirected stdout/stderr, which §4's binding table confirms is in use here). In that scenario the real target process would exist in the OS while no PID was ever "obtained" by the harness's own call chain.
2. **Does the rule fail open in that edge case?** No — but only because of item 2's explicit proviso, not because of item 3/4 read in isolation. §3 item 2 requires, before any pre-attempt failure may be classified as "not an attempt," that a `Get-Process`/PID check *affirmatively confirm no process of the canonical EXE exists afterward*. If the edge case above occurred, that check would find the real process running, so the "not an attempt" classification would not apply, and item 3's "the moment a PID *resolves* for that exact image path" is passive/observational language that does not require the PID to have come specifically from the launch call's own return value — a PID found via the mandatory post-failure `Get-Process` check equally satisfies it. Read as a system rather than a single sentence, the rule is fail-closed for this case.
3. **Is this made fully explicit in the text?** Not quite. Item 2's proviso is textually scoped to failures occurring "before any `CreateProcess` call targeting the canonical EXE succeeds" — which, read narrowly, does not obviously cover a failure that happens *after* native `CreateProcess` succeeds but *before* the harness's own PID capture completes. The safety net almost certainly still applies in practice (the mandatory `Get-Process` check specified in that item is not conditioned on which side of `CreateProcess` the preceding failure occurred), but the boundary text would benefit from generalizing that proviso explicitly to *any* harness failure prior to a logged PID, not only pre-`CreateProcess` ones.
4. **Does the rule prevent hidden relaunch/duplicate process?** Yes, unambiguously — §7 forbids any relaunch after consumption regardless of outcome, and requires a new Work Order for any further attempt.
5. **Is boundary failure fail-closed overall?** Yes, with the one textual-precision gap noted above (Finding F-2 below).

**Determination: not Defective. Ambiguous only at the margin** — the rule is substantively fail-closed as a system, but §3 item 2's proviso should be generalized to remove reliance on an implicit (rather than stated) reading for the post-`CreateProcess`-failure edge case.

## 6. Existing artifact reuse review (Phase 5)

Independently re-verified, read-only, no launch:

- `C:\tmp\et114-edc74af-20260817-output\dist\WAR Pro\WAR Pro.exe` exists, is `2307259` bytes.
- `sha256sum` of that file: `a5e8bc4f80822860c183c032c803ff4223026025bbfa92d043d0effc8bf62dba` — **exact match** to both the Work Order's §4 binding table and IR-175's independently recomputed value.

IR-175 §5 already independently confirmed the canonical build as PASS down to this same artifact hash, and this cycle touches neither the build nor Candidate `C`. Reuse is properly authorized: exact hash match, no rebuild, explicit hard-STOP-on-mismatch clause (§4) with no rebuild/substitution permitted on failure. **Approved**, no defect.

## 7. Exit-code capture design review (Phase 7)

This is the substantive core of the review. `evidence/et-114/build-20260817-192841/run-smoke.ps1` and `smoke-result.json` (both untracked, both independently read by this review) were examined directly, not merely summarized from IR-175's account.

**What the original script actually did** (lines 30–31, 69–75):

```
$proc = Start-Process -FilePath $exePath -WorkingDirectory $neutralCwd -PassThru `
    -RedirectStandardOutput $stdoutFile -RedirectStandardError $stderrFile
...
$exited = $proc.WaitForExit(20000)
$result.exited_within_timeout = $exited
if ($exited) {
    $result.exit_code = $proc.ExitCode
} else {
    $result.exit_code = $null
}
```

The recorded `smoke-result.json` shows `"exited_within_timeout": true` and `"exit_code": null` in the same record, with `wm_close_utc` and `exit_utc` roughly 56ms apart. **This is new, independently obtained fact this review contributes:** `$exited` was `true`, so the `if` branch (line 72, `$result.exit_code = $proc.ExitCode`) executed, not the `else` branch. Both IR-175 §8B and ET-114-R1 §5 describe the defect as "`$proc.ExitCode` was read... and most plausibly evaluated to an uninitialized/null value rather than throwing" — this review's direct read of the same JSON is consistent with that description (the `if` branch, which does read `.ExitCode`, is confirmed as the one taken) but narrows it: `$ErrorActionPreference = "Stop"` is set script-wide with no enclosing `try`/`catch` around line 72, and later fields (`residual_process_by_pid`, `post_exit_sha256`, `hash_unchanged`) are present in the final JSON — which is only consistent with either (a) no exception occurring at all (the property genuinely evaluated to a non-`0`, non-integer-serializable state PowerShell rendered as `null`), or (b) an exception whose propagation this review, like IR-175 F-5, cannot fully reconcile with `$ErrorActionPreference = "Stop"` and no `try`/`catch`. Both predecessor documents already flagged this exact tension (IR-175 F-5, Low, explicitly "does not change the bottom-line fact... but the stated cause should not be treated as confirmed"); this review's independent read of the raw JSON keeps that uncertainty exactly where IR-175 left it rather than resolving it — it does not confirm a new root cause, it rules out treating either predecessor's causal language as more than a plausible hypothesis.

**Does ET-114-R1 §5's remediation design adequately close this, given the root cause remains unconfirmed?**

- The design's core controls (retained handle, `WaitForExit()` strictly before `.ExitCode`, no intervening separate-handle `Refresh()`/`Get-Process`, thrown exceptions caught/logged/never coerced) are sound, targeted defensive engineering and represent a genuine improvement over the original (no `try`/`catch` existed at all).
- **Gap:** §5's exception-handling clause is framed around a *thrown* exception. Given this review's finding above that the original null most plausibly did **not** involve a thrown exception reaching that line, a literal re-implementation of "wrap the `.ExitCode` read in `try`/`catch`" may not even engage on a repeat of the same underlying condition, because there may be nothing to catch.
- **Why this does not block approval:** §5's PASS bar is a literal-value check (`exit_code == 0`), not "no exception occurred." §12 acceptance condition 3 requires the literal integer be captured *or* the capture failure be "honestly recorded as such (not fabricated as `0` and not inferred from circumstantial evidence)." A recurrence of `null` — whether from a caught exception or from a silent non-throwing anomaly — cannot satisfy `exit_code == 0` under either reading, so it cannot be mistaken for PASS regardless of whether the exception-handling clause specifically fires. Combined with §7's fail-closed one-attempt rule (any failure at/after the PID boundary is terminal, no retry, new Work Order required), the worst case if this gap is left unaddressed is a safely-recorded inconclusive result, not a false PASS or a governance breach.
- **Recommended (non-blocking) tightening:** the executing session's mandatory pre-launch instrumentation specification (already required by §5's "must specify, before launch") should explicitly add: any `.ExitCode` read that is not a well-formed integer — whether or not an exception was thrown — is treated identically to a caught exception (logged, recorded as capture failure, never coerced to `0` or `null`-as-pass). This closes the one path by which the original defect's silent character could repeat in a form the current exception-handling language does not literally cover.

Other Phase 7 checklist items:

- **Process creation mechanism / PID / HWND binding:** §5 correctly reuses the ET-114 §5 step 4 checklist verbatim (PID-bound HWND, exact-case title, residual-process check, pre/post hash) — no change needed, none of this was in dispute.
- **Asynchronous read / deadlock risk:** the original script redirects stdout/stderr to files (`-RedirectStandardOutput $stdoutFile -RedirectStandardError $stderrFile`), not to in-process pipes read via `StandardOutput.ReadToEnd()`. The classic `Process` class deadlock (parent blocks on `WaitForExit()` while a full pipe buffer blocks the child) does not apply to this file-redirection pattern. No finding.
- **Process object disposal timing / exception propagation / error evidence preservation:** all explicitly addressed by §5's requirements as written.

**Determination: not Defective as a governance/authorization matter (the literal-value PASS bar and honest-recording requirement are fail-closed regardless of root cause), but the design's diagnostic coverage has a real, evidence-grounded gap** (Finding F-1 below, Medium, non-blocking).

## 8. Non-launching preflight review (Phase 6)

§6's enumerated preflight items (script parseability/UTF-8, literal paths/existence, SHA-256, Win32 function *loading* only, output/logging writeability, process-query/HWND-helper *callability*) are all genuinely non-launching — none of them creates a process whose image is the canonical EXE, and §6 explicitly and separately labels the preflight record apart from the attempt record. No item indirectly launches the target. **Approved**, no defect.

## 9. Evidence persistence / immutability review (Phase 9)

This Work Order authorizes no execution and produces no new evidence itself — there is nothing mutable to review as evidence at this stage, so no immutable-binding-before-review defect exists *for this review*. The forward-looking concern is for whichever review evaluates the resulting execution record after supplemental smoke execution:

- §8 stages new raw evidence as untracked, to be committed together with the still-untracked original ET-114 evidence in a follow-on `GOV-` cycle — this is the same pattern IR-175 itself accepted (its own F-3, Medium, non-blocking) as established, precedented repository practice, not a new deviation introduced by this cycle.
- §9 correctly requires a *further*, separately independent review of the resulting execution record before any release-adjacent step, and that reviewer will face the identical mutable-evidence caveat IR-175 disclosed — re-hashing the EXE artifact is independently possible for that reviewer exactly as it was for this one and for IR-175, but the smoke JSON/log evidence itself will again be uncommitted at that review's time.
- This is disclosed, not concealed, and matches precedent; it is not, on its own, a blocking governance defect for *this* Work Order's approval, but the successor reviewer should not treat this recurrence as newly discovered — it is the same accepted trade-off, carried forward once more.

## 10. Successor authority review (Phase 10)

- §9 requires a review by a session that did not author the Work Order, will not perform the smoke, has no transcript continuity, and has not already judged this Work Order — this review satisfies all four independently (§1 above).
- §9 explicitly treats the `IR-176` hint as "not allocated by this document" and requires the reviewing session to freshly re-derive the next unoccupied identifier — this review did so (§2) and the derivation, not the hint, is what confirms `IR-176`.
- No self-approval, no future-SHA self-reference, no circular authority: the Work Order names a fixed, already-existing artifact and commit history; nothing in it depends on its own future state.
- §7's failure path is a genuine legal stop, not a forced retry: any failure at/after the PID boundary is terminal for this authorization, requires a new Work Order, and forbids the executing session from reinterpreting the boundary rule to manufacture a retry.

**Approved**, no defect.

## 11. Release boundary review (Phase 11)

§10 and §11 explicitly prohibit release ZIP, tag, push, GitHub Release, publication, blocker discharge, `RR-005` authorization, and any `v0.3.0` release declaration, even on a full supplemental-smoke PASS, and correctly restate the unchanged governance state (`RB-4/9/10/11` Standing, `REQ-12214` release-unverified). **Approved**, no defect.

## 12. Ranked findings

**F-1 (Medium, non-blocking).** ET-114-R1 §5's exit-code-capture remediation is framed around catching *thrown* exceptions, but this review's independent read of `smoke-result.json` (`exited_within_timeout: true` alongside `exit_code: null`) shows the original defect most plausibly did not involve a thrown exception at all — meaning a literal implementation of "catch and log exceptions" may not engage if the same underlying condition recurs. *Failure mode:* a repeat, undiagnosed silent `null` with no exception logged, which — while it cannot be mistaken for PASS, because §5/§12's literal `exit_code == 0` bar and honest-recording requirement are fail-closed regardless — would consume the sole authorized attempt without adding diagnostic value toward a future successful capture. *Why substantive:* it is grounded in this review's own direct reading of the raw evidence files, not inherited from either predecessor document's (already-flagged-as-uncertain) causal narrative. *Minimum remediation:* the executing session's mandatory pre-launch specification (already required by §5) should treat any non-well-formed-integer `.ExitCode` result — thrown or not — identically to a caught exception (logged, recorded as capture failure). *Blocks execution:* No — the literal-value PASS bar and §7's fail-closed one-attempt rule already prevent the worst-case outcome (false PASS) even absent this tightening.

**F-2 (Medium, non-blocking).** §3 item 2's `Get-Process` safety-net proviso is textually scoped to failures occurring "before any `CreateProcess` call... succeeds," leaving implicit (rather than stated) coverage for the narrow case where native process creation succeeds but the managed wrapper throws before returning a PID to the harness. *Failure mode:* a reader could, in that specific edge case, misapply item 2 narrowly and skip the mandatory post-failure `Get-Process` check. *Why substantive:* the rule is very likely still fail-closed as a system (item 3's "PID resolves" language does not require the PID to originate from the launch call itself), but this depends on reading §3 holistically rather than clause-by-clause. *Minimum remediation:* generalize item 2's proviso to require the `Get-Process`/PID confirmation check after *any* harness failure preceding a logged PID, not only ones preceding `CreateProcess` success. *Blocks execution:* No.

**F-3 (Low, Observation).** The evidence-immutability window IR-175 accepted as non-blocking (its own F-3) recurs identically for this cycle's new evidence; disclosed by §8, not a new deviation. *Blocks execution:* No.

**F-4 (Low, Observation).** Naming and authority-chain precedent citations in §1 and §9 were independently spot-checked against `ET-106-R1`, `ET-109-R1`, `IR-164`, and `IR-168` and found accurate. No defect; recorded as a verified-not-just-asserted fact.

## 13. Verdict

**Approved with Observation.**

No finding rises to a substantive defect affecting attempt counting, the no-retry guarantee, artifact identity, evidence admissibility, or independent-review authority. The one finding closest to touching exit-code correctness (F-1) does not block, because the Work Order's own literal-value PASS bar and honest-recording requirement are independently fail-closed against the specific failure mode F-1 describes, regardless of whether the recommended tightening is adopted before execution.

## 14. Explicitly Not Performed

This session did not perform: any build; any launch of `WAR Pro.exe`; any supplemental smoke; any mutation of `evidence/et-114/` or either execution record; any ZIP; any tag; any push; any GitHub Release; any publication; any blocker discharge; any modification to `ET-114-R1`, `IR-175`, `IR-174`, `ET-114`, Candidate `C`, `desktop_app.spec`, packaging hooks, runtime code, tests, or release documents. The canonical EXE was hashed on disk only, via `sha256sum`, and was never executed by this review.

## IR-176 path

`tasks/IR-176-organization-independent-review-of-et-114-r1-exit-code-and-smoke-attempt-boundary-remediation-work-order.md`

## Review commit

Recorded after this file is committed as exactly one local commit containing only this path, parented on the pre-review `HEAD` (`605519a7f52b681c92a4ef6fa34e6ec878c31721`). Not yet committed as of this document's authoring.

## ET-114-R1 execution authorization

**Authorized next** — for a separately independent execution session, not this review session. That session must, per ET-114-R1 §4's precondition, itself freshly re-verify the canonical EXE's SHA-256 before any launch, and is encouraged (non-blocking) to adopt F-1's and F-2's tightenings in its own pre-launch specification.

## Release authorization

**Not authorized by this review.** No ZIP, tag, push, GitHub Release, publication, blocker discharge, `RR-005` authorization, or `v0.3.0` release declaration was found to have occurred, and none is authorized here.

## Next minimum step

A separately independent execution session freshly re-verifies this repository's state, re-hashes the canonical EXE against `a5e8bc4f80822860c183c032c803ff4223026025bbfa92d043d0effc8bf62dba`, and then carries out exactly the one authorized supplemental smoke attempt per ET-114-R1 §3–§7, persisting evidence under a new `evidence/et-114/smoke-remediation-<UTC-timestamp>/` directory and a new tracked `tasks/ET-114-R1-...-execution-record.md` file, followed by its own separate organization-independent review before any release-adjacent step.

---

**IR-176 APPROVED WITH OBSERVATION — ET-114-R1 SUPPLEMENTAL SMOKE EXECUTION NEXT. NO RELEASE ACTION AUTHORIZED.**
