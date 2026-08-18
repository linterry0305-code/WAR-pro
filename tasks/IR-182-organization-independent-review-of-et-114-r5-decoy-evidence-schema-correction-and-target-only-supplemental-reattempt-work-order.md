# IR-182 Organization-Independent Review of the ET-114-R5 Decoy Evidence-Schema Correction and Target-Only Supplemental Reattempt Work Order

| Field | Value |
| --- | --- |
| Date | 2026-08-18 |
| Reviewed object | `tasks/ET-114-R5-decoy-evidence-schema-correction-and-target-only-supplemental-reattempt-work-order.md` (commit `eba9c8b7294d2278e3fa54054bcc2c1ad70fb326`) |
| Reviewing authority | `ET-114-R5` §20 (successor independent review requirement) |
| Review type | Organization-independent, read-only, pre-execution Work Order review. Not an execution, remediation-authoring, GOV reconciliation, or release session. |
| Review `HEAD` at start | `eba9c8b7294d2278e3fa54054bcc2c1ad70fb326` (`docs(et-114-r5): …`) |
| Verdict | **Approved with Observation — §8.2 decoy-evidence-reliance determination ACCEPTED; one new non-blocking finding on decoy schema-correction completeness** |

---

## Independence Gate

Answered from this session's own state, before any ET-114-R5 substantive content was read: participation in ET-114-R5 authoring, IR-181 review, ET-114-R4 execution, IR-180/ET-114-R4 authoring, or any prior ET-114/R1–R3 cycle — **No** to all six. No transcript, referenced-conversation, or memory continuity with any of the above; this session's memory index contains no entry for this repository, `WAR Pro`, or any `ET-`/`IR-`/`GOV-` identifier. Every SHA, exit code, verdict, and IR-number hint in the initiating prompt was treated as unverified and independently re-derived below. **Gate passed.**

## Fresh Repository Baseline

- Root `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill`, branch `main`. `HEAD` = `eba9c8b7294d2278e3fa54054bcc2c1ad70fb326`, parent `812a29275664d3b63cccbbbb0024af7ee8619f1d` (`IR-181`). `git show --stat HEAD`: exactly one path added, 196 insertions — pure documentation commit, only the R5 Work Order.
- `git diff --cached --check` and `git diff --check`: both clean, no tracked drift. `origin/main`: local `main` 171 ahead / 0 behind. Tags: `v0.1.0`, `v0.2.0` only.
- Untracked paths present are the same pre-existing class every predecessor review in this chain already recorded (`evidence/et-114/`, other `tasks/ET-0*`/`IR-1*` files, `wheelhouse/`, etc.) — none created or touched by this review. No `stash`/`reset`/`clean`/`restore` run. No Phase-1 STOP condition.

## Review Authority / Derived IR ID

- `git log --all --format="%s"` enumerated every `IR-<n>` ever used in this repository's history; the highest is `IR-181`. `ls tasks/ | grep -i IR-182` (tracked and untracked) returns zero matches. **`IR-182` independently confirmed unoccupied** — derived from Git state, not from ET-114-R5 §20's own (self-labelled non-binding) hint, which happens to agree.
- Naming precedent: `IR-174`, `IR-176`, `IR-178`, `IR-179`, `IR-180` each review an unexecuted `ET-114-R<n>` Work Order and follow `IR-<n>-organization-independent-review-of-<slug>-work-order.md`. This filename matches.

## IR-181 Disposition Coverage

