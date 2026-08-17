# ET-114-R1 Exit-Code Capture and Smoke-Attempt-Boundary Remediation Work Order

| Field | Value |
| --- | --- |
| Date | 2026-08-17 |
| Form | `ET-114-R1` corrective cycle. Remediates the two blocking findings of IR-175 only; the ET-114 build/smoke design is preserved unchanged. |
| Trigger | `IR-175` **Rejected** (commit `935bacc6f267e9a8625dad0e11a112ba2f6fee3d`); blocking findings **F-1** (literal `exit_code` not captured) and **F-2** (smoke-attempt-count boundary in ET-114 §6 resolved unilaterally by the execution session, not by cited Work Order text or governance precedent) |
| Governance anchor | `935bacc6f267e9a8625dad0e11a112ba2f6fee3d` (IR-175 review commit, current `HEAD`) |
| Prior chain | `tasks/ET-114-v0.3.0-fresh-candidate-build-work-order.md` (commit `f6a1f82979d8b8040590fefa8a5c2dfb3bd973e2`) → `tasks/IR-174-...md` Approved with Observation (commit `8315dea09b65bde4b3ba38efb617e7acbd52c007`) → `tasks/ET-114-...-execution-record.md` (untracked) → `tasks/IR-175-...md` Rejected (commit `935bacc6...`, `HEAD`) |
| Superseded execution object | `evidence/et-114/build-20260817-192841/` and `tasks/ET-114-v0.3.0-fresh-candidate-build-execution-record.md` (both untracked; neither is deleted, edited, or replaced by this Work Order — see §5) |
| Candidate `C` | `edc74af770ff8caa6371535fce778b0e0316c37e`, tree `d86e8eaeabb676b0dcf1212db870408255d86ef2` (unchanged from ET-114; not re-opened by this cycle) |
| Status | **WORK ORDER ESTABLISHED — ORGANIZATION-INDEPENDENT REVIEW REQUIRED BEFORE EXECUTION** |

## 1. Why this is `ET-114-R1` and not `ET-115` or a `GOV-` document

Repository precedent distinguishes two corrective forms, stated explicitly by `ET-109-R1` §1: `ET-106-R1` was used where the correction introduced no new technical design and only bound already-reviewed material or corrected a narrow implementation/capture defect; `ET-107`, `ET-108`, and `ET-109` took the next sequential identifier because their predecessor reviews (`IR-165`, `IR-166`) rejected them for *substantive design defects requiring a new authority model or a new algorithm*.

`IR-175` rejects `ET-114`'s execution record for neither of those reasons:

- **F-1** is a tooling/capture defect in the smoke harness's exit-code read (`run-smoke.ps1` lines 69–75), not a defect in the ET-114 build/smoke *design*. IR-175 §12 itself states the remediation is "exactly one differently-instrumented smoke re-run against the *existing, unmodified* artifact... no rebuild is implied or required."
- **F-2** is an undefined term (what constitutes "an attempt") inside an already-existing rule (ET-114 §6: "at most one smoke attempt"). Resolving it requires a prospective definition, not a new authority model, a new build procedure, or a new artifact.

No authority model, candidate-binding rule, build procedure, or artifact changes in this cycle. The PID/HWND/title/`WM_CLOSE`/residual-process/hash checklist in ET-114 §5 step 4 is reused verbatim. The `-R1` form is therefore the correct one, and it is the smallest form that discharges both findings, matching the ET-106-R1 / ET-109-R1 precedent rather than the ET-107/ET-108/ET-109 "new sequential number" precedent.

No `GOV-` document is created by this cycle either: this repository's own precedent (`GOV-021` through `GOV-028`, referenced in `IR-175` §3) uses `GOV-` documents to *commit* execution records and evidence for an already-closed cycle after the fact, not to authorize new pre-execution work. This cycle is pre-execution.

`tasks/` contains no `ET-114-R1` file and no `IR-176` file; neither identifier collides with any tracked or untracked path (verified by `ls tasks/` and repository-wide `grep`/`git grep` immediately before this document was written).

## 2. Existing build-artifact reuse decision

**Reuse authorized. No rebuild.**

- `IR-175` §5 found the canonical build "unambiguously PASS and independently corroborated down to the artifact's own SHA-256" — the one part of the prior execution record `IR-175` "can affirmatively accept without qualification." Neither F-1 nor F-2 touches the build.
- This Work Order re-verified, immediately before being written (read-only, no launch): `C:\tmp\et114-edc74af-20260817-output\dist\WAR Pro\WAR Pro.exe` still exists on disk, is `2307259` bytes, and its SHA-256 is `a5e8bc4f80822860c183c032c803ff4223026025bbfa92d043d0effc8bf62dba` — an **exact match** to both the execution record's and `IR-175`'s independently recomputed value. No rebuild is authorized or needed.

