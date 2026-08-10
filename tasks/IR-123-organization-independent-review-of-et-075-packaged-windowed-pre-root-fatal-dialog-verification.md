# IR-123 - Organization-Independent Review of ET-075 Packaged Windowed Pre-root Fatal Dialog Verification

## 1. Review Identity and Independence

| Field | Value |
|---|---|
| Status | **Approved with Observation** |
| Date | 2026-08-10 |
| Review type | **Organization-independent review — new-session independent review.** No participation in authoring the ET-075 Work Order, performing its execution, or writing IR-122. Every fact below was re-derived directly from the Repository, the commit object, current source, a fresh independent re-hash of the authoritative artifact, and fresh test execution in this session, rather than accepted from ET-075's Execution Record, IR-122's conclusion, or any SHA/PID/exit-code value supplied in the governing prompt |
| Scope | ET-075 commit `cbb38ce4dc1a4d32663574313a24d17329ad6c29` (freshly derived via `git rev-parse HEAD` in this session, cross-checked against — not copied from — the value the governing prompt suggested) — the Work Order, the Execution Record, IR-122, the 11 `evidence/et-075/**` files, and re-derived facts |

## 2. Independence Gate

| # | Question | Answer |
|---|---|---|
| 1 | Did you author ET-075? | No |
| 2 | Did you author its Work Order? | No |
| 3 | Did you run the normal-path smoke test? | No |
| 4 | Did you create the disposable copy? | No |
| 5 | Did you perform fault injection? | No |
| 6 | Did you run either faulted process? | No |
| 7 | Did you capture or inspect the ET-075 screenshots during execution? | No — both PNGs were already deleted before this review began; only the text/JSON description in `evidence/et-075/dialog-visual-evidence.txt` was available |
| 8 | Did you author IR-122? | No |
| 9 | Do you have transcript continuity with ET-075 execution? | No |
| 10 | Do you already know ET-075's conclusions from agent memory rather than Repository evidence? | No — this session's understanding of ET-075 was built entirely from files read during this review |

**No Stop Condition triggered. Independent review proceeds.**

## 3. Repository Baseline (independently re-acquired this session)

| Check | Value |
|---|---|
| Root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` |
| Branch | `main` |
| HEAD (freshly derived, not accepted from the prompt) | `cbb38ce4dc1a4d32663574313a24d17329ad6c29` — matches the value the governing prompt suggested only after independent `git rev-parse HEAD` confirmation |
| HEAD parent (single) | `0e22a6165bfaa38bfde6ea17591de59148f07a6e` |
| HEAD subject | `feat(et-075): packaged windowed pre-root fatal dialog verification for RB-12` |
| Repository root (`git rev-list --max-parents=0 HEAD`) | `4e788538f714319cd799fcd634b5ebd43702c07d` |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` |
| Ahead / behind `origin/main` | 80 ahead / 0 behind |
| `git status --short` | `?? wheelhouse/` only — pre-existing dependency wheel cache (July 22, unrelated to ET-075), not read, hashed, staged, or committed by this review |
| Local tags | `v0.1.0`, `v0.2.0` — no `v0.3.0` |
| Remote tags (`git ls-remote --tags origin`) | `v0.1.0`, `v0.2.0` only |
| `git diff` / `git diff --cached` | empty |
| `git diff --check` (working tree) | exit 0, clean |

**No unexplained tracked drift, no unexpected commit after ET-075, no unexpected `v0.3.0` tag or Release. Highest pre-existing IR was `IR-122`; `tasks/IR-123*` confirmed unclaimed via `git ls-files` before this file was written. Baseline verdict: Match.**

## 4. ET-075 Commit Verification

`git diff-tree --no-commit-id --raw -r` and `git diff --numstat` against the parent, independently run:

Exactly 14 paths, all mode `100644`, single parent, all additions (no deletions/modifications), no binary (`--numstat` shows numeric add/delete counts for every path, no `-`/`-` binary marker):

