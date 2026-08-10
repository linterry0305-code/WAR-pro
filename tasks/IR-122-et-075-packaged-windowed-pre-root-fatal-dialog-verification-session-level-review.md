# IR-122 - ET-075 Packaged Windowed Pre-root Fatal Dialog Verification Session-Level Review

| Field | Value |
|---|---|
| Status | **Approved with Observation** |
| Date | 2026-08-10 |
| Scope | Review of ET-075: the Work Order, the Execution Record, `evidence/et-075/*`, and re-derived facts |
| Review independence | **Session-level review only.** Produced in the same working session, by the same agent, that authored the ET-075 Work Order and performed its execution. This document does not claim organization independence, and none was requested for this session |

## Independence limitation — read before relying on this review

```
Session-level review only
```

Per this repository's established precedent (IR-055→IR-056, IR-063→IR-064, IR-116, IR-118, IR-120), a further organization-independent review would ordinarily be required before ET-075 could be recorded `Closed`. This session was not instructed to produce one. ET-075's status therefore remains `Complete — session-level review pending`, not `Closed`. No successor IR identifier is claimed or reserved by this review.

## 1. Baseline

Re-verified: root, branch `main`, HEAD at execution start `0e22a6165bfaa38bfde6ea17591de59148f07a6e`, subject `docs(ir-121): organization-independently review et-074 formal checksum generation`, working tree `?? wheelhouse/` only before this ET's writes. **All match** the Work Order's §1. HEAD did not move at any point during this ET's execution (re-checked repeatedly, including immediately before this review).

## 2. Artifact authority

Cross-checked the Work Order §4's recorded size/hash table against `evidence/et-074/WAR-Pro-v0.3.0-SHA256SUMS.txt` and IR-121's own text — matches exactly. The authoritative path `...\v0.3.0-et073\` was used throughout, never the unrelated `...\v0.3.0\` (ET-069) staging root; every command in every log file this ET produced carries the `-et073` suffix explicitly. **Pass.**

## 3. Normal-path smoke result

Independently re-read `evidence/et-075/normal-path-smoke-log.txt`: real subprocess (pid `40768`), one visible window found for that exact pid (`TkTopLevel`, title `"WAR Pro"`, 1389×470), clean `WM_CLOSE`-triggered exit with code `0`, no orphan. Matches the technique disclosed in `tests/test_desktop_app_windows_smoke.py` (ET-063), reused rather than reinvented. **Pass.**

## 4. Fault-injection correctness

Re-derived independently from source (not accepted from the Execution Record's prose alone): `composition.main()`'s call order (`services_factory()` before `root_factory()`), `AnalysisService.__init__`'s `ResourceLocator().config_dir()` call when `config_dir` is `None`, and `ResourceLocator.config_dir()`'s explicit `REQUIRED_CONFIG_FILENAMES` completeness check raising `ResourceError`. Renaming `decision_weights.yaml` is confirmed to trigger exactly this path, strictly before any `Tk` root exists. No production file was modified — `git diff --name-only -- desktop_app` is empty for this ET. **Pass.**

## 5. Dialog visibility, PID/window binding

Both faulted-run attempts independently show: a window owned by the exact launch PID (`31956`, then `11992`), class `#32770` (distinct from the baseline's `TkTopLevel`), rect `(529,331,1023,549)` reproduced identically across both attempts. The screenshot description in `evidence/et-075/dialog-visual-evidence.txt` names the literal error text observed (*"Required config file(s) missing from resource root: decision_weights.yaml: ..."*), traced directly to `ResourceLocator.config_dir()`'s own message format — not a generic or assumed string. This reviewer finds the evidence tier claimed ("strong") justified: same PID, new window, distinct class **and** size, plus direct visual content match to the known exception text. **Pass.**

## 6. Dialog-close disclosure, independently assessed

The Execution Record §9 discloses, rather than glosses over, that plain `WM_CLOSE` did not dismiss the native `#32770` dialog within 10s in either attempt, and that the eventual exit in both attempts followed multiple graceful signals in sequence (attempt 2: `BM_CLICK` → `WM_CLOSE` → `taskkill` without `/F`) without a clean single-signal attribution. This reviewer regards this as an honest, non-overclaiming disclosure rather than a defect: the load-bearing facts — a real dialog appeared, no main window ever appeared, the process never reached `EXIT_OK`, and no forced `.Kill()`/`TerminateProcess` was ever invoked in either attempt — are independently supported by the raw log lines in both `evidence/et-075/faulted-run-attempt1-log.txt` and `-attempt2-log.txt`, not merely asserted. **Pass, with the disclosure itself treated as a strength, not a gap.**

## 7. Fail-closed exit

Both attempts: exit code `1` (matching `composition.EXIT_STARTUP_FAILED`), no main application window observed at any point, no orphan process confirmed via both `Get-CimInstance Win32_Process -Filter ParentProcessId=...` and a post-run `tasklist`/`Get-Process` check. **Pass.**

## 8. Original-artifact integrity, pre- and post-test

Re-read `evidence/et-075/artifact-checksum-reverification.txt` in full: two independent tools (`sha256sum`, `Get-FileHash`) agree pre-test; a third re-check with `Get-FileHash` post-test reproduces the identical hash and size for both files. Directory-level re-check (949 files, 26,712,959 bytes, all four required config files present) also matches pre- and post-test. **No mutation of the authoritative artifact occurred. Pass.**

## 9. Cleanup