## 3. Prospective smoke-attempt-boundary definition (remediates F-2)

This definition applies prospectively, from the moment this Work Order is established, to the supplemental smoke authorized in §4 and to any future Work Order that does not explicitly supersede it. It does not reclassify or reopen the disposition of the original `ET-114` §8.1/§8.2 events — that dispute remains exactly as `IR-175` left it (a disclosed, unresolved ambiguity as applied to a completed, rejected cycle); this rule governs only new execution occurring after this Work Order exists.

**Rule:** A canonical smoke attempt is consumed at, and only at, the instant a PID is successfully obtained for a process whose executable image path is the exact canonical EXE bound by §4. Nothing before that instant consumes the attempt, no matter how many times it is repeated; the instant such a PID exists, the attempt is consumed irreversibly, no matter what happens afterward.

Answers to the seven governing questions:

1. **Creating the smoke harness/script alone** — not an attempt. No process of the target EXE is created by writing or saving a script.
2. **Harness failure before process creation** (e.g., a path-resolution or encoding error inside `Start-Process`/argument-building code, thrown before any `CreateProcess` call targeting the canonical EXE succeeds) — not an attempt, provided a `Get-Process`/PID check confirms no process of the canonical EXE exists afterward. This must be fully logged as a preflight failure, not silently discarded.
3. **Attempt boundary** — begins at, and only at, successful process creation of the *target* canonical EXE, i.e. the moment a PID resolves for that exact image path.
4. **PID obtained** — is exactly the trigger. PID acquisition and attempt-consumption are the same event.
5. **Process created, HWND not yet found** — the attempt is already consumed (PID exists); this is not a free retry state. If the HWND search subsequently fails, that is the terminal, recorded outcome of the one authorized attempt — no relaunch.
6. **Instrumentation failure after the PID exists** (e.g., `PostMessage`/`WM_CLOSE` fails to send, exit-code read fails, the HWND-binding check errors) — the attempt remains consumed and is the terminal outcome; the failure must be recorded, not concealed or retried.
7. **Explicitly not an attempt:** script parse/syntax validation; UTF-8/BOM encoding checks; literal-path and file-existence checks; SHA-256 re-hashing of the canonical EXE; Win32 P/Invoke function-loading checks; logging/evidence-directory writeability checks; any process-creation call whose target is *not* the canonical EXE path (e.g., a decoy binary used only to validate harness mechanics, provided it is not a copy, rename, or hard-link of the canonical artifact); and checking for pre-existing residual processes before launch.