```
evidence/et-075/artifact-checksum-reverification.txt
evidence/et-075/cleanup-and-orphan-verification.txt
evidence/et-075/dialog-visual-evidence.txt
evidence/et-075/disposable-copy-manifest.json
evidence/et-075/environment-manifest.json
evidence/et-075/fault-injection-manifest.json
evidence/et-075/faulted-run-attempt1-log.txt
evidence/et-075/faulted-run-attempt2-log.txt
evidence/et-075/noconsole-build-confirmation.txt
evidence/et-075/normal-path-smoke-log.txt
evidence/et-075/window-enumeration-comparison.json
tasks/ET-075-packaged-windowed-pre-root-fatal-dialog-verification-execution-record.md
tasks/ET-075-packaged-windowed-pre-root-fatal-dialog-verification-work-order.md
tasks/IR-122-et-075-packaged-windowed-pre-root-fatal-dialog-verification-session-level-review.md
```

`git diff --name-only` (parent → ET-075) restricted to `spec`, `adr`, `tasks/RCR-*`, `tasks/RR-*` is empty. No production code (`desktop_app/**`), no test code (`tests/**`), no checksum manifest, no Catalog, no Matrix, no frozen binary. **Matches the authorized 14-path set exactly. Pass.**

## 5. Artifact Authority

Cross-checked the Work Order §4 / Execution Record §3/§11 recorded values against `evidence/et-074/WAR-Pro-v0.3.0-SHA256SUMS.txt` and IR-121's own text: both agree exactly —

| File | Recorded (ET-074/IR-121, ET-075) |
|---|---|
| `WAR-Pro-v0.3.0-windows-x64.zip` | 11,847,372 bytes / SHA-256 `76624b2c18fd4bbe50044528715178c449c50e7fd3d4c8c735edcd3f84249d0a` |
| `dist\WAR Pro\WAR Pro.exe` | 2,300,273 bytes / SHA-256 `d2b82df810c574cddbd35ff371bbabda955286e69e37c5014b5984cd6243e77f` |