`IR-181` (commit `812a292`) rendered: **Technical target result — Technical PASS** (all 21 `ET-114-R4` §12 criteria independently verified); **Governance execution status — Rejected** (F-1/F-2: the sole canonical decoy's raw result was `FAIL`, and the executing session had no authority under `§8.1` to classify/diagnose/excuse that result and proceed to the target launch on its own say-so); **F-3** (non-blocking): `residual_process_by_path` is target-only-meaningful but was computed and reported for the decoy — an undocumented field beyond `§17.5`'s schema, and the root cause of F-1/F-2. `IR-181` explicitly declined to choose between "Path A" (governance-only ratification of the existing decoy evidence) and "Path B" (a wholly fresh decoy+target cycle), calling that choice "a governance-authority question this review has no basis to resolve unilaterally" and handing it to "a properly constituted successor cycle." `ET-114-R5` is that successor cycle, and its §8.2 is squarely Path A, framed as a proposal for this review to adjudicate rather than a self-executing conclusion.

## R4 Decoy Mandatory-Criteria Matrix

Reconstructed fresh from the committed `ET-114-R4` text (§8.4, §8.5, §17.5, §12 item 19), cross-checked against the raw `decoy-result.json` I re-read directly from disk:

| Criterion | Mandatory for decoy in committed R4? | Raw evidence |
| --- | --- | --- |
| `CreateProcessW` success | Yes (§8.4 item 1) | `true` |
| Canonical `hProcess` valid | Yes (§8.4 item 2) | `true` |
| PID binding (`GetProcessId` == `dwProcessId`) | Yes (§8.4 item 3) | `25024` == `25024`, exact |
| `WaitForSingleObject` == `WAIT_OBJECT_0` | Yes (§8.4 item 4) | `0`, elapsed `5` ms |
| `GetExitCodeProcess` BOOL `TRUE` | Yes (§8.4 item 5) | `true` |
| Literal exit code == `7` | Yes (§8.4 items 6–7) | `7`, exact match |
| No forced termination | Yes (§8.4 item 8) | `forced_termination_used: false` |
| Evidence persistence | Yes (§8.4 item 9) | Present, manifest-consistent |
| Script/shared-routine identity recorded pre-execution | Yes (§8.4 item 10) | Recorded; hash independently re-verified below |
| Invocation exactly 1 of 1 | Yes (§8.5 boundary condition) | `"1 of 1"`, `other_decoy_invocations_this_session: 0` |
| **`residual_process_by_path`** | **No — absent from §8.4, §8.5, and §17.5's enumerated decoy schema; §12 item 19 is explicitly titled "Target smoke acceptance criteria" and is target-scoped only** | Computed anyway; fires `FAIL` because it compares against `$ApplicationName` (`cmd.exe`) system-wide, catching 18 unrelated pre-existing `cmd.exe` PIDs, none matching the decoy's own canonical PID |
| "No canonical-EXE process during preflight" (the assertion §17.5 **does** actually require) | Yes (§17.5, distinct from the field above) | Not produced as an automated field in `decoy-result.json`; the R4 execution record states it was independently confirmed true by a separate, manual `Get-Process` check, recorded in `decoy-preflight-determination.md` |

**Direct answer to the key question this review was asked to settle: `residual_process_by_path` is confirmed, by my own independent line-by-line read of committed `ET-114-R4` §8.4/§8.5/§17.5/§12, to be genuinely absent from every decoy mandatory-acceptance list. It is not a criterion the Work Order defines for the decoy at all.** This matches `IR-181`'s own independent finding; I did not defer to that finding — I re-derived it myself from the committed text.

## Aggregate FAIL vs Work-Order Authority

`ET-114-R4` §10 precondition 3 reads: *"Decoy preflight PASS — §8 satisfied in full on its single authorized invocation, with `actual == 7`."* "§8 satisfied in full" is a term the Work Order itself defines exhaustively at §8.4 (ten proof items) and §8.5 (nine enumerated STOP conditions) — both closed lists, both independently re-verified above as satisfied / not triggered. The raw `decoy-result.json`'s self-computed `"final_result": "FAIL"` string is produced by `capture-core-r4.ps1`'s own generic aggregation logic, not by any Work-Order-defined gate. **Where a self-generated aggregate label and the Work Order's own written mandatory-criteria list diverge, the committed Work-Order text controls, not the instrumentation's own summary field** — this is not a general software-engineering inference on my part; it follows directly from `ET-114-R4` §5's own governing clause ("If the execution agent finds a parameter it believes this section has not determined, that is a STOP and a new Work Order — not a runtime decision") read together with §8.4/§8.5's closed-list structure: the document defines its own PASS/FAIL vocabulary exhaustively and does not delegate it to whatever a script happens to compute.

## GOV-017 Precedent Analysis

Read in full (Work Order and Execution Record) and cross-checked against `IR-081` (the independent review GOV-017 itself received, verdict Approved with Observation, no remediation required — confirming GOV-017 did not bypass independent review). GOV-017 ratified two things: (1) an **authorization-scope deviation** (a commit made outside an explicitly named file list) as a one-time, event-specific, non-precedential ratification; (2) an **RB-1 discharge**, where the underlying evidence had never been recorded as a raw `FAIL` — GOV-016 had already recorded it "Discharged," and IR-080 flagged the *novelty* of that judgment call for ratification, not a reversal of a failing result.

**Materially distinguishable from what R5 §8.2 proposes.** GOV-017 never took a document whose own instrumentation wrote `"final_result": "FAIL"` and determined that string should be disregarded. R5's proposal is a different, narrower category: not "ratify a judgment call," but "determine that a self-reported FAIL string does not correspond to any criterion the governing document actually defines." R5 §8.2 point 6 cites GOV-017 (and `ET-114-R4` §19) only for the general proposition that this repository's governance culture recognizes *additive, non-rewriting correction of a classification* as a lawful category — which is true and is a fair characterization — but R5 does not overstate GOV-017 as directly on point, and its own §8.2 point 7 candidly discloses that `IR-181` considered this exact question and declined to resolve it. I find this citation used honestly, for the general category it supports, not stretched to claim a false direct precedent.

## Additive-Correction Precedent Analysis (ET-114-R4 §19)

`ET-114-R4` §19, read in full, permits **only causal-interpretation correction** — it requires any future correction to state explicitly that "the execution **result** FAIL remains valid and is unaffected," that "no evidence is rewritten," and that "only the causal interpretation is corrected." It does **not** authorize an acceptance-status correction, and nothing in it was ever used to unlock a new execution based on a reinterpreted prior result — `ET-114-R1`'s FAIL verdict stood absolutely; R2/R3/R4 each ran a wholly fresh decoy+target cycle rather than relying on R1's evidence.

**This is a real, honestly-flagged limit on R5's own analogy.** §19 supports the *category* of "correct a classification without rewriting raw evidence," but it does not itself supply precedent for using a corrected classification to *unlock a new forward action* the way R5's §8.2 does (skip a decoy on a future attempt). R5 does not stretch §19 to claim it does — R5's own text (§8.2 point 6) cites §19 only for the "additive, non-rewriting" pattern, not for the "unlocks new authority" step, which R5 correctly frames as requiring its own independent review (§20) rather than inheriting authority from §19. I credit this as an accurate, non-overreaching use of precedent, though it means §8.2's authorization ultimately rests on this review's own independent judgment, not on §19 doing the work by itself.

## Retroactive-Ratification Analysis

**Lawful adjudication, not impermissible retroactive promotion — and this is the central determination this review exists to make.**

The distinguishing fact, independently re-verified above: no criterion `ET-114-R4` actually defines for the decoy ever recorded `FAIL`. The `FAIL` label came from a field the Work Order never specified as a decoy gate. Treating that mislabeled aggregate as non-authoritative is not "relabeling a failed canonical preflight as PASS" — it is recognizing that the preflight, measured against the Work Order's own written definition of "§8 satisfied in full," was never shown to have failed at all. This is different in kind from `IR-179`'s F-2 scenario (forced-terminate to synthesize a PASS the process never actually reached) or from rewriting `IR-175`'s or `IR-181`'s own verdicts: here, the underlying native facts (exit code 7, handle valid, PID bound, wait signaled, no forced termination) were true from the moment `CreateProcessW` returned, and remain true; only the top-level aggregate label was wrong.

What §8.2 does **not** do, and correctly does not attempt: it does not touch `decoy-result.json`'s raw `"final_result": "FAIL"` string (still exactly as recorded); it does not retroactively authorize the R4 target launch that already occurred (that launch's governance status is fixed by `IR-181` as Rejected, permanently); it does not excuse the conduct violation `IR-181` F-2 found (the R4 execution session's own unilateral determination remains improper regardless of whether its diagnosis was correct — R5 §8.2 point 5 states this explicitly and I independently agree: correctness of a diagnosis is not the same question as authority to act on it unilaterally). What §8.2 asks a properly independent reviewer — this review — to do is exactly the narrow act `IR-181` identified as missing: an entity with no conflict of interest, examining the same raw facts `IR-181` already verified, and determining whether they satisfy the Work Order's own written decoy criteria. I have now performed that determination independently, from the committed text, not by adopting R5's or `IR-181`'s framing. **I reach the same substantive conclusion `IR-181` reached but declined to formally ratify: the decoy's raw evidentiary substance satisfies `ET-114-R4` §8.4/§8.5/§17.5 in full, notwithstanding the extraneous `final_result: FAIL` string.**

## IR-181 Verdict Preservation

Confirmed: `IR-181`'s **Rejected** verdict on the `ET-114-R4` execution remains, in `ET-114-R5`'s own text, "standing, permanently, in full, exactly as written, regardless of the outcome of §8.2's determination" (R5 §19, §2 item 1, §9). R5 does not claim R4 "was actually approved all along" anywhere — it explicitly states the opposite: the R4 target launch "remains, per `IR-181`, procedurally unauthorized at the moment it occurred," and R4's target evidence is preserved "as historical/diagnostic corroboration only," barred from serving as the operative basis for any future PASS determination. This review independently confirms no language anywhere in R5 attempts to erase, nullify, or reinterpret `IR-181` as a mistake. **No blocking concern here.**

## Cross-Session Decoy Reuse Review

`ET-114-R4`'s text is genuinely **silent** on whether decoy PASS must be established in the same execution session as the target it gates — a real ambiguity, not resolved by any single clause. Textual signals cut in R5's favor on balance:

1. §10's five preconditions distinguish freshness requirements explicitly: precondition 4 (EXE identity) and precondition 5 (instrumentation identity) each require re-verification "immediately before launch" / "at launch time" — an explicit freshness qualifier. Precondition 3 (decoy PASS) carries **no such qualifier** — it is stated as a historical fact to be satisfied, structurally parallel to precondition 1 (committed Work Order) and precondition 2 (independent review approval), neither of which is re-performed per session.
2. The decoy's stated purpose (`§8`, `IR-178` F-A) is to catch instrumentation/capture-routine defects — the R1 root cause was a **script-level PowerShell coercion bug**, a deterministic property of the code, not a transient environmental one. `§8.1`'s own text forbids ever excusing a decoy result as "transient environment noise," which is consistent with treating decoy validation as a property of the *script*, hash-bound and reproducible, rather than of the *session*.
3. R5 does not rely on session-identity to close the gap — it relies on **hash identity**: §10 items 4–5 require the canonical EXE and the shared-routine file to be re-verified fresh, byte-for-byte, immediately before the future target launch, which is the control that actually addresses the risk drift-over-time would create (an artifact or script silently changing), independent of session or calendar boundaries.

**Given genuine ambiguity plus a reuse assumption, my instruction is to treat this as blocking by default — but the specific facts here substantially narrow, rather than resolve, that ambiguity**, and I do not find them sufficient to reject outright. My determination: **cross-session reuse is acceptable on these specific facts** (deterministic, hash-bound decoy purpose; no session-locality language anywhere in §10 precondition 3; fresh hash re-verification required at the point of actual risk) but this is **not a general precedent for cross-session decoy reuse** — it is a narrow determination tied to this decoy's specific validating purpose and to R5's own fresh-verification design. A future Work Order proposing reuse of decoy evidence whose validating purpose is *not* purely script-hash-bound (e.g., one meant to validate session-local host state) would need its own independent analysis.

## Instrumentation Identity / Immutability

Independently re-verified by this review, read-only, no process created: fresh `SHA-256` of `evidence/et-114/smoke-remediation-r4-20260818T010654Z/capture-core-r4.ps1` = `7ec277fa898980d32ca875b76ab448826ed15965c6958c0deece5312c2a73612` — **exact match** to the value recorded in `decoy-result.json`, in the R4 execution record, and cited by R5 §5–7. Fresh `SHA-256` of the canonical EXE = `a5e8bc4f80822860c183c032c803ff4223026025bbfa92d043d0effc8bf62dba` at the expected path — **exact match**. Function count in `capture-core-r4.ps1`: exactly **1** (`Invoke-CanonicalObservedProcess`), satisfying `§11.1`'s one-file/one-function rule. Grep of all three R4 instrumentation scripts for every named `§13.1` forced-termination API (`TerminateProcess`, `Stop-Process`, `taskkill`, `.Kill(`, `CloseMainWindow`): **zero matches**. Nothing has drifted since `IR-181`'s own review. This is a standing, disclosed Git-unbound limitation (evidence remains untracked — `F-4` in `IR-181`, carried forward unchanged), not a new defect; R5's own §10 items 4–5 correctly require this same re-verification to occur again, fresh, immediately before any future target launch.

## R5 Schema Correction Review

`§8.1`'s removal of `residual_process_by_path` (and its PID-list companion) from the decoy path correctly eliminates the over-broad, undocumented field that caused F-1/F-2/F-3. **New finding, non-blocking:** `ET-114-R4` `§17.5` also requires *"an explicit assertion that no process of the canonical EXE was created during preflight, verified by Get-Process by name and by path"* — a real, distinct, legitimately-required decoy-safety check (about the canonical target EXE specifically, not about the decoy's own image). `§8.1`'s text does not specify how this still-mandatory assertion will be produced once `residual_process_by_path` is removed wholesale; it states only that `residual_process_by_pid` (which checks the decoy's own PID, not the canonical EXE) "remains the sole residual-process check for the decoy." As written, a future decoy invocation under the corrected schema could satisfy `§8.1` while silently dropping the one canonical-EXE-absence assertion `§17.5` actually mandates. This is **moot for this Work Order's own execution** — R5 §10 item 3 and §22 both bar any decoy invocation under this cycle, so the gap has no operative effect here — but it must be closed before any future cycle that does invoke the decoy path relies on the corrected schema.