This rule is machine-observable (PID existence is directly queryable via `Get-Process`), deterministic (no "intent" judgment call), and fail-closed (once a PID for the real target exists, no further launch of any kind is authorized under this Work Order, regardless of that attempt's outcome).

## 4. Supplemental smoke authorization (remediates F-1)

Exactly **one** supplemental, differently-instrumented frozen-smoke attempt (per §3's boundary) is authorized against the exact, already-built, unmodified artifact below — no rebuild.

Immutable binding, to be re-verified fresh by the executing session before launch:

| Binding | Required value |
| --- | --- |
| Candidate `C` | `edc74af770ff8caa6371535fce778b0e0316c37e`, tree `d86e8eaeabb676b0dcf1212db870408255d86ef2` |
| Canonical build identity | `evidence/et-114/build-20260817-192841/` (original build evidence; not re-created) |
| Exact EXE path | `C:\tmp\et114-edc74af-20260817-output\dist\WAR Pro\WAR Pro.exe` |
| Exact EXE size | `2307259` bytes |
| Exact EXE SHA-256 | `a5e8bc4f80822860c183c032c803ff4223026025bbfa92d043d0effc8bf62dba` |
| Original build evidence identity | `build-command-and-result.json`, `artifact-provenance.json` under the path above |
| IR-175 finding requiring remediation | F-1 (§9 of `tasks/IR-175-...md`) |

**Precondition (mandatory, before any launch):** the executing session must recompute the EXE's SHA-256 and compare it to `a5e8bc4f80822860c183c032c803ff4223026025bbfa92d043d0effc8bf62dba`.

**Any hash mismatch: STOP — NO SMOKE.** Do not rebuild. Do not substitute a different EXE. Preserve the mismatch evidence and seek a new Work Order.

## 5. Exit-code capture requirement (remediates F-1)

The supplemental smoke instrumentation must reliably obtain the **literal integer** process exit code. The prior script's defect (§8.3 of the rejected execution record; independently examined by `IR-175` §8B) is that `$proc.ExitCode` was read in a code path that, on the surviving evidence, most plausibly evaluated to an uninitialized/`null` value rather than throwing — later fields in the same unguarded path executed successfully, which is inconsistent with a terminating exception at that line.

The new instrumentation must specify, before launch:

- Process creation mechanism (e.g., `System.Diagnostics.Process` via `Start-Process -PassThru` or direct `.Start()`), with the process object retained (not disposed or dereferenced) until the exit code is read.
- Explicit ordering: `WaitForExit()` (or equivalent blocking wait) must complete **before** any read of `.ExitCode`, and the same process handle used for `WaitForExit()` must be the one read.
- Exit-code capture timing: read `.ExitCode` immediately after `WaitForExit()` returns, in the same script scope, with no intervening `Get-Process`/`Refresh()` call on a separate handle to the same PID.
- Exception handling: any exception thrown while reading `.ExitCode` must be caught, logged with its full type and message, and treated as capture failure — not silently converted to `null` and not treated as equivalent to `0`.
- stdout/stderr capture: as in the original smoke (both redirected and persisted).
- PID binding, HWND binding (PID-bound, not title-only), exact title `WAR Pro` (case-sensitive), `WM_CLOSE` post, process termination confirmation, residual-process check (by PID and by path), and pre/post EXE SHA-256: all reused unchanged from ET-114 §5 step 4 / §7.

**PASS requires, literally:** `exit_code == 0`, captured as a durable integer value in the persisted evidence (not inferred from process absence, Windows Event Log silence, empty stdout/stderr, or `WM_CLOSE`-to-exit timing — those remain permissible corroborating checks, exactly as in the original smoke, but none may substitute for the literal value).

## 6. Non-launching instrumentation preflight

Before the one authorized supplemental smoke attempt (§4), the executing session shall perform a **non-launching preflight** that verifies, without invoking `WAR Pro.exe`:

- PowerShell script parseability (e.g. `[System.Management.Automation.PSParser]::Tokenize` or equivalent) and UTF-8 encoding of the script file (the original F-2-adjacent tooling failure was a BOM/codepage defect in a saved `.ps1` — this preflight exists specifically to catch that class of defect before it can consume the sole authorized attempt).
- Literal paths and executable existence for the canonical EXE.
- The canonical EXE's SHA-256 (per §4's precondition).
- Win32 function loading (`GetWindowThreadProcessId`, `PostMessage`, or equivalent P/Invoke surface) succeeds.
- Output/evidence destination writeability and logging setup.
- Process-query commands (`Get-Process` by PID and by path) and the HWND-query helper are callable.

The preflight report must be explicitly labeled `NON-LAUNCHING PREFLIGHT` in the persisted evidence, distinct from the `CANONICAL SUPPLEMENTAL SMOKE ATTEMPT` record. The preflight must not start `WAR Pro.exe` under any circumstance, including as a self-test.

## 7. One-attempt rule

- Canonical supplemental smoke attempt count under this Work Order: **exactly 1**, bounded by §3's PID-acquisition rule.
- No relaunch after the attempt is consumed (per §3), regardless of the attempt's outcome.
- Any instrumentation failure occurring **before** the attempt boundary (§3 item 2/7) is handled as preflight failure, fully logged, and does not consume the attempt — the executing session may correct its own tooling and retry the preflight/launch sequence, but may not reinterpret this rule on its own authority.
- Any failure occurring **at or after** the attempt boundary (§3 items 4–6) is final for this authorization. No retry. Preserve all evidence. Any further attempt requires a new Work Order.
- The execution session does not have authority to reclassify an event's position relative to the attempt boundary beyond mechanically applying §3; if a genuinely novel case arises that §3 does not cover, the session must stop and record the ambiguity rather than resolve it unilaterally — the same defect this cycle exists to correct.

## 8. Evidence persistence plan (addresses IR-175 F-3, non-blocking but scoped here)

- New raw evidence goes under a new subdirectory, e.g. `evidence/et-114/smoke-remediation-<UTC-timestamp>/`, sibling to (not overwriting) the original `evidence/et-114/build-20260817-192841/`. The original build/smoke evidence directory is never edited, deleted, merged into, or overwritten by this cycle.
- The new execution record must be a new tracked-path file, `tasks/ET-114-R1-exit-code-and-smoke-attempt-boundary-remediation-execution-record.md`, distinct from and not a rewrite of `tasks/ET-114-v0.3.0-fresh-candidate-build-execution-record.md`.
- Per this repository's established pattern (`evidence/et-XXX/` untracked at execution time; committed later together with the execution record by a follow-on `GOV-` reconciliation cycle — see `IR-175` §3), the new raw evidence directory remains untracked at execution time.
- **Commit sequencing:** the pre-existing, still-untracked `tasks/ET-114-...-execution-record.md` and `evidence/et-114/build-20260817-192841/` should be committed together with this cycle's new execution record and its evidence directory, in the follow-on `GOV-` cycle that closes this remediation — not committed piecemeal, and not committed by editing the original files in place (per `IR-175` F-3's explicit caution). This Work Order does not perform that commit; it is a future step, gated on a PASS supplemental smoke and its own independent review.
- Until that commit exists, none of this evidence is git-tamper-evident; no release decision may rely on it as durable proof in the interim.