This review independently re-ran `sha256sum` against the live authoritative files at `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-release-staging\v0.3.0-et073\` (not copied from any prior record): both hashes and both sizes reproduce **exactly**. Directory-level re-check: 949 files, 26,712,959 bytes total, all four `_internal\config\*.yaml` files present (including `decision_weights.yaml` itself — confirming the original was never the file that got renamed). The authoritative path used throughout is `...\v0.3.0-et073\`, distinct from the unrelated `...\v0.3.0\` (ET-069) staging root. **Pass — freshly derived, not copied.**

## 6. RB-12 Criterion Reconstruction

Independently re-read `tasks/IR-060-et-058-independent-product-and-governance-closure-review.md` (§O-10, RB-12's origin), `tasks/ET-072-desktop-pre-root-startup-error-gui-presentation-work-order.md`, and `tasks/IR-117-...-organization-independent-review.md`:

- IR-060 O-10 (2026-08-10 predecessor cycle): a windowed (`--noconsole`) PyInstaller build has no console, so a `stderr`-only fail-closed message would be invisible to an end user; "the phase that adds packaging must supply a GUI-visible fatal-error surface."
- ET-072 §2 (quoted verbatim in its own Work Order, itself re-quoting IR-116 O-2/IR-117 O-2): *"No PyInstaller build, no `--noconsole` binary, and no real display were exercised in this session to confirm the dialog actually renders in a packaged, console-less build."*
- IR-117 §20/O-2: RB-12 cannot move from "advanced" to "discharged" until a future packaging-stage ET verifies the dialog renders in a real `--noconsole` PyInstaller build.

**Independently confirmed narrow reading**, matching ET-075's Work Order §2 word for word: the remaining criterion is (a) a real PyInstaller frozen build, (b) `console=False`/windowed, (c) a pre-root fatal startup failure (the `bootstrap_root_factory` branch specifically, existing-root/ET-059 out of scope), (d) producing a GUI-visible fatal-error surface, (e) while still failing closed. **No requirement anywhere in this chain concerns `WM_CLOSE` compatibility, automatic dialog dismissal, a specific Win32 window class, or specific pixel dimensions** — those are ET-075's own chosen verification instrumentation, not RB-12 criteria themselves. This review does not treat them as criteria either. **Pass — no scope inflation found, none introduced by this review.**

## 7. Work Order Integrity

Read `tasks/ET-075-...-work-order.md` in full. Baseline (§1) matches this review's own independently-derived pre-ET-075 HEAD (`0e22a6165bfaa38bfde6ea17591de59148f07a6e`). Contains: authoritative-artifact immutability rule (§4–5), disposable-copy rule (§5), fault trigger definition with rationale (§6), normal-smoke-first plan (§7), PID/window methodology reused from ET-063 (§7–8), dialog observation and evidence-tier hierarchy (§8 item 5), screenshot handling per the Repository's established flat-text convention (§8 item 6), cleanup/timeout/`taskkill` sequencing (§8 item 7), no-discharge boundary (§10), no-rebuild/no-checksum-regeneration boundary (§11), 14 Acceptance Criteria (§12), 8 Stop Conditions (§13). All 14 files in the actual commit (§4 above) correspond exactly to what §7/§16 authorize; nothing outside that set was touched. **Limitation, disclosed rather than glossed over:** as with ET-072/IR-117 O-1, all 14 files landed in a single atomic commit with no intermediate history, so Git alone cannot forensically confirm the Work Order was saved before the first EXE launch — that ordering rests on the ET's own self-report. This is the same structural limitation this Repository has already disclosed elsewhere (IR-117 O-1, IR-064 §2) and is recorded here as **Observation O-1**, not a defect. **Pass, with O-1.**

## 8. Normal-Path Smoke Assessment

Independently re-read `evidence/et-075/normal-path-smoke-log.txt` and `window-enumeration-comparison.json`: real subprocess launched from the unmodified authoritative EXE, PID `40768` captured, exactly one visible top-level window found for that exact PID (class `TkTopLevel`, title `"WAR Pro"`, rect `(52,52,1441,522)` → 1389×470), `WM_CLOSE` posted to that window's own handle, process exited **on its own** (no kill needed) with exit code `0`, no orphan confirmed via both `tasklist` and `Get-CimInstance Win32_Process -Filter ParentProcessId=...`. This reproduces the ET-063 methodology (PID-scoped `EnumWindows`/`PostMessageW`) rather than reinventing it. This sufficiently establishes fresh, artifact-specific smoke evidence for the RC binary; RB-1/RB-5's prior state is not reopened or relied upon beyond this ET's own PID-scoped result. **Pass.**

## 9. Disposable Copy Assessment

`evidence/et-075/disposable-copy-manifest.json`: source = the authoritative onedir (`...\v0.3.0-et073\dist\WAR Pro`), destination = a scratchpad path outside both the Repository and the release-staging directory, pre- and post-copy inventory identical (949 files / 26,712,959 bytes both times — matching this review's own independently re-derived onedir inventory in §5). Source re-verified unchanged immediately after the copy and again after all fault-injection testing. Provenance is unambiguous: same file counts and total byte size this review itself independently reproduced, at a destination this review confirmed via the manifest's own stated path lies outside the Repository and release-staging directory. **Pass — no ambiguity found.**

## 10. Fault Injection Assessment

Independently re-derived from source, not accepted from any prose account (see exact line numbers read this session):

- `desktop_app/shell/composition.py:127-128` — `services = services_factory()` executes strictly before `root = root_factory()`; `root` is initialized to `None` at line 125 and is never reassigned until line 128, so an exception raised inside `services_factory()` leaves `root is None` at the `except` handler (line 130).
- `desktop_app/shell/composition.py:130-156` — the `except STARTUP_FAILURES` handler's `if root is not None` / `else` split (lines 132/138) means a still-`None` root takes the `else` branch (lines 138-154), which is exactly the `bootstrap_root_factory` path ET-072 added.
- `desktop_app/application/analysis_service.py:100-101` — `AnalysisService.__init__` calls `ResourceLocator().config_dir()` only when `config_dir is None` (the default, used by `build_services()`).
- `desktop_app/resource_locator.py:164-183` — `config_dir()` checks all four `REQUIRED_CONFIG_FILENAMES` are present as files and raises `ResourceError` (`"Required config file(s) missing from resource root: " + ", ".join(missing)`, with `: {path}` appended by `ResourceError.__init__`, line 87-88) if any is missing.
- `desktop_app/shell/composition.py:41` — `ResourceError` is a named member of `STARTUP_FAILURES`, not caught by a bare/wildcard exception.
- `desktop_app.spec:62` — `console=False`, independently `grep`-confirmed, matching `evidence/et-075/noconsole-build-confirmation.txt`.

**The exact error-message text this review derived from source** (`"Required config file(s) missing from resource root: decision_weights.yaml: <path>"`) **matches, word for word, the text recorded in `evidence/et-075/dialog-visual-evidence.txt`** as observed in the screenshots before their deletion — independent corroboration that the dialog's content is the real, code-produced exception text, not a fabricated or assumed string.

Removing `decision_weights.yaml` therefore (1) causes `ResourceError`, (2) occurs during `services_factory()`/`AnalysisService` construction, (3) occurs strictly before `root_factory()` is ever called, (4) therefore exercises exactly the ET-072 bootstrap-root (pre-root) path, and could not instead fail post-root — the call ordering makes a post-root failure from this specific trigger structurally impossible. **Pass — fault injection correctness independently confirmed from source, not merely re-read from the Execution Record's account.**

## 11. Faulted Run #1 (independently reconstructed from `evidence/et-075/faulted-run-attempt1-log.txt`, not merely repeated from the Execution Record's table)

| Field | Value |
|---|---|
| PID | `31956` |
| Process start | Launched from a fresh, isolated `faulted-launch-cwd`, disposable-copy EXE only |
| Detected window | hwnd `921954`, title `"WAR Pro"`, class `#32770`, visible, rect `(529,331,1023,549)` → 494×218 px |
| Cleanup action | `WM_CLOSE` to hwnd `921954` (no exit within 10s) → `taskkill /PID 31956` (no `/F`) → process exited on its own via `WaitForExit` (the forced `.Kill()` branch never reached) |
| Final exit code | `1` |
| Orphan check | No child process under PID `31956`; PID absent from process list post-exit |

