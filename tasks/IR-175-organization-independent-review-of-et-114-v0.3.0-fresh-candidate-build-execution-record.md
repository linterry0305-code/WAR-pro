# IR-175 Organization-Independent Review of ET-114 v0.3.0 Fresh Candidate-Build Execution Record

| Field | Value |
| --- | --- |
| Date | 2026-08-17 |
| Reviewed object | `tasks/ET-114-v0.3.0-fresh-candidate-build-execution-record.md` (untracked working-tree file, not yet committed) and its cited evidence at `evidence/et-114/build-20260817-192841/` (untracked) |
| Governing Work Order | `tasks/ET-114-v0.3.0-fresh-candidate-build-work-order.md`, introduced by commit `f6a1f82979d8b8040590fefa8a5c2dfb3bd973e2` |
| Prior independent review | `tasks/IR-174-...md` — Approved with Observation (commit `8315dea09b65bde4b3ba38efb617e7acbd52c007`, current `HEAD`) |
| Formal verdict | **Rejected** |
| Next unoccupied identifier at review start | `IR-175` (freshly derived; highest tracked/untracked `IR-` document found was `IR-174`; no `IR-175` or higher exists anywhere in the working tree) |

## 1. Independence gate

Answered from this session's actual state, not from the review request's assertions:

1. Did the reviewer author the ET-114 Work Order? **No.**
2. Did the reviewer design/implement Candidate `C` source or packaging remediation? **No.**
3. Did the reviewer perform IR-174? **No.**
4. Did the reviewer perform the ET-114 canonical build? **No.**
5. Did the reviewer perform the ET-114 frozen smoke? **No.**
6. Does the reviewer have transcript continuity, referenced-conversation content, prior-session memory, or a prior approval/rejection judgment for any of the above? **No** — this session's memory index contains no ET-114/IR-174/WAR Pro/Candidate-C record, and this is a newly started session.

Gate passed. All SHAs, verdicts, and status claims in the review request were treated as unverified hints only, pending independent re-derivation below.

## 2. Fresh repository baseline

- Root: `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill`; branch `main`.
- `HEAD`: `8315dea09b65bde4b3ba38efb617e7acbd52c007` (`docs(ir-174): organization-independent review of ET-114 v0.3.0 fresh candidate-build work order`), parent `f6a1f82979d8b8040590fefa8a5c2dfb3bd973e2`, tree `259fb8a56af2b031113fd78ecf8c119ebbbcd0dc`.
- `git status --short`: no staged or unstaged changes to any tracked file. Only untracked (`??`) paths, including `evidence/et-114/`, `tasks/ET-114-...-execution-record.md`, and pre-existing historical untracked material (`evidence/et-091`…`et-103`, `.et096/`, `.et103/`, `packaging-preflight-20260817/`, `wheelhouse/`, `tasks/ET-091`…`ET-102`, `tasks/IR-147-…`, `tasks/IR-156-…`). No tracked drift — the Phase 1 STOP condition does not apply.
- `git diff --check` and `git diff --cached --check`: both pass with no output.
- `git ls-remote origin main`: `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`. Local `main` is 159 commits ahead of that, 0 behind — unpublished-ahead only; nothing from this repository, including `HEAD`, has been pushed.
- Local tags: `v0.1.0`, `v0.2.0` only. No `v0.3.0` tag exists.
- Next unoccupied `IR-` identifier independently confirmed as `IR-175`: exhaustive search of tracked (`git ls-files`) and untracked (`ls tasks/`) paths, plus a repository-wide grep for `IR-17[5-9]`/`IR-1[89][0-9]`, found no existing use of `IR-175` or higher anywhere in the working tree.

## 3. Governance authority reconstruction