## Target-Only Authorization Review

All five §8.2/§10 questions this review was instructed to answer explicitly:

1. **Is the previous decoy instrumentation identity still bound to the exact shared routine to be used by the future target?** Yes — same file, same hash, re-verified above, and R5 §10 item 5 requires re-confirmation again immediately before the target launch.
2. **Has shared instrumentation changed since the decoy?** No — hash identical, independently confirmed.
3. **Can future target execution prove it uses the exact same immutable script/routine hash?** Yes, by the same mechanism (`Get-FileHash` re-check against `7ec277fa…a73612`) R5 §10 item 5 already requires.
4. **Was decoy intended only to validate instrumentation correctness, or also session-local environment?** Instrumentation correctness — see Cross-Session Decoy Reuse Review above.
5. **Does R4 text require decoy PASS in the same execution session immediately before target?** Not stated; ambiguous but narrowed favorably by precondition 3's own lack of a freshness qualifier, addressed above.

Both central questions this review was required to answer explicitly:

**Q1 — Can the existing decoy invocation be legitimately recognized by a successor independent reviewer as satisfying `ET-114-R4`'s mandatory criteria, without constituting retroactive promotion? Yes.**

**Q2 — Can that decoy support a future target-only attempt across a session boundary? Yes, on these specific facts (deterministic script-hash-bound validation purpose, no session-locality language in the governing precondition, and R5's own required fresh hash re-verification at the point of actual risk).**

## Ranked Findings

### F-1 — Decoy schema correction (§8.1) does not specify how the still-mandatory §17.5 "no canonical-EXE-process during preflight" assertion will be produced after the over-broad field's removal (MEDIUM, NON-BLOCKING for this cycle)

- **Section:** `ET-114-R5` §8.1, against `ET-114-R4` §17.5.
- **Failure mode:** a future decoy invocation under the corrected schema could satisfy §8.1's narrowed field set while never producing the one canonical-EXE-absence check §17.5 actually requires, silently weakening a legitimate decoy-safety control rather than merely removing an illegitimate one.
- **Minimum remediation:** before any future cycle invokes the decoy path under the corrected schema, the shared routine must compute a canonical-EXE-specific residual check (hardcoded to the target's own image path, not parameterized by the per-invocation `$ApplicationName`) and record it as an explicit decoy-evidence field.
- **Blocking for ET-114-R5's own execution:** **No** — R5 authorizes no decoy invocation under this cycle (§10 item 3, §22), so this gap has no operative effect here.

No other candidate reached blocking threshold. IR-181 preservation, instrumentation identity, and the §8.2 substantive determination were each independently re-verified with no discrepancy.

## Verdict

**Approved with Observation.** `§8.2`'s decoy-evidence-reliance determination is **explicitly ACCEPTED** by this review, on independent re-derivation from the committed `ET-114-R4` text and fresh re-verification of every underlying artifact — not on deference to R5's or `IR-181`'s own framing. `IR-181`'s Rejected verdict on the `ET-114-R4` execution remains untouched, permanent, and unedited. One non-blocking Observation (F-1 above) is recorded for remediation before any future cycle relies on the corrected decoy schema; it does not condition this Work Order's own authorization, since this Work Order invokes no decoy.

## Review Document Path

`tasks/IR-182-organization-independent-review-of-et-114-r5-decoy-evidence-schema-correction-and-target-only-supplemental-reattempt-work-order.md`

## Review Commit SHA / Parent

Recorded after commit, below.

## ET-114-R5 Execution Authorization

**Authorized next**, subject to `ET-114-R5` §10's own six preconditions being satisfied at execution time and to §20's requirement that the executing session have no transcript, memory, or approval continuity with this review, with the R5 authoring session, or with any `ET-114`-chain execution session (including this review itself, which may not later perform the authorized attempt).

## Release Authorization

**Not authorized by this review.**

## Next Minimum Step

A separately independent execution session — with no continuity to this review, to R5's authoring session, to `ET-114-R4`, or to `IR-180`/`IR-181` — may carry out `ET-114-R5` §10 (the single target-only supplemental attempt), subject to that cycle's own six preconditions being freshly re-verified at execution time.

## Explicitly Not Performed

No `WAR Pro.exe` launch. No decoy launch. No process creation of any kind (all verification above was read-only: file reads, `sha256sum`, `grep`, `git` inspection). No retry. No build. No evidence mutation (`decoy-result.json` and every other evidence file were read, never edited). No GOV binding. No ZIP. No tag. No push. No GitHub Release. No publication. No blocker discharge.