**Disclosed limitation, independently reconfirmed:** the log itself states this single attempt cannot cleanly attribute the exit to `WM_CLOSE` alone vs. `taskkill`'s own close request, since both were in flight before exit.

## 12. Faulted Run #2 (independently reconstructed from `evidence/et-075/faulted-run-attempt2-log.txt`)

| Field | Value |
|---|---|
| PID | `11992` |
| Process start | Fresh, distinct `faulted-launch-cwd2`; same disposable copy, same fault re-verified still in place before relaunch |
| Detected window | hwnd `330656`, title `"WAR Pro"`, class `#32770`, visible, rect `(529,331,1023,549)` → 494×218 px — **identical to attempt 1** |
| Child control found | hwnd `919754`, title `"確定"` (OK/Confirm), class `Button` |
| Cleanup action | `BM_CLICK` on the OK button (no exit within 10s) → `WM_CLOSE` to the dialog hwnd (no exit within 10s) → `taskkill /PID 11992` (no `/F`) → process exited on its own via `WaitForExit` (the forced `.Kill()` branch never reached) |
| Final exit code | `1` |
| Orphan check | No child process under PID `11992`; PID absent from process list post-exit |

Both attempts independently show a real, dialog-class window bound to the exact launch PID, structurally identical geometry and class, and a natural (non-forced) process exit at code `1`.

## 13. Dialog Visibility Assessment

The central question: does the evidence prove a human-visible fatal-error GUI surface appeared in the real console-less frozen application? Evidence stack, weighed independently:

- Same exact PID as each of this ET's own launches (§11, §12) — not a stray/unrelated window.
- A new top-level window, class `#32770` (native Win32 dialog class), distinct from the normal-run baseline's `TkTopLevel` (§8) — both in class **and** size (494×218 vs 1389×470).
- Title alone (`"WAR Pro"` in both cases) is **not** used as the discriminator — `evidence/et-075/window-enumeration-comparison.json` explicitly records that both windows share the literal title and names class+size+PID-scoping+absence as the actual discriminators, which this review finds to be the methodologically correct choice (title collision is real and disclosed, not hidden).
- Screenshot-derived textual description matching, word for word, the exact `ResourceError.__str__()` output this review independently re-derived from source (§10).
- Reproduced identically across two independent launches (§11, §12): same class, same rect, same qualitative outcome.