- `tasks/ET-114-v0.3.0-fresh-candidate-build-work-order.md` and `tasks/IR-174-...md` are both tracked and reachable from `HEAD`. IR-174's committed verdict is independently confirmed as **Approved with Observation**, with an explicit "ET-114 CANDIDATE BUILD EXECUTION NEXT" authorization line naming a *separate, later* execution session — not itself.
- `tasks/ET-114-...-execution-record.md` exists in the working tree but is **untracked**, as is the entire `evidence/et-114/` directory it cites. This matches the repository's own established, already-reviewed pattern (per IR-174's baseline): raw evidence and the execution record stay untracked at execution time and are committed later, together, by a follow-on `GOV-` reconciliation cycle (the tracked-file history shows this pattern repeatedly — e.g. `GOV-021` through `GOV-027` each committed the execution record and/or evidence for a prior ET cycle after the fact). This is not a new deviation introduced by this execution; it is disclosed as Finding F-3 below because it still has a real, current consequence for evidence admissibility (see §5).

## 4. Execution evidence admissibility

`evidence/et-114/build-20260817-192841/` contains 12 files (`artifact-provenance.json`, `build-command-and-result.json`, `build.stdout.txt`, `build.stderr.txt`, `bundle-inventory-sizes.txt`, `post-smoke-eventlog-check.txt`, `pre-build-baseline.json`, `run-smoke.ps1`, `smoke-result.json`, `smoke-tooling-note.md`, `smoke.stderr.txt`, `smoke.stdout.txt`). None are `git`-ignored (`git check-ignore -v` on the directory and its files returns nothing); they are plain untracked files, structurally identical in status to every historical `evidence/et-XXX/` directory in this repository.

This review independently re-hashed the artifact these files describe rather than trusting the JSON: the built EXE still exists on disk at `C:\tmp\et114-edc74af-20260817-output\dist\WAR Pro\WAR Pro.exe` (2,307,259 bytes; SHA-256 independently recomputed via `sha256sum` = `a5e8bc4f80822860c183c032c803ff4223026025bbfa92d043d0effc8bf62dba`), which matches `artifact-provenance.json`, `build-command-and-result.json`'s implied binding, and both the pre- and post-launch hashes in `smoke-result.json` exactly. This is a genuine independent corroboration, not a re-statement of the record's own claim, and it directly answers the "raw evidence may be mutably altered before review" concern for this one file: the on-disk artifact today is bit-identical to what all three evidence documents independently describe.

The isolated build worktree (`C:\tmp\et114-edc74af-20260817-source`) no longer exists on disk and is not present in `git worktree list` — it was removed after use, which is expected housekeeping, not a defect. It does mean this review cannot independently re-verify the worktree's mid-build state; it can only rely on the captured JSON and the surviving artifact.

**Admissibility determination:** the evidence bundle is admissible for this review's purposes because (a) it follows established, already-accepted repository practice for untracked evidence, and (b) at least the artifact itself was independently re-verified byte-for-byte. It is **not**, however, cryptographically or git-immutably bound as of this review — nothing prevents silent mutation of the JSON/log files between now and any future reliance on them, and no commit exists yet that would make such mutation detectable. This is Finding F-3 (Medium, non-blocking on its own, but a standing precondition that must be closed before this evidence is used for any release decision).

## 5. Canonical build verification

Independently re-derived, not trusted from the execution record:

| Item | Recorded | Independently checked |
| --- | --- | --- |
| Candidate `C` | `edc74af770ff8caa6371535fce778b0e0316c37e`, tree `d86e8eaeabb676b0dcf1212db870408255d86ef2` | Confirmed via `git log`/`git ls-tree`; `C` is the direct parent of the ET-114-introducing commit, so it pre-dates and cannot depend on the Work Order that names it |
| Section-3 blob/hash bindings (`pyproject.toml`, `desktop_app.spec`, both rthook paths, 4 `config/` files, interpreter SHA-256, PyInstaller/pytest versions, both local manifest hashes) | All match ET-114 §3 | Re-derived directly from the `C` tree and local files; all match, including this review's own independent read of the tree — no dependency on the execution record's table |
| Build command | Exact `PyInstaller ... --noconfirm --clean --distpath ... --workpath ...`, no `--onefile`, bound `.spec` used verbatim | Matches `build-command-and-result.json`; no historical dist/build directory reused (isolated `C:\tmp\et114-edc74af-20260817-output` was fresh) |
| Exit code | `0` | `build-command-and-result.json` records `0`; `build.stderr.txt` ends `INFO: Build complete! The results are available in: C:\tmp\et114-edc74af-20260817-output\dist`, consistent with a clean PyInstaller completion |
| Artifact | `WAR Pro.exe`, 2,307,259 bytes, SHA-256 `a5e8bc4f...` | Independently re-hashed from the surviving file on disk — **exact match** |
| Bundle inventory | onedir, 23 files, exactly 4 required `config/` YAMLs under `_internal/config/`, no more/fewer | `bundle-inventory-sizes.txt` confirms; format is consistent with a `COLLECT`/`exclude_binaries=True` onedir build, no `--onefile` marker present |

**Canonical Build = PASS.** No mismatch, no tracked drift, no reused historical directory, independently corroborated artifact hash. This is the one part of the execution record this review can affirmatively accept without qualification.

## 6. Smoke attempt-count determination

### Question A — what does ET-114 define as "one canonical frozen smoke attempt"?

ET-114 §5 step 4 says: "run *exactly one* frozen smoke against that exact EXE... Record the EXE path and SHA-256 before launch; PID; PID-bound visible HWND; title exactly `WAR Pro`; sent `WM_CLOSE`; exit code `0`..." ET-114 §6 says: "There is exactly one build attempt and *at most one smoke attempt*. If the build fails, do not smoke. If the smoke fails, do not relaunch."

Neither section defines what act constitutes an "attempt" — whether invoking the smoke harness counts, or whether a process must actually be created (a PID must exist) before the attempt budget is consumed. A repository-wide search (`git grep`) for any definitional language ("constitutes an attempt", "consumes the attempt", "before any process was created", "does not consume") found no cross-referenced governance document, ADR, or prior IR that squarely resolves this question for smoke or build attempts. `IR-169`'s "Attempt count" language discusses counting *directory* evidence for a different (ET-105 human Context-B) attempt series and does not address the process-creation question either.

**Finding: ET-114 does not define this, and no located repository precedent resolves it. This is a genuine, disclosed governance ambiguity, not something this review is entitled to resolve by inventing a new rule.**

### Question B — did the first PowerShell harness failure consume the sole authorized smoke attempt?

The execution record (§8.1) classifies the first `run-smoke.ps1`-via-`-File` invocation — which failed with a `Start-Process : Cannot perform operation because the wildcard path ... did not resolve to a file` error caused by PowerShell 5.1 misreading a BOM-less UTF-8 script containing Chinese path segments — as **not** a smoke attempt, on the stated ground that no process (no PID) was ever created and the candidate EXE was never touched. This is independently plausible on the facts: `smoke-tooling-note.md` and the immediate `Get-Process` check both support that no `WAR Pro.exe` process existed after that failure.

However, this classification is the *execution session's own* interpretive judgment. It is not stated anywhere in ET-114, and it is not grounded in any cited or locatable governance precedent — the execution record cites none, and this review found none. Under an equally plausible, stricter reading of §6 ("at most one smoke attempt" — an *attempt* being any act of attempting the authorized smoke procedure, regardless of whether it reached process creation), the harness invocation itself would have consumed the sole authorized attempt, and the subsequent §8.2 run — the one with the real PID, HWND, and `WM_CLOSE` — would be an **unauthorized second attempt**, structurally identical to the "no cleanup, overwrite, mutation, substitution, or second attempt may conceal a failure" prohibition in §6, even though the first event was not itself a *failure of the candidate* (it was a failure of the reviewer's own tooling).