`evidence/et-075/cleanup-and-orphan-verification.txt` and this session's own final scratchpad listing (empty) confirm the disposable copy, all `.ps1` helper scripts, their logs, both screenshot PNGs, and the launch-`cwd` scratch directories were all deleted after their content was transcribed into `evidence/et-075/`. No scratch tooling or binary artifact remains in the repository, the release-staging directory, or the scratchpad. **Pass.**

## 10. RB-12 non-discharge boundary

Independently re-read Execution Record §14: RB-12 is explicitly stated as "engineering evidence... complete and eligible for governance disposition" but **not discharged** by this ET, with the formal RB state change reserved for a future GOV cycle — mirroring ET-063's own REQ-12213/REQ-12215 treatment precisely, and matching Work Order §10's advance instruction. No `RB-12: Discharged` or equivalent claim appears anywhere in the Work Order, Execution Record, or evidence files. **Pass.**

## 11. No governance mutation, no other RB touched

`git diff --name-only -- spec adr "tasks/RCR-*" "tasks/RR-*"` → empty. `git status --short` shows only this ET's own new paths (`evidence/et-075/`, the two `tasks/ET-075-*` files, and this file) plus the pre-existing `?? wheelhouse/`. RB-1 through RB-11 are not mentioned in the Execution Record beyond the boundary statement itself. **Pass.**

## 12. Regression evidence

Re-executed independently in this session, not copied from the Execution Record:

| Suite | Recorded | Re-executed |
|---|---|---|
| Full regression | 565 passed, 7 skipped, 2 warnings, 0 failed | **565 passed, 7 skipped, 2 warnings, 0 failed** |
| `pip check` | clean | **`No broken requirements found.`** |
| `git diff --check` | exit 0 | **exit 0** |

Counts identical to the ET-072/IR-116 baseline (565/7/2) — consistent with the fact that this ET touched no test or production file. **Pass.**

## 13. Static boundary

`git diff --name-only -- desktop_app tests` → empty (this ET). `git ls-files "*.spec"` unchanged (the pre-existing `desktop_app.spec` was only *read*, `grep`-confirmed `console=False` at line 62, never edited — `git diff --name-only -- desktop_app.spec` empty). No tag, no push, no GitHub Release performed or attempted at any point. **Pass.**

## 14. Findings

**Blocking findings:** None. **Defects:** None. **Conditions:** None.

**Non-blocking observations:**

| ID | Observation |
|---|---|
| **O-1** | **Session-level only.** This review does not discharge the organization-independence requirement this repository's own precedent would otherwise call for; ET-075 stays `Complete — session-level review pending` |
| **O-2** | **Dialog-close signal attribution is disclosed as ambiguous, not clean**, across three graceful signals sent in quick succession in attempt 2 (§6 above). This does not weaken the dialog-visibility or fail-closed findings, which rest on independently sufficient evidence, but a future, more surgical repeat (e.g. isolating each signal with its own fresh launch and a longer per-signal wait window) could sharpen which single mechanism actually dismisses this specific native dialog class |
| **O-3** | **RB-12 engineering evidence is now complete for the packaging-stage / windowed-binary criterion**, but formal RB state disposition (Standing → whatever a GOV cycle records) remains a future governance act, not performed here, per explicit Work Order boundary |

## 15. Decision

```
Approved with Observation
```

ET-075 implemented exactly its authorized scope: no rebuild, no artifact mutation, no checksum regeneration, no production/test code change, no RB discharge, no Requirement/Catalog/Matrix change, no publication action. The original artifact's SHA-256 and byte size were independently confirmed identical before and after all testing, across three separate hash computations. Both the normal-path and fault-injection runs produced real, PID-bound, independently observable window evidence, and the fault-injection run's dialog content was directly visually confirmed to carry the exact `ResourceError` text this repository's own source code produces.

| Assessment | Verdict |
|---|---|
| Baseline / no drift | Pass |
| Artifact authority | Pass |
| Normal-path smoke | Pass |
| Fault-injection correctness | Pass |
| Dialog visibility / PID binding | Pass |
| Dialog-close disclosure | Pass (disclosed limitation, not a defect) |
| Fail-closed exit | Pass |
| Original-artifact integrity (pre/post) | Pass |
| Cleanup | Pass |
| RB-12 non-discharge boundary | Pass |
| No other RB/Catalog/Matrix/GOV touched | Pass |
| Regression counts | Pass |
| Static boundary | Pass |
| No rebuild / no push / no tag / no Release | Pass |
| Organization-independent review | **Not satisfied — see O-1** |

## 16. Status statements

| Item | Status |
|---|---|
| ET-075 | **Complete — session-level review pending.** Not Closed |
| RB-12 | **Standing, further advanced** — packaged/windowed pre-root fatal-dialog engineering evidence now complete and eligible for a future governance disposition; not discharged by this ET or this review |
| RB-1..RB-11 | Unaffected, unchanged by this ET |
| Original v0.3.0-et073 artifact | Unmutated — SHA-256/size confirmed identical pre- and post-test |
| Push / Tag / GitHub Release | Not performed, not ready |

## Traceability

IR-122 (this review, **session-level, not organizationally independent**); ET-075 Work Order (`Authorized for execution`) and ET-075 Execution Record (`Complete — session-level review pending`), both treated as objects under review; RB-12 (IR-060 O-10 → ET-059 → IR-063/IR-064 → RR-002 §5 → ET-072 → IR-116/IR-117 O-2 → this ET, further advanced); ET-073 (frozen release-candidate artifact, unmodified); ET-074/IR-121 (formal checksum evidence, unmodified, re-verified); ET-063 (windowed real-subprocess methodology, reused/adapted); `evidence/et-075/*` (this ET's own evidence).