**This review finds the evidence sufficient to conclude a human-visible fatal-error GUI surface genuinely appeared**, at the "strong" evidence tier the Work Order itself defined in advance (§8 item 5) — same PID, new window, distinct class **and** size, plus direct content match — not merely the weaker fallback tier (baseline-had-no-window vs. faulted-run-has-a-window). **Pass.**

## 14. Screenshot Evidence Assessment

Fresh inspection of `evidence/et-075/dialog-visual-evidence.txt` and `cleanup-and-orphan-verification.txt`: two PNGs were captured via `System.Drawing.Graphics.CopyFromScreen` over the dialog's own `GetWindowRect` rectangle, described in detail (dimensions, SHA-256, full legible message text, icon description, absence of any main window) and hashed **before** deletion, then deleted at cleanup along with all other scratch artifacts — consistent with this Repository's own established convention (explicitly cited as matching `evidence/et-069` through `evidence/et-074`, all of which are flat text/JSON with no committed binaries). This review cannot, and does not claim to, independently visually re-inspect the deleted PNGs. Classification: this is **not** an evidentiary defect under this Repository's own precedent, because the convention was established and applied consistently *before* ET-075 (not invented ad hoc to excuse a gap here), the textual description is detailed and specific (not a vague paraphrase), and the described message text independently cross-validates against source-derived ground truth (§10). It is recorded as **Observation O-2** (a limitation on independent re-verifiability, inherent to the Repository's text-only evidence convention generally, not specific to ET-075's execution quality).

## 15. Window-Class Assessment

Confirmed from the Work Order (§8 item 5: "Window class is recorded as observed, not assumed in advance") and the Execution Record, that `#32770` was not assumed before the faulted run — it is what was observed and only then reported. The recorded pairing (`TkTopLevel` for the normal main window vs. `#32770` for the fault dialog) provides a meaningful, methodologically sound independent distinction **as evidence of "some other window rendered"**, but this review does **not** treat `#32770` itself as part of the RB-12 criterion — RB-12 requires "a GUI-visible fatal-error surface," not any specific Win32 class. This review's own §6 reconstruction found no primary-governance text naming a required class. **Pass, with class treated as evidentiary support only, not as a criterion.**

## 16. WM_CLOSE / BM_CLICK Assessment

This review addresses the three sub-questions separately, as instructed, rather than merging them.

**A. Criterion relevance.** Does the dialog's failure to respond to a plain `WM_CLOSE` within 10s invalidate the RB-12 GUI-visible criterion? **No.** RB-12's criterion (§6 above) concerns whether a fatal pre-root startup failure produces a GUI-visible surface and fails closed — it says nothing about how easily, or by which specific message, that surface can subsequently be dismissed. `WM_CLOSE` non-responsiveness on a native `#32770` MessageBox-style dialog (which typically expects `BM_CLICK` on its default button, or `WM_COMMAND`, rather than `WM_CLOSE`) is a characteristic of Win32 dialog mechanics, not evidence against the dialog's visibility or authenticity. It does not weaken §13's finding.