**Determination:** this ambiguity is not resolved by ET-114's text or by any located repository precedent. It cannot be resolved by this review inventing a definition, and it was not resolved by the execution session having the unilateral authority to define it either. **This is treated as a blocking governance defect** — not because the process-creation interpretation is unreasonable, but because nothing in the Work Order or repository precedent gave the execution session the authority to adopt it unilaterally for a document whose own §6 exists specifically to prevent attempt-count self-adjudication.

## 7. Frozen smoke verification

Independently re-checked against `smoke-result.json` and `run-smoke.ps1`:

| Check | Result | Independent assessment |
| --- | --- | --- |
| EXE path / pre-launch SHA-256 | `C:\tmp\et114-edc74af-20260817-output\dist\WAR Pro\WAR Pro.exe`, `a5e8bc4f...` | Matches the independently re-hashed on-disk file |
| PID | `39556` | As recorded; not independently re-derivable (process no longer running), accepted as recorded |
| HWND↔PID binding | `GetWindowThreadProcessId(hwnd)` → `39556`, matches launched PID | `run-smoke.ps1` source confirms the binding check is real (`Win32Smoke.GetWindowThreadProcessId` via P/Invoke), not a title-only match |
| Window title | `WAR Pro`, exact (`-ceq`) match | Script uses case-sensitive string comparison, consistent with ET-114's "title match alone is insufficient; window must be PID-bound" requirement, satisfied on both axes |
| `WM_CLOSE` | Posted via `PostMessage`, process exited ~56ms later | Consistent with a normal Tk `mainloop` teardown |
| Residual process (PID and path) | Both `false` | Checked ~0.5s post-exit |
| Post-exit SHA-256 | Unchanged, `a5e8bc4f...` | Matches independent re-hash |
| **Literal `exit_code`** | **`null` — not captured** | See §8 |

Every directly observable §5-step-4 criterion except the literal exit-code integer was met and is independently corroborated by this review, including the artifact-hash re-verification. The PID/HWND/title/WM_CLOSE chain is genuine, not a title-only or self-reported match.

## 8. Exit code 0 determination

**A. Does ET-114 require literal exit code `0`?** Yes. §5 step 4 lists, in the same enumerated required-recording clause as "title exactly `WAR Pro`" (an exact-match requirement), "exit code `0`" — the literal backticked value mirrors how the exact title string is specified, indicating `0` is a required *value* to observe and record, not merely "whatever value results."

**B. Does ET-114 allow equivalent/circumstantial evidence to substitute?** No. ET-114 contains no clause permitting residual-process checks, Windows Event Log silence, stdout/stderr emptiness, or WM_CLOSE-to-exit timing to stand in for a literal captured exit-code integer. The execution record's own §8.3 acknowledges this and does not claim otherwise — it discloses the gap honestly rather than fabricating `0`, which this review credits as good practice, but disclosure does not satisfy the requirement.

This review also independently examined `run-smoke.ps1`'s exit-code-capture logic (lines 69–75). The script sets `$ErrorActionPreference = "Stop"` and contains no `try`/`catch` around `$proc.ExitCode`. The execution record's `smoke-tooling-note.md` attributes the `null` result to a suppressed, non-terminating .NET exception on the `ExitCode` property getter. This attributed cause is not itself directly evidenced (no exception text was captured), and it is in tension with the fact that every field computed *after* that line in the script — `residual_process_by_pid`, `residual_process_by_path`, `post_exit_sha256`, `hash_unchanged` — is present and populated in the surviving `smoke-result.json`. If `$proc.ExitCode` had actually thrown a terminating error under `$ErrorActionPreference = "Stop"` with no enclosing `try`/`catch`, script execution should have halted at that line and none of the subsequent fields would exist. The more parsimonious reading of the surviving evidence is that `$proc.ExitCode` simply evaluated to an uninitialized/`null` value without throwing at all, not that a suppressed exception occurred. This does not change the bottom-line fact — the literal exit code was not captured either way — but it means the causal narrative offered for *why* is speculative rather than confirmed (Finding F-5, Low).

