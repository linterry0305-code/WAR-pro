# ET-114-R5 Decoy Evidence-Schema Correction and Target-Only Supplemental Reattempt Work Order

| Field | Value |
| --- | --- |
| Date | 2026-08-18 |
| Form | `ET-114-R5` corrective cycle. Remediates `IR-181` F-3 (decoy evidence-schema defect) and proposes disposition of the F-1/F-2 precondition gap `IR-181` left to a successor cycle (Path A vs Path B, `IR-181` §"Remediation Feasibility"). No change to Candidate `C`, to the build design, to the packaging scope, to the artifact identity, to the native-handle ownership model, to the `CreateProcessW` parameterization of `ET-114-R4` §5–§7, or to the release scope. |
| Trigger | `IR-181` **Rejected** the `ET-114-R4` execution record (commit `812a29275664d3b63cccbbbb0024af7ee8619f1d`) on governance grounds only: F-1 (canonical decoy raw result recorded FAIL; execution proceeded to the WAR Pro target launch without a legitimately established decoy PASS), F-2 (execution session unilaterally classified/diagnosed/excused that result, an authority `ET-114-R4` §8.1 withholds from it), F-3 (`residual_process_by_path` is target-only-meaningful but was computed and reported for the decoy — an undocumented field beyond §17.5's schema, root cause of F-1/F-2). WAR Pro target smoke itself is independently verified **Technical PASS** by `IR-181`; this is unaffected by anything in this Work Order. |
| Governance anchor | `812a29275664d3b63cccbbbb0024af7ee8619f1d` (`IR-181` review commit; `HEAD` at the time this Work Order was authored, independently re-verified — see §0 below) |
| Relationship to ET-114-R4 | **Does not supersede, edit, or reopen** `tasks/ET-114-R4-…-work-order.md`, its execution record, or `IR-180`/`IR-181`. Unlike `ET-114-R4`'s relationship to `ET-114-R3` (rejected *before* execution, superseded in full), `ET-114-R4` *was executed* and produced real evidence; `IR-181`'s **Rejected** governance verdict on that execution stands, permanently and unedited, regardless of anything this Work Order authorizes going forward. This Work Order is a **new, independent, forward-looking authorization** for one further supplemental step, built on `IR-181`'s own findings, not a correction of `ET-114-R4` itself. |
| Prior chain | `ET-114` → `IR-175` Rejected → `ET-114-R1` → `IR-177` Rejected → `ET-114-R2` → `IR-178` Rejected → `ET-114-R3` → `IR-179` Rejected → `ET-114-R4` (`ffcf691`) → `IR-180` Approved with Observation (`6f84289`) → `ET-114-R4` execution (untracked) → `IR-181` **Rejected — governance; Technical PASS on target** (`812a292`) |
| Candidate `C` | `edc74af770ff8caa6371535fce778b0e0316c37e`, tree `d86e8eaeabb676b0dcf1212db870408255d86ef2` — unchanged; **not re-opened, not rebuilt** |
| Status | **WORK ORDER ESTABLISHED — ORGANIZATION-INDEPENDENT REVIEW REQUIRED BEFORE EXECUTION** |

---

## 0. Fresh Repository Baseline (independently re-verified by this authoring session)

- Root: `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill`; branch `main`.
- `HEAD` at authoring: `812a29275664d3b63cccbbbb0024af7ee8619f1d` (`docs(ir-181): … — Rejected`). Parent: `6f8428919c8f0751e8a662c49da6429faa000190` (`IR-180`).
- `git diff --cached --check` and `git diff --check`: both clean. No staged or unstaged tracked drift. Untracked paths present are the same pre-existing class prior reviews in this chain already recorded (`evidence/et-114/`, other `tasks/ET-0*`/`IR-1*` files, etc.), unaffected by anything below.
- `origin/main`: local `main` 170 commits ahead, 0 behind. Tags: `v0.1.0`, `v0.2.0` only — no `v0.3.0`.
- Collision check: `git ls-files`, `git log --all --name-only`, and a recursive worktree search for `*ET-114-R5*` all return **zero** matches, tracked or untracked, anywhere in history. `ET-114-R5` is unoccupied and is the correct next identifier in this chain (`R1`–`R4` occupied; `R5` is a one-step extension of an existing convention, not a new one, per the same test `ET-114-R4` §1.1 applied).
- No `stash`/`reset`/`clean`/`restore` run. No Stop Condition triggered.

---

## 1. Why this is `ET-114-R5`, and not a `GOV-` or an `IR-`

Every finding this cycle addresses is either a **specification correction** (F-3: narrowing an evidence field's scope) or a **precondition-satisfaction determination proposed for independent review** (the F-1/F-2 gap) — neither introduces a new authority model, a new build procedure, or a new artifact. The `-R<n>` form used throughout this chain (`ET-109-R1` §1, restated by every `ET-114-R<n>`) is therefore correct, and `-R5` is the correct increment.

This is **not** a `GOV-` document: `GOV-` documents in this repository commit execution records and evidence for an **already-closed** cycle after the fact (`ET-114-R4` §1.3); this cycle authorizes a **new**, not-yet-performed target attempt and is squarely pre-execution.

This is **not** an `IR-`: `IR-` identifiers are reserved for organization-independent reviews. This document is a Work Order; the session authoring it is not, and cannot be, its own reviewer (§20 below).

---

## 2. Scope — what this Work Order does and does not do

**Does:**
1. Corrects the decoy evidence-schema defect `IR-181` F-3 identified, prospectively, so it cannot recur in any future decoy invocation (§8 below).
2. Proposes — as a reasoned determination this Work Order's own independent reviewer must adjudicate, not as a self-executing conclusion — that the sole existing canonical decoy invocation's evidence (`evidence/et-114/smoke-remediation-r4-20260818T010654Z/decoy-result.json`) satisfies every criterion `ET-114-R4` §8.4 and §8.5 actually, exhaustively define for decoy preflight, notwithstanding that record's own self-computed `"final_result": "FAIL"` string (§8 below).
3. If, and only if, that determination clears independent review, authorizes **exactly one** new, target-only supplemental smoke attempt — with **no new decoy invocation** — under the unchanged `ET-114-R4` §5–§7 native creation/handle/exit-code chain (§10 below).

**Does not:**
1. Edit, reopen, or alter `ET-114-R4`, its execution record, `IR-180`, or `IR-181` in any way. `IR-181`'s **Rejected** verdict on the `ET-114-R4` execution stands, permanently, exactly as written.
2. Retroactively authorize, bless, or rely upon the WAR Pro target launch that already occurred under `ET-114-R4`. That launch remains, per `IR-181`, procedurally unauthorized at the moment it occurred. Its evidence (independently verified **Technical PASS** by `IR-181`) is preserved **as historical/diagnostic corroboration only** — it may inform this Work Order's own design (e.g., confirming the native chain works) but **may not substitute for, or excuse the need for, the fresh target attempt this Work Order authorizes**, and may not be cited by any future document as the operative basis for a PASS.
3. Rewrite, edit, regenerate, or delete any file under `evidence/et-114/smoke-remediation-r4-20260818T010654Z/` or any other existing evidence directory. `decoy-result.json`'s raw `"final_result": "FAIL"` string is **never altered** — it remains exactly as recorded. §8 below proposes a *governance determination about what that record means under the Work Order's own criteria*, not a rewrite of the record itself. This mirrors, and is bound by the same discipline as, `ET-114-R4` §19's own "additive only" correction precedent: the original evidence is unimpeached; only its governance characterization is at issue.
4. Authorize any decoy re-invocation of any kind. `ET-114-R4` §8.2's exactly-one rule — read together with `IR-178` F-A's own stated purpose for that rule (preventing an uninvestigated "fail → retry → pass" pattern, per `ET-114-R3` §8's heading citing `IR-178` F-A) — governs re-invocation, which this Work Order does not seek and explicitly forecloses (§8.2 below).
5. Authorize any rebuild, ZIP, signing, tag, push, release, or blocker discharge (§21).

---

## 3. Existing build-artifact reuse decision (carried forward unchanged from `ET-114-R4` §3)

**Reuse authorized. Rebuild prohibited.** Candidate `C` (`edc74af7…`, tree `d86e8eae…`), the canonical EXE at `C:\tmp\et114-edc74af-20260817-output\dist\WAR Pro\WAR Pro.exe`, size `2307259` bytes, SHA-256 `a5e8bc4f80822860c183c032c803ff4223026025bbfa92d043d0effc8bf62dba`, are unchanged, re-verified fresh and read-only by `IR-181` most recently, and bind this cycle identically. No rebuild, re-derivation, re-freeze, re-link, or re-signing is authorized. A smoke FAIL is never grounds to rebuild.

---

## 4. Attempt-boundary definition (carried forward unchanged from `ET-114-R4` §4)

The `ET-114-R4` §4 fail-closed attempt-consumption rule applies unchanged to the one target attempt this Work Order authorizes (§10). The **prior** target attempt under `ET-114-R4` was already consumed there (`attempt_consumed: true`, `CreateProcessW_returned_TRUE`) and is not reopened, retried, or recharacterized by this Work Order — it is a separate, historical, already-closed event under `ET-114-R4`'s own authority, which is exhausted. This Work Order's own attempt boundary is independent and begins fresh at its own `CreateProcessW` call, if and when one occurs under §10.

---

## 5–7. Canonical native process creation, exit-code capture, error visibility (carried forward unchanged from `ET-114-R4` §5, §6, §7)

The full `CreateProcessW` parameterization (`lpApplicationName`, `lpCommandLine` construction and `StringBuilder` buffer rule, `STARTUPINFO` field-by-field specification, `dwCreationFlags = 0`, `lpCurrentDirectory = C:\tmp`, `lpEnvironment = NULL`, handle retention and PID binding per §5.11, the native exit-code capture sequence of §6, the literal `20000` ms wait bound and `30000` ms HWND-discovery bound, and the error-visibility requirements of §7) is **incorporated by reference, unchanged in every particular**. Per Phase-derivation instruction governing this cycle: *the already-validated native creation/handle/exit-code chain is not redesigned.* No finding against any of these sections exists in `IR-181`; none is reopened.

The **shared-routine file** `capture-core-r4.ps1` (whole-file SHA-256 `7ec277fa…a73612`, independently re-verified by `IR-181`) is **reused unmodified** for the target-only attempt authorized below, by dot-sourcing, exactly as `ET-114-R4` §11.1 requires. This Work Order authors **one new driver script only** — a target-only invocation driver, new file, new evidence directory — that dot-sources the unchanged shared routine and invokes `Invoke-CanonicalObservedProcess` once, for the target, with the decoy-invocation code path (§8 below) never executed under this cycle.

---

## 8. Decoy evidence-schema correction and existing-decoy-evidence reliance determination

### 8.1 Schema correction (remediates `IR-181` F-3; prospective only)

**`residual_process_by_path` (and its companion `residual_process_by_path_pids`) is removed from the decoy evidence path entirely.** It is not computed, not asserted, and not reported for the decoy in any future invocation of the shared routine's decoy code path. `ET-114-R4` §17.5's decoy evidence schema — which never included this field — is reaffirmed as exhaustive; `residual_process_by_pid` (which is meaningful even for a shared system binary, since it compares the decoy's own canonical PID, and which `decoy-result.json` already correctly recorded as `false`) remains the sole residual-process check for the decoy, unchanged. `ET-114-R4` §12 item 19 (residual process, checked both by PID and by image path) remains **target-only**, unchanged, and is not weakened.

This correction is **prospective only**. It applies to the shared routine's decoy code path, which — per §8.2 below — this Work Order does not itself invoke. Its purpose is to make the ambiguity `IR-181` F-1/F-2/F-3 identified structurally unrepeatable in any future cycle that does invoke the decoy path, not to alter any existing record.

### 8.2 Existing decoy evidence — reliance determination (Path A, decoy-only, proposed for independent review)

**This section is the central proposal of this Work Order and is expressly not self-executing.** Per the no-self-ratification boundary this authoring session operates under, nothing in this section authorizes any action until an independent reviewer, as constituted by §20, examines it and returns a clear determination. This Work Order does not choose the outcome; it proposes one reasoned answer for that reviewer to adjudicate, exactly as `ET-114-R4` proposed a `C:\tmp` working-directory literal, a `20000` ms wait bound, and dozens of other determinations for `IR-180` to adjudicate before any execution.

**The proposed determination, with its full textual basis:**

1. `ET-114-R4` §8.4 ("Required proof") enumerates exactly ten items the decoy preflight must exercise and persist. `decoy-result.json`, independently re-verified by `IR-181` and not disturbed by this Work Order, satisfies all ten: `CreateProcessW_return: true`; canonical handle valid; `GetProcessId` ↔ PID exact match (`25024`); `WaitForSingleObject` → `WAIT_OBJECT_0`; `GetExitCodeProcess_return: true`; literal exit code `7`, matching the expected value by exact comparison; `forced_termination_used: false`; evidence persistence completed; the preflight/shared-routine paths and SHA-256 values recorded before execution; invocation `1 of 1`.
2. `ET-114-R4` §8.5 ("Preflight failure is a terminal STOP") is an **exhaustively enumerated** list of nine specific conditions that constitute a decoy preflight failure under this Work Order's own governing text. `residual_process_by_path` — the sole basis for `decoy-result.json`'s self-computed `"final_result": "FAIL"` string — **is not among them**. None of the nine enumerated §8.5 conditions occurred.
3. `ET-114-R4` §10 precondition 3 reads: *"Decoy preflight PASS — §8 satisfied in full on its single authorized invocation, with `actual == 7` by exact literal integer comparison."* By the Work Order's own literal terms, "§8 satisfied in full" is measured against §8.4's ten enumerated proof items and §8.5's nine enumerated STOP conditions — both of which this record satisfies — not against an unspecified, self-computed aggregate field that §8.4/§8.5/§17.5 never define as a criterion. `actual == 7` is independently confirmed true.
4. This reading is **distinct from, and narrower than, excusing a "decoy failure."** No decoy preflight failure as `ET-114-R4` §8.5 defines that term ever occurred on this record; the raw `"final_result": "FAIL"` string is extraneous instrumentation output (`IR-181` F-3), not a Work-Order-defined verdict.
5. **This reading does not, and cannot, cure the separate conduct violation `IR-181` F-2 found.** `ET-114-R4` §8.1 and §8.2 govern the *executing session's own conduct* — they prohibit that session from classifying, diagnosing, excusing, or acting on any characterization of the decoy record, correct or not, without independent ratification first. The `ET-114-R4` execution session violated this by authoring `decoy-preflight-determination.md` and launching the target on its own say-so. That is why `IR-181`'s **Rejected** verdict on the `ET-114-R4` execution is correct and is **not disturbed by anything in this section** — precondition 3, taken as the whole of §8 (evidentiary substance *and* conduct discipline), was not satisfied at the moment of that launch, because the conduct violation occurred regardless of the evidentiary substance's correctness. This Work Order's proposal concerns only whether a *properly independent* session — this one, subject to its own independent review — may now rely on the evidentiary substance to avoid a redundant re-invocation, not whether the historical launch was authorized.
6. **Precedent for this form of correction exists in this repository** without requiring any rewrite of raw evidence: `ET-114-R4` §19 itself required a follow-on `GOV-` cycle to record that "the prior root-cause diagnosis was incorrect" while stating explicitly that "the execution **result** FAIL remains valid and is unaffected" and "no evidence is rewritten." `GOV-017` ratified a disclosed authorization deviation as "a one-time, event-specific ratification, not a general precedent," without any `reset`, `rebase`, or history rewrite, while leaving the ratified commit "exactly as it was created." Both precedents establish that this repository's own governance culture treats *additive, non-rewriting correction of a classification* as a lawful category of action, distinct from retroactively manufacturing a PASS on a launch that lacked authorization. The determination proposed here is structurally the same category: it does not touch `decoy-result.json`, does not touch the `ET-114-R4` execution record, and does not touch `IR-181`.
7. **Countervailing consideration, disclosed honestly.** `IR-181` — a full, independent review with materially the same facts before it — explicitly declined to make this exact determination, calling it "a governance-authority question this review has no basis to resolve unilaterally, for the same reason the execution session had no basis to resolve it unilaterally." This Work Order does not treat that as foreclosing the determination; it treats it as confirmation that the determination requires a properly independent reviewing act separate from Work-Order authorship — which is exactly what §20 requires before this section has any effect. This Work Order is not that reviewing act.

### 8.3 If the reviewer does not accept the §8.2 determination

If the independent reviewer required by §20 does not accept the §8.2 determination — in whole or in part — then decoy preflight substance is **not** established by the existing record for purposes of this Work Order, and this Work Order's authorization under §10 **does not take effect**. No new decoy invocation is authorized by this document under that outcome; a further Work Order, incorporating the §8.1 schema correction and proposing its own decoy-reliance basis (or authorizing a fresh decoy invocation outright), would be required. This Work Order does not pre-authorize that further document and does not choose its form in advance.

---

## 9. Authoring-time validation vs. execution-time invocation (carried forward unchanged from `ET-114-R4` §9)

Permitted at authoring/review time: parsing, syntax validation, hashing, source inspection, non-launching API-availability checks. Prohibited: creating any process by any means. This authoring session created no process, launched nothing, and built nothing, consistent with this rule and with this session's own explicit non-execution mandate.

---

## 10. Supplemental smoke authorization — exactly one target-only attempt

Exactly **one** new supplemental WAR Pro frozen-smoke attempt is authorized under this Work Order, bounded by §4, and **only** after **all six** of the following preconditions are satisfied and recorded:

1. **Committed Work Order** — this Work Order exists as a committed Git object.
2. **Independent review approval** — a fresh organization-independent review of this Work Order (§20) has returned `Approved` or `Approved with Observation` with no blocking condition **and has explicitly accepted the §8.2 decoy-evidence-reliance determination**. If the reviewer accepts §8.1's schema correction but not §8.2's reliance determination, this precondition is **not** satisfied and no target attempt is authorized (§8.3).
3. **No new decoy invocation occurs.** The decoy code path of the shared routine is not executed under this cycle. This precondition is satisfied by omission — the executing session must affirmatively record that it did not invoke the decoy path.
4. **Canonical EXE identity PASS** — the EXE's SHA-256 recomputed fresh, read-only, immediately before launch, equal to `a5e8bc4f80822860c183c032c803ff4223026025bbfa92d043d0effc8bf62dba`, at size `2307259`, at exactly the path in §3. Any mismatch: STOP — NO SMOKE. Do not rebuild.
5. **Instrumentation identity PASS** — the new target-only driver script and the reused, unmodified `capture-core-r4.ps1` shared-routine file have their paths and SHA-256 values recorded before execution; the shared-routine hash must equal `7ec277fa…a73612` exactly, confirming it is byte-identical to the file `IR-181` already independently verified.
6. **`IR-181` re-read in full by the executing session**, with an affirmative record that its Rejected verdict on `ET-114-R4` is understood as standing, unedited, and not superseded by this cycle.

Once the attempt is consumed per §4: no retry, no second launch, no script edit followed by re-run, no rebuild, no artifact substitution. Failure, if any, must be preserved and recorded, never concealed or re-characterized. `ET-114-R4` §7's error-visibility requirements and §13's forced-termination prohibition apply unchanged and without exception.

---

## 11. Shared implementation requirement (carried forward unchanged from `ET-114-R4` §11, with the §8.1 correction incorporated)

One capture path, parameters only, as `ET-114-R4` §11 defines. The only change from `ET-114-R4`'s version of this routine is the §8.1 removal of `residual_process_by_path` computation from the decoy code path — a narrowing of what is computed for the decoy, not a new capture path. Since this cycle does not invoke the decoy path (§10 item 3), this change has no operative effect under this Work Order; it exists for the benefit of any future cycle that does.

---

## 12. Target smoke acceptance criteria (carried forward unchanged from `ET-114-R4` §12, all 21 items)

Identical to `ET-114-R4` §12 in full: canonical EXE path, size, SHA-256; attempt count exactly 1; every §5.8-class creation parameter recorded and asserted; canonical PID and handle; PID binding; HWND discovery within `30000` ms; HWND↔PID binding; window title exactly `WAR Pro`; `WM_CLOSE` posted; termination path `WM_CLOSE` only; native wait `WAIT_OBJECT_0` within `20000` ms; `GetExitCodeProcess` `TRUE`; literal exit code `0`; stdout/stderr captured; residual process none by PID and by path; post-smoke SHA-256 unchanged; canonical handle closed only after evidence persistence. No criterion may be weakened, substituted, inferred, or waived.

---

## 13–16. Forced-termination prohibition, failure cleanup semantics, `WM_CLOSE` as sole PASS-path termination, pre/post hash requirement (carried forward unchanged from `ET-114-R4` §13–§16)

Incorporated by reference, unchanged in every particular. No finding against any of these sections exists in `IR-181`; none is reopened.

---

## 17. Evidence requirements

New raw evidence goes under a new subdirectory, `evidence/et-114/smoke-remediation-r5-<UTC-timestamp>/`, sibling to and never overwriting any existing evidence directory. The evidence schema for the target-only attempt is `ET-114-R4` §17.1–§17.4 and §17.6, unchanged. **No §17.5 (decoy preflight evidence) is produced under this cycle**, since no decoy invocation occurs (§10 item 3) — this is expected and is not a defect. The evidence record must state explicitly that no decoy invocation occurred under this cycle and must cite this Work Order §8.2 and its independent review as the basis for decoy-precondition satisfaction.

---

## 18. Evidence immutability and binding sequence (carried forward unchanged from `ET-114-R4` §18)

The same disclosed, repository-precedented limitation applies: this cycle's evidence and execution record remain untracked at execution time, committed later by a follow-on `GOV-` cycle gated on a successor review, exactly as `ET-114-R1`–`R4` and their reviews establish. No release decision may rely on unbound evidence as durable proof in the interim.

---

## 19. Treatment of `ET-114-R4` and `IR-181` (binding; states the boundary explicitly)

- `tasks/ET-114-R4-…-work-order.md`, its execution record, `IR-180`, and `IR-181` are **not edited, deleted, merged, overwritten, or superseded** by this Work Order or by anything performed under it.
- `IR-181`'s **Rejected** verdict on the `ET-114-R4` execution stands, permanently, in full, exactly as written, regardless of the outcome of §8.2's determination or of any future target attempt under this Work Order.
- The `ET-114-R4` target evidence (independently verified **Technical PASS** by `IR-181`) is preserved as **historical/diagnostic corroboration only**. It may not be cited by any future document — a `GOV-` reconciliation, a release-readiness review, or otherwise — as the operative evidentiary basis for treating any target-smoke acceptance criterion as satisfied. Only evidence produced by the fresh attempt authorized under §10 of this Work Order may serve that role.
- `decoy-result.json` and every other file under `evidence/et-114/smoke-remediation-r4-20260818T010654Z/` remain byte-unmodified. Nothing in this Work Order, or in any review of it, may edit, regenerate, or delete them.

---

## 20. Successor independent review requirement

This Work Order **must not be executed** by the session that authored it, and must not be executed at all until a **fresh, organization-independent review** of it has returned `Approved` or `Approved with Observation` with no blocking condition **and has explicitly ruled on §8.2** (accepting, rejecting, or qualifying the decoy-evidence-reliance determination — silence is not acceptance).

That reviewer must not: have authored this Work Order (this session did; it therefore cannot perform that review); have authored or reviewed `ET-114-R4`, `IR-180`, or `IR-181`; perform, or later perform, the supplemental smoke authorized here; have transcript continuity, referenced-conversation continuity, or memory continuity with this session or any `ET-114`-chain execution session.

**Review class:** organization-independent, read-only, pre-execution review of a Work Order — the same class on which `IR-174` through `IR-180` reviewed each predecessor in this chain.

**Identifier:** derived fresh at authoring time, the highest occupied `IR-` identifier in the tracked and untracked tree is `IR-181`, and no `IR-182` path exists anywhere — so by current precedent the next unoccupied identifier is `IR-182`. This is a non-binding hint only; the reviewing session must freshly re-derive it from Git state at the time it begins.

Only after that review clears, **with §8.2 explicitly accepted**, may a separately independent execution session carry out §10.

---

## 21. Release boundary

This Work Order does not authorize, and no outcome of executing it authorizes: any release ZIP, signing, checksum publication, release notes or declaration, tag, push, GitHub Release, publication, readiness review, blocker discharge, `RR-005` release authorization, or any declaration that `v0.3.0` is released. Even a full PASS on the target-only attempt this Work Order authorizes means only: remediation evidence for `IR-181` F-1/F-2/F-3 is complete under an independently-reviewed basis; successor independent review of that attempt's own execution record is required next. Tags in this repository remain `v0.1.0` and `v0.2.0` only.

---

## 22. Explicit prohibitions

This Work Order does not authorize: any rebuild, re-derivation, re-freeze, re-link, or re-signing of Candidate `C`; any edit to `ET-114`, `ET-114-R1` through `R4`, `IR-174` through `IR-181`, or any of their evidence directories; any decoy invocation of any kind under this cycle; more than one target attempt; live editing of instrumentation during the execution session; a second exit-code capture path; any handle-acquisition mechanism other than `CreateProcessW`; any forced termination of any kind (`ET-114-R4` §13, unchanged); any parameter deviation from `ET-114-R4` §5–§8's fixed literals; treating the existing `ET-114-R4` target evidence as a substitute for the fresh attempt authorized here; ZIP creation; signing; checksum publication; release notes or declaration; readiness review; blocker discharge; tag; push; GitHub Release; publication; or any release authorization.

---

## 23. Acceptance conditions

1. A fresh organization-independent review (§20) evaluates this Work Order, including an explicit ruling on §8.2, and clears it **before** any execution.
2. If and only if §8.2 is accepted: exactly one target-only supplemental smoke attempt occurs, bounded by §4, with no decoy invocation and no relaunch after consumption for any reason.
3. The EXE identity and instrumentation identity preconditions (§10 items 4–5) pass fresh before launch; a mismatch is a hard STOP with no rebuild and no substitution.
4. Every `CreateProcessW` parameter is the literal fixed by `ET-114-R4` §5.4–§5.8, unchanged, recorded before invocation, and asserted equal to its constructed value.
5. Termination on the PASS path is by `WM_CLOSE` alone; `forced_termination_used: false` is affirmatively asserted; no forced-termination operation is invoked at any point.
6. All 21 criteria of §12 are recorded; PASS requires every one of them.
7. `IR-181`'s Rejected verdict on `ET-114-R4` remains untouched, unedited, and is restated as standing in the new execution record.
8. No ZIP, tag, push, release, publication, or blocker discharge occurs under this cycle.