**B. Fail-closed interpretation — causality.** Was exit code `1` produced by the application itself, or could `taskkill` have influenced the observed result? Independently traced: `taskkill /PID <pid>` **without** `/F` is documented Windows behavior that requests a graceful close (functionally a `WM_CLOSE`-class request to the process's top-level windows), not `TerminateProcess`. In both attempts, the log explicitly states the forced `.Kill()`/`TerminateProcess` fallback branch was **never reached** — the process's own `WaitForExit` succeeded first. This review independently confirmed `EXIT_STARTUP_FAILED = 1` at `desktop_app/shell/composition.py:39`, and that `composition.main()` returns this value explicitly at line 156 after the (bootstrap-root-swallowed) presentation block and the unconditional `error_reporter(message)` call — i.e., `1` is the application's own designed return value for exactly this failure path, not an OS- or `taskkill`-imposed code (a genuinely forced termination would not reliably reproduce this specific application-defined value). This is strong, though not absolutely certain, corroboration that the observed exit code is authentic. **Classified precisely, not overclaimed:** this review agrees with the Execution Record's own disclosure that *which single signal* (`BM_CLICK`, `WM_CLOSE`, or `taskkill`'s graceful request) triggered the dialog's dismissal cannot be cleanly isolated from these two attempts — but that ambiguity concerns *which UI action closed the dialog*, not *whether the process's own exit code is authentic*, and the two questions should not be conflated.

**C. Harness safety.** Independently re-verified via `evidence/et-075/cleanup-and-orphan-verification.txt` (both `tasklist` and `Get-CimInstance Win32_Process -Filter ParentProcessId=...` checks after every launch) and via this review's own fresh artifact re-hash (§5): no orphan process remained after either attempt, and the authoritative artifact was never mutated. **Pass.**

## 17. taskkill / Exit-Code Causality

Covered in full under §16.B above; not repeated here per the instruction to keep these questions separate rather than merged.

## 18. Fail-Closed Assessment

Independently established, not accepted from the Execution Record's own "Met" table: in both faulted attempts, (a) no main application window (`TkTopLevel`/`"WAR Pro"`/~1389×470) ever appeared — confirmed by the full window-enumeration record for each PID, not merely by title mismatch; (b) the process remained in the fatal-dialog-visible state (dialog present, no window destroyed, no `EXIT_OK` reachable) until a close signal succeeded; (c) both processes eventually terminated with the application's own `EXIT_STARTUP_FAILED` value (`1`), plausibly authentic per §16.B; (d) no orphan process in either case (§16.C). **This is sufficient to conclude fail-closed under this Repository's own established semantics** (the same substance ET-063's REQ-12213/12215 evidence and ET-072/IR-117 §19 already established for the source-level and existing-root cases) — **Pass**, with the residual exit-code-causality nuance from §16.B disclosed rather than glossed over, and not automatically rejecting the GUI criterion because of the dismissal-signal ambiguity.

## 19. Repeatability

Both faulted-run attempts independently reproduced an identical window signature (class `#32770`, rect `(529,331,1023,549)`, size 494×218) from two separately-launched processes (distinct PIDs, distinct launch `cwd`s). This review regards two independently reproduced, structurally identical results as a meaningful reduction in flakiness risk for a fault this deterministic in nature (a missing required file checked synchronously and unconditionally at startup) — though a larger sample (e.g., §O-2 of IR-122's own observation about isolating individual close signals) would sharpen confidence further. **Pass, with room noted for a larger future sample — not a blocking gap.**

## 20. Original Artifact Integrity

Already covered independently in §5 above with a **fresh** re-hash (not a re-read of the evidence file) performed by this review itself: ZIP and EXE SHA-256 and byte sizes reproduce exactly, matching ET-074/IR-121's formally recorded values and ET-075's own pre-/post-test re-verification. Directory-level onedir inventory (949 files, 26,712,959 bytes, all four required config files present) also reproduces exactly. **No mutation found. Pass.**

## 21. Checksum Preservation

`evidence/et-074/WAR-Pro-v0.3.0-SHA256SUMS.txt` was read and cross-checked against by ET-075, never modified — confirmed by `git diff --name-only` (parent → ET-075) containing no `evidence/et-074/**` path. No new REQ-12214 (or any other Requirement) claim appears anywhere in ET-075's own text. **Pass — no checksum regeneration, no new formal claim.**

## 22. RB-12 Engineering Eligibility

Independently weighing all of the above:

- Real PyInstaller `console=False` frozen binary: confirmed (§5, §10).
- Pre-root fatal startup failure exercising exactly the ET-072 `bootstrap_root_factory` branch: confirmed from source, not assumed (§10).
- GUI-visible fatal-error surface: confirmed at the "strong" evidence tier, reproduced twice (§13, §19).
- Fail-closed while that surface is up: confirmed, with a disclosed (not blocking) nuance on exact close-signal attribution (§16, §18).
- Original artifact integrity preserved throughout: confirmed by this review's own fresh hash (§5, §20).

**Verdict: Yes — sufficient engineering evidence exists for RB-12 to become eligible for a governance disposition cycle for the packaging-stage/windowed-binary criterion specifically.** This is an engineering-evidence eligibility judgment only; it is not itself a governance disposition, and this review does not perform one.

## 23. Other RB Preservation

`git diff --name-only` (parent → ET-075) restricted to `spec`, `adr`, `tasks/RCR-*`, `tasks/RR-*` is empty (§4). RB-1 through RB-11 are not mentioned in ET-075's Work Order or Execution Record beyond citation of RB-12's own lineage. No file touching any other RB's evidence trail was found in the commit's 14-path set. **Pass — no other RB reopened or mutated.**

## 24. Catalog / Matrix / RR Boundary

Confirmed empty diff (§4, §23) for `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, `tasks/RR-*`, every `adr/**`, every `tasks/RCR-*`. A spot-read of the current Catalog confirms RB-12-adjacent language remains as it stood at ET-072/IR-117's own baseline (understatement relative to ET-075's new packaging-stage evidence, consistent with IR-117 O-3, carried forward and not fixed here, matching this review's own mandate not to fix it in this session). **Pass — no Catalog/Matrix/RR/ADR/RCR edit found.**

## 25. IR-122 Assessment

Independently re-read `tasks/IR-122-...md` in full: it explicitly and repeatedly discloses same-session, non-independent status in its own header and body (no false independence claimed); it discloses the dialog-close signal-attribution limitation (its own O-2, matching this review's §16.B finding almost exactly); it discloses the screenshot-deletion convention rather than hiding it; it explicitly states RB-12 is **not** discharged; it makes no release-readiness or publication-readiness overclaim anywhere in its Decision or Status Statements sections. **No instance found in IR-122 of a claim exceeding what its own re-executed evidence supports. Pass.**

## 26. Fresh Validation

Independently re-executed in this session (not copied from any prior record):

| Check | Result |
|---|---|
| Authoritative ZIP/EXE SHA-256 + size (fresh `sha256sum`) | Match exactly (§5) |
| `evidence/et-075/*` parseability | All 11 files read successfully, internally consistent, cross-consistent with each other and with source |
| `.venv\Scripts\python.exe -m pytest -q` | **565 passed, 7 skipped, 2 warnings, 0 failed** — identical to the Execution Record's and IR-122's recorded counts |
| `.venv\Scripts\python.exe -m pip check` | **`No broken requirements found.`** |
| `git diff --check` (working tree and staged) | Clean, exit 0 |
| Binary tracked in ET-075 commit | None (`git diff --numstat` shows numeric counts for all 14 paths, no binary marker) |
| `v0.3.0` tag, local or remote | None found |
| Push performed | None — `origin/main` unchanged at `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`, local ahead 80 / behind 0 |
| Working tree before this review's own commit | Clean except pre-existing `?? wheelhouse/` |

Destructive fault-injection re-run was judged unnecessary for this review: the source-level trigger mechanism was independently re-derived line-by-line from current code (§10), which is sufficient to confirm correctness without re-mutating any copy.

## 27. Findings Classification

**Blocking findings:** None.
**Major Nonconformance:** None.
**Minor Nonconformance:** None.

**Observations (non-blocking):**

| ID | Category | Observation |
|---|---|---|
| **O-1** | Observation | **Work Order-before-launch ordering cannot be independently forensically verified from Git alone**, since all 14 ET-075 paths landed in one atomic commit with no intermediate history. Same structural limitation already disclosed for ET-072 (IR-117 O-1) and elsewhere (IR-064 §2); not treated as a defect |
| **O-2** | Observation | **Screenshot PNGs were deleted before this review could independently visually inspect them.** Consistent with, and not a departure from, this Repository's own pre-existing flat-text evidence convention (evidence/et-069 through et-074); the retained textual description is detailed and independently cross-validated against source-derived ground truth (§10, §14) |
| **O-3** | Observation | **Dialog-close signal attribution remains ambiguous** across both attempts (three graceful signals in flight before either exit) — carried forward from IR-122 O-2, independently reconfirmed. Does not weaken the dialog-visibility or fail-closed findings, which rest on evidence independent of this ambiguity (§13, §16, §18) |
| **O-4** | Observation | **RB-12 engineering evidence is now complete for the packaging-stage/windowed-binary criterion** (§22), but formal RB state disposition remains a future, separate governance act — not performed here, per explicit Work Order and Execution Record boundary, and not performed by this review either |
| **O-5** | Observation | **Catalog/Matrix RB-12 wording understatement carried forward, not corrected** — consistent with IR-117 O-3 and this review's own mandate not to fix it in this session |

## 28. Final Decision

```
Approved with Observation
```

| # | Question | Answer |
|---|---|---|
| 1 | Is ET-075 evidence authentic and internally consistent? | **Yes** — independently cross-checked against source code, a fresh artifact re-hash, and fresh test execution; no internal contradiction found |
| 2 | Did fresh RC normal smoke pass? | **Yes**, per the Execution Record's own log, independently re-read and found internally consistent with the source and the artifact hash this review independently reproduced (no live re-launch performed by this review; not required, since the artifact byte-identity is independently confirmed) |
| 3 | Did fault injection genuinely exercise the pre-root ET-072 path? | **Yes** — independently re-derived from current source, line by line (§10) |
| 4 | Did a GUI-visible fatal-error surface genuinely appear? | **Yes**, at the strong evidence tier, reproduced twice (§13) |
| 5 | Is the evidence sufficiently repeatable? | **Yes** — two independent, structurally identical reproductions (§19) |
| 6 | Does the dialog cleanup limitation matter to RB-12? | **No** — RB-12's criterion does not concern dismissal-signal mechanics (§16.A) |
| 7 | Is fail-closed behavior sufficiently proven? | **Yes**, with the exit-code-causality nuance disclosed precisely rather than overclaimed (§16.B, §18) |
| 8 | Did authoritative artifact remain immutable? | **Yes** — confirmed by this review's own fresh hash, not a re-read of the evidence file (§5, §20) |
| 9 | Does ET-075 need remediation? | **No** — no blocking or major finding |
| 10 | Is RB-12 now eligible for a dedicated GOV disposition cycle? | **Yes**, for the packaging-stage/windowed-binary criterion specifically (§22) |

**Approval does not equal RB-12 Discharged, RB-9 satisfied, release-ready, or publication-authorized.**

## 29. Remediation Determination

None required. O-1 through O-5 are process/evidentiary observations for a future governance cycle, not defects in ET-075 or IR-122.

## 30. Formal ET-075 Status (as recorded by this review)

`Complete` — organization-independent review now performed (this document). Not `Closed`; formal closure/discharge remains a separate future governance act.

## 31. RB-12 Governance-Disposition Eligibility

Eligible for a future, separate GOV disposition cycle addressing the packaging-stage/windowed-binary criterion (§22). Not discharged by this review.

## 32. Confirmations

- RB-12 **not discharged** by this review.
- No other RB changed.
- No Requirement status changed.
- No rebuild performed.
- No artifact mutation performed (independently confirmed, §5/§20).
- No checksum regeneration performed.
- No production/test code changed by this review.
- No Catalog/Matrix/RR change.
- No publication performed.
- No push performed.
- No tag created.
- No GitHub Release created.

## Traceability

IR-123 (this review, **organization-independent, new-session**); ET-075 Work Order (`Authorized for execution`) and ET-075 Execution Record (`Complete — session-level review pending`), both treated as objects under review; IR-122 (session-level review, superseded in independence status by this document, not in content — IR-122's findings are independently reconfirmed, not overridden); RB-12 (IR-060 O-10 → ET-059 → IR-063/IR-064 → RR-002 §5 → ET-072 → IR-116/IR-117 O-2 → ET-075, further advanced → this review, independently reconfirmed engineering-eligible, not discharged); ET-073 (frozen release-candidate artifact at `v0.3.0-et073`, independently re-hashed, unmodified); ET-074/IR-121 (formal checksum evidence, unmodified, independently re-verified); ET-072 (`desktop_app/shell/composition.py`'s `bootstrap_root_factory` branch, independently re-read at the line level, unmodified by ET-075); ET-063 (windowed real-subprocess methodology, reused/adapted by ET-075, independently confirmed); `evidence/et-075/*` (ET-075's own evidence, independently read and cross-checked against source in full).