**C. Status: Exit code 0 requirement unverifiable.** Not "satisfied" (no `0` was captured), and not affirmatively "not satisfied" either (there is no evidence of a non-zero value or an observed crash) — the literal required value was simply never obtained. Per the instruction not to substitute "substantially passed" for a mandatory literal requirement, this is recorded as unverifiable, and because ET-114 provides no equivalent-evidence allowance, **this blocks full ET-114 acceptance as written.**

**D.** No relaunch of the candidate EXE was performed or is recommended by this review to recapture this value; ET-114 §6 forbids it, and this review is read-only regardless.

## 9. Ranked findings

**F-1 (Critical, Blocking).** Exit code `0` — a literal, exact-value requirement under ET-114 §5 step 4 — was not captured; the recorded value is `null`. ET-114 provides no clause allowing equivalent or circumstantial evidence (residual-process absence, Event Log silence, stdio emptiness, WM_CLOSE timing) to substitute for the literal value. *Failure mode:* a future reader could mistake "no observed crash" for "proven exit code 0," which are not the same claim. *Minimum remediation:* either a new, ET-114-successor Work Order authorizing exactly one differently-instrumented smoke run against the *same, already-built, unmodified* artifact (re-verify its hash first; no rebuild required, since the EXE still exists and its hash is unchanged), using a capture method that reliably surfaces `Process.ExitCode` (e.g. `-Wait` combined with a subsequent `$LASTEXITCODE`/`Start-Process -Wait -PassThru` pattern, or reading the exit code via `Wait-Process -PassThru` semantics that don't rely on a live handle after `Refresh()` calls) — or an explicit governance amendment to ET-114 stating what, if anything, may substitute for the literal value. *Blocks ET-114 acceptance:* Yes.

**F-2 (Critical, Blocking).** The "at most one smoke attempt" boundary in ET-114 §6 is undefined as to whether a harness invocation that fails before process creation consumes the attempt. The execution session resolved this ambiguity unilaterally, in its own favor, citing no Work Order text or repository precedent for the specific rule it applied. *Failure mode:* if the stricter reading is later judged correct, the entire §8.2 canonical smoke — despite being well-instrumented and largely successful — is an unauthorized second attempt and the whole frozen-smoke phase would need to be treated as void, not merely incomplete. *Minimum remediation:* a governance clarification (either amending ET-114 itself, if still open, or a successor Work Order / GOV cycle) that explicitly defines the smoke-attempt boundary, applied prospectively; this review does not assert which definition is correct, only that one must be established by governance authority rather than by the executing session. *Blocks ET-114 acceptance:* Yes.

**F-3 (Medium, non-blocking on its own).** `tasks/ET-114-...-execution-record.md` and `evidence/et-114/` remain untracked/uncommitted. This matches this repository's own established, already-accepted pattern of deferring the commit to a later `GOV-` reconciliation cycle, and this review independently re-verified the one artifact whose integrity matters most (the EXE itself, by hash). It is disclosed because, absent a commit, none of this evidence is yet git-tamper-evident, and F-1/F-2's remediation should not be considered closed merely by editing these same untracked files in place. *Minimum remediation:* commit the execution record (and, per this repository's pattern, the evidence directory) together with whatever successor governance action resolves F-1/F-2, not before. *Blocks ET-114 acceptance:* No, on its own — but future reliance on this evidence bundle for any release decision should not proceed while it remains uncommitted.

**F-4 (Low, Observation).** The isolated build worktree at `C:\tmp\et114-edc74af-20260817-source` was removed after use and is absent from `git worktree list`, so this review could not independently re-inspect its mid-build state; it relied on the captured JSON plus the surviving, independently re-hashed artifact. This is expected housekeeping, not a defect. *Blocks ET-114 acceptance:* No.

**F-5 (Low, Observation).** `smoke-tooling-note.md`'s causal explanation for the exit-code gap (a suppressed non-terminating .NET exception on `$proc.ExitCode`) is not directly evidenced and is in tension with the fact that later fields in the same unguarded code path were successfully computed and persisted. The bottom-line fact (exit code not captured) is unaffected, but the stated *cause* should not be treated as confirmed. *Blocks ET-114 acceptance:* No.

## 10. Verdict

**Rejected.**

The canonical build (§5 above) is unambiguously PASS and independently corroborated down to the artifact's own SHA-256. The frozen smoke is well-instrumented and every directly observable criterion except one was independently confirmed. Neither of those facts is in dispute. But two mandatory ET-114 acceptance conditions are not met on the evidence: the literal exit-code-`0` requirement is unverifiable (F-1), and the single-smoke-attempt boundary that the canonical smoke evidence depends on for its own authorization is governed by an ambiguity the execution session resolved unilaterally rather than by cited authority (F-2). Per this review's governing instruction, neither may be downgraded to a non-blocking observation merely because the surrounding evidence is otherwise strong. Both are Blocking. The verdict is therefore Rejected, not "Approved with Observation" and not "substantially PASS."

This verdict is a statement about evidentiary completeness and governance authorization, not a claim that the candidate build or artifact is defective. The build is real, deterministic, and hash-verified; the smoke almost certainly succeeded in the ordinary sense. What is missing is the specific, literal proof ET-114 itself demands, and a governance-authorized answer to a question ET-114 left open.

## 11. Release authorization

**Not authorized by this review.** No ZIP, tag, push, GitHub Release, publication, blocker discharge, RR-005 authorization, or v0.3.0 release declaration was found to have occurred under ET-114, and none is authorized here. `git ls-remote origin main` independently confirms `origin/main` remains at `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`, unchanged and behind local `HEAD` by 159 commits — nothing from this repository's recent work, including this review, has been pushed.

## 12. Next minimum step

A new, appropriately authorized governance action (a successor Work Order, or an explicit ET-114 amendment if the Work Order is still considered open) must (a) define, prospectively, what constitutes a "smoke attempt" for the purposes of ET-114 §6 and any successor Work Orders, and (b) authorize exactly one differently-instrumented smoke re-run against the *existing, unmodified* `WAR Pro.exe` artifact (hash `a5e8bc4f80822860c183c032c803ff4223026025bbfa92d043d0effc8bf62dba`, independently re-verified unchanged by this review) solely to capture the literal `exit_code` value — no rebuild is implied or required by this step, since the artifact's binding to Candidate `C` is not in question. This review does not select an interpretation of F-2 on the governance authority's behalf.

## 13. Explicitly Not Performed

This session did not perform: any rebuild; any frozen-smoke relaunch; any repair, edit, or supplementation of `evidence/et-114/` or the execution record; any release ZIP; any tag; any push; any GitHub Release; any publication; any blocker discharge; any modification to ET-114, IR-174, Candidate `C`, `desktop_app.spec`, packaging hooks, runtime code, tests, or release documents; and no execution of the Candidate A interpreter or the candidate `WAR Pro.exe` (the artifact was hashed on disk, never launched, by this review).

## IR-175 path

`tasks/IR-175-organization-independent-review-of-et-114-v0.3.0-fresh-candidate-build-execution-record.md`

## Review commit

To be recorded after this file is committed as exactly one local commit containing only this path (see repository commit policy in §14 of the review request this document responds to). Not yet committed as of this document's authoring.

---

**IR-175 REJECTED — ET-114 EXECUTION EVIDENCE INSUFFICIENT: EXIT CODE 0 UNVERIFIABLE (F-1) AND SMOKE-ATTEMPT-COUNT GOVERNANCE AMBIGUITY UNRESOLVED (F-2). NO RELEASE ACTION AUTHORIZED.**