## 9. Successor independent review requirement

Before any execution under this Work Order, a **fresh, organization-independent review** of this document is required, on the same independence terms as `IR-174` reviewed the original `ET-114` Work Order. That reviewer must not:

- have authored this Work Order (this session did; therefore this session cannot also perform that review),
- perform the supplemental smoke,
- have transcript continuity with this session or the rejected `ET-114` execution session,
- have already rendered any approval/rejection judgment on this Work Order.

Per this repository's most specific and most recent naming precedent (`ET-109-R1` §1, citing `IR-164` as precedent for `IR-168`'s naming — a fresh sequential `IR-` number reviewing an `-R1` object, not an `-R1`-suffixed review number), the expected review path is `tasks/IR-176-organization-independent-review-of-et-114-r1-exit-code-and-smoke-attempt-boundary-remediation-work-order.md`. **This number is not allocated by this document and is not a dependency of it** — `IR-176` is independently confirmed unoccupied as of this Work Order's authoring (no tracked or untracked file, no `git grep` hit anywhere in the repository), but the reviewing session must freshly re-derive the next unoccupied `IR-` identifier from Git state at the time it begins, exactly as `IR-175` §2 did for itself, and must treat this number as an unverified hint only if it differs.

Only after that review returns `Approved` or `Approved with Observation`, with no blocking condition, may a separately independent execution session carry out §4–§7 above.

## 10. Release boundary

This Work Order does not authorize, and no outcome of executing it authorizes: any release ZIP, tag, push, GitHub Release, publication, blocker discharge, `RR-005` release authorization, or any declaration that `v0.3.0` is released. Even a full `PASS` on the supplemental smoke means only: **F-1 and F-2 remediation evidence complete; successor independent review required.** The governance state stated in `ET-114` §8 is unchanged by this cycle: `RR-005` has not begun; `RB-4`, `RB-9`, `RB-10`, `RB-11` remain Standing; `REQ-12214` remains `implemented (engineering-complete), release-unverified`.

## 11. Explicit prohibitions

This Work Order does not authorize: any rebuild or re-derivation of Candidate `C`; any edit to `C`'s artifact-affecting tracked files; any dependency installation or toolchain alteration; any edit to `desktop_app.spec`, packaging hooks, or `ET-114`/`IR-174`/`IR-175`; any edit to or deletion of the original `evidence/et-114/build-20260817-192841/` or `tasks/ET-114-...-execution-record.md`; more than one supplemental smoke attempt; ZIP creation; signing; checksum publication; release notes/declaration; readiness review; blocker discharge; tag; push; GitHub Release; publication; or any release authorization.

## 12. Acceptance conditions

1. The EXE hash precondition in §4 passes before any launch; a mismatch is a hard STOP with no rebuild.
2. Exactly one supplemental smoke attempt occurs, bounded by §3's PID-acquisition rule, with no relaunch after consumption.
3. The literal `exit_code` integer is captured per §5, or the capture failure is honestly recorded as such (not fabricated as `0` and not inferred from circumstantial evidence).
4. New evidence is durably recorded per §8, without touching the original `ET-114` evidence or execution record.
5. A fresh, organization-independent review (§9) evaluates this Work Order before execution, and separately evaluates the resulting execution record before any release-adjacent step is contemplated.
6. No ZIP, tag, push, release, publication, or blocker discharge occurs under this cycle.
