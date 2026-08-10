# IR-125 — Organization-Independent Review of GOV-027

## RB-12 (Pre-root Fatal Error Surface) Governance Disposition

| Field | Value |
|---|---|
| Document ID | IR-125 |
| Reviews | GOV-027 (RB-12 pre-root fatal error surface governance disposition), commit `3a840c71513b4265bc47ea9ca65ecd80b4c406bc` |
| Review type | **Organization-independent.** Different working session, different agent instance, no participation in authoring, executing, reviewing, or committing GOV-027, IR-124, ET-072, IR-116, IR-117, ET-073, IR-118, IR-119, ET-074, IR-120, IR-121, ET-075, IR-122, or IR-123. No transcript continuity with any of those sessions. No prior Agent memory of this Repository, this codebase, or any of its conclusions was found or relied upon (this session's own memory index was checked before this review began and contains no reference to `wuzhi-invest-skill`, `WAR Pro`, RB-12, GOV-027, or any task ID in this Repository) |
| Status | **Approved with Observation** |
| Date | 2026-08-10 |

## 0. Independence Gate

| # | Question | Answer |
|---|---|---|
| 1 | Did you author GOV-027's Work Order? | No |
| 2 | Did you author GOV-027's Execution Record? | No |
| 3 | Did you participate in GOV-027 implementation / Catalog / Matrix modification? | No |
| 4 | Did you write GOV-027's session-level IR (IR-124)? | No |
| 5 | Did you participate in authoring, implementing, or executing ET-072? | No |
| 6 | Did you participate in IR-117? | No |
| 7 | Did you participate in ET-075 packaged verification? | No |
| 8 | Did you participate in IR-123? | No |
| 9 | Do you have transcript continuity, session continuity, or substantive memory of any of the above that would disqualify organization-independence? | No |
| 10 | Does any other conflict of interest or independence concern exist? | No — this session's only prior context is an unrelated Obsidian-vault/EMS-notes project for a different user domain; it was never in this Repository before this review |

**All ten answers clear. No Stop Condition triggered. Independent review proceeds.**

## 1. Source-of-Truth Rule

The governing prompt's own summaries, SHAs, IDs, and stated conclusions were treated as **navigation hints only**, never as fact. Every claim below was independently re-derived from: fresh `git` commands against the working repository, direct reads of the primary Work Orders/Execution Records/IRs, direct reads of `desktop_app/shell/composition.py`, fresh execution of the test suite, an independent monkeypatch-based reproduction of both the pre-root-failure and toolkit-init-failure branches, and an independent fresh SHA-256 re-hash of the live staged v0.3.0-et073 artifact on disk. Where the governing prompt's own text matched what this review independently derived, that is recorded as independent confirmation, not as acceptance of the prompt's authority.

## 2. Repository Baseline — independently re-derived

| Check | Observed | Result |
|---|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` | Match |
| `git worktree list` | exactly one worktree, this path, branch `main`, HEAD `3a840c7` | **No isolated/detached worktree exists** — the governing prompt's own warning about a prior session's conflicting worktree claims does not apply to the state found in this session |
| Branch | `main` | Match |
| HEAD (full SHA) | `3a840c71513b4265bc47ea9ca65ecd80b4c406bc` | — |
| HEAD subject | `docs(gov-027): rb-12 pre-root fatal error surface governance disposition` | Matches GOV-027 |
| HEAD parent (single) | `c982b8c1201337015df32b483c87d1eca64858fb` (IR-123 commit) | Consistent with GOV-027 Work Order §1/Execution Record §1 |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` (`v0.2.0^{}`) | ahead 82 / behind 0 |
| Local tags | `v0.1.0`, `v0.2.0` | No `v0.3.0` |
| Remote tags (`git ls-remote --tags origin`) | `v0.1.0`, `v0.2.0` only | No `v0.3.0`, no unexpected Release |
| Working tree | `?? wheelhouse/` only (pre-existing, untracked dependency-wheel cache, ET-030/IR-025 disclosed decision) | No unexplained drift |
| `git diff` / `git diff --cached` | empty | Clean |
| `git diff --check` | exit 0 | Clean |

**Baseline verdict: Match. No Stop Condition.**

## 3. GOV-027 Commit Verification

`git show --stat` / `--name-status` independently re-run against `3a840c7`:

| Path | Change |
|---|---|
| `spec/04-requirements-catalog.md` | Modified |
| `spec/governance/traceability-matrix.md` | Modified |
| `tasks/GOV-027-...-execution-record.md` | Created |
| `tasks/GOV-027-...-work-order.md` | Created |
| `tasks/IR-124-...md` | Created |

Exactly five paths, single parent, no binary. Matches the authorized scope exactly — no production code, test, `.spec`, `pyproject.toml`, ADR, RCR, RR-002, or any of the twelve documents the Work Order §3/§21 explicitly forbids touching.

## 4. Document ID Selection

`git ls-files "tasks/IR-12*"` at review start: highest was `IR-124`. `git ls-files "tasks/IR-125*"` empty. **IR-125 confirmed the correct, unclaimed next ID** — independently derived, not assumed from the governing prompt.

## 5. RB-12 Origin / Controlling Criterion — independently reconstructed

Located via `git log --reverse -S"RB-12"` (first introduction: commit `f4feaf5`, GOV-011) and direct read of the primary source, `tasks/IR-060-et-058-independent-product-and-governance-closure-review.md:595` (§32):

> `**RB-12** *(new, raised by this review)* | **No GUI-visible fatal-error surface.** Startup failures report only on `stderr` (O-10). A windowed PyInstaller build has no console, so the fail-closed message would be invisible to an end user. Must be resolved by the packaging or error-presentation phase before any Desktop release — **not** before ET-058's source-level closure`

Independently confirmed: RB-12 is a **reviewer-originated** blocker (IR-060's own Observation O-10, elevated to a Release Blocker in the same document), not authored by ET-058's own Work Order. Its literal criterion is a **general existence test over "startup failures"** — it does not on its own text distinguish resource/service failures from toolkit-initialization failures, does not name a dismissal mechanism, does not name a Win32 window class, and does not require automated `WM_CLOSE` behavior. GOV-027's Work Order §5 quotes this passage byte-for-byte; independently confirmed accurate.

## 6. ET-072 Source Remediation Reconstruction

Read `desktop_app/shell/composition.py` directly (not from any Execution Record's description):

```python
except STARTUP_FAILURES as exc:
    message = str(exc)
    if root is not None:
        ...  # ET-059 path, unchanged
    else:
        bootstrap_root: Any = None
        try:
            bootstrap_root = bootstrap_root_factory()
            try:
                bootstrap_root.withdraw()
            except Exception:
                pass
            visible_error_reporter(bootstrap_root, message)
        except Exception:
            pass
        finally:
            if bootstrap_root is not None:
                try:
                    bootstrap_root.destroy()
                except Exception:
                    pass
    error_reporter(message)
    return EXIT_STARTUP_FAILED
```

Independently confirmed: `bootstrap_root_factory` is a separate keyword-only parameter (`inspect.signature` check performed live, §11 below), defaulting to the same `create_root` reference as `root_factory` (same function object, not the same call); `error_reporter(message)` and `return EXIT_STARTUP_FAILED` execute **unconditionally** after the `if/else` block, for every `STARTUP_FAILURES` member, regardless of whether bootstrap presentation succeeds, fails, or the bootstrap factory itself fails. No new failure taxonomy, no new GUI toolkit import, no reordering of `services_factory()`/`root_factory()`. This matches the ET-072 Work Order/Execution Record's own description exactly, verified against source rather than accepted from prose.

## 7. IR-117 Authority Review

Read `tasks/IR-117-...md` in full. It is a genuine organization-independent review: explicit Independence Gate (all "No"), fresh Repository baseline, commit-object verification (`git diff-tree`), a live monkeypatch import-inertness check of its own (not `git grep` alone), and fresh test re-execution (22 focused / 565 full). Decision: **Approved with Observation**; Blocking: None; Major: None; Minor: None; three non-blocking Observations (in-flight-amendment-ordering unverifiability, no packaged-binary verification yet, Catalog/Matrix understatement). No claim in IR-117 exceeds what its own re-executed evidence supports. **Independently accepted as controlling authority for ET-072's source-level correctness.**

## 8. ET-073 Artifact Authority Review

Read `tasks/ET-073-...-execution-record.md` in full. Confirmed: rebuilt from post-ET-072 `HEAD` (`151d482e...`, whose only production-code delta since ET-069's own build point is exactly the ET-072 commit `bb2d8055`); `desktop_app.spec` reused verbatim (SHA-256 cross-checked against ET-069/ET-066 provenance records); onedir output verified (949 files, 26,712,959 bytes, exactly the four required config files); explicitly labeled provisional/build-binding hashes only, no publication claim. **Independently re-hashed the live staged artifact this session** (§13 below) — both the ZIP and the EXE reproduce ET-073's own recorded SHA-256 values exactly, on disk, right now. This is fresh, first-hand confirmation, not a re-read of a prior record.

## 9. ET-075 Packaged Verification Reconstruction

Read the ET-075 Work Order and Execution Record in full, and independently re-derived the fault mechanism from source (`desktop_app/shell/composition.py:127-156`, `desktop_app/application/analysis_service.py:100-101`, `desktop_app/resource_locator.py:164-183`): removing a required config file (`decision_weights.yaml`) deterministically raises `ResourceError` inside `services_factory()`, strictly before `root_factory()` is ever called — this makes a post-root failure from this specific trigger structurally impossible, and exercises exactly the `else` (pre-root) branch ET-072 added.

Spot-checked the underlying evidence directly (not merely the Execution Record's summary of it): `evidence/et-075/noconsole-build-confirmation.txt` (confirms `desktop_app.spec:62: console=False`), `evidence/et-075/window-enumeration-comparison.json` (baseline `TkTopLevel`/1389×470 vs. faulted `#32770`/494×218, same-PID scoping, title deliberately not used as sole discriminator since both windows share the literal title `"WAR Pro"`). All eleven `evidence/et-075/*` files exist on disk, are non-trivial in size, and are internally consistent with the Execution Record's narrative and with each other.

Both faulted attempts: exit code `1` (`EXIT_STARTUP_FAILED`, the application's own hard-coded value at `composition.py:39`/`156`), no main application window ever appeared, no orphan process, `taskkill`'s forced `.Kill()` fallback never reached in either attempt (the process's own `WaitForExit` succeeded first). Original artifact re-hashed before and after fault testing, byte-identical both times.

## 10. IR-123 Authority Review

Read `tasks/IR-123-...md` in full. Genuine organization-independent review: explicit Independence Gate (all "No," including "did you inspect the screenshots" — answered No, since they were already deleted before this review began, per this Repository's own text-only evidence convention). Independently re-derived the fault-injection mechanism line-by-line from current source (not accepted from the Execution Record's prose); independently re-hashed the authoritative artifact fresh; independently re-ran the full suite (565/7/2, matching). Addresses the WM_CLOSE/`taskkill` question as three separate sub-questions (criterion relevance, causality, harness safety) rather than merging them — the same structure this review was asked to apply, applied there first. Decision: **Approved with Observation**; Blocking: None; Major: None; Minor: None; five non-blocking Observations. **Independently accepted as controlling authority for ET-075's packaged-verification correctness.**

## 11. Fresh Validation (performed independently, this session)

| Check | Result |
|---|---|
| `.venv/Scripts/python.exe -m pytest -q -rs` (full regression) | **565 passed, 7 skipped, 2 warnings** — identical to every prior ET-072/ET-075/IR-117/IR-123 recorded count |
| `tests/test_desktop_app_shell_startup_errors.py` (focused) | **22 passed** |
| `pip check` | `No broken requirements found.` |
| `git diff --check` | exit 0, clean |
| Live monkeypatch: `tkinter.Tk` raises on construction, then import `desktop_app.shell.composition`, `.main_window`, `desktop_app.__main__` fresh | **Zero `Tk()` construction calls during import** — import inertness independently reproduced, not re-read |
| `inspect.signature(composition.main)` | `bootstrap_root_factory` and `root_factory` are two distinct parameters, both defaulting to the same `create_root` function object — independently confirmed, not assumed |
| Live simulation: `services_factory` raises `ResourceError`, `bootstrap_root_factory` also raises | `visible=0 calls, stderr=1 call, exit code=1` — **independently reproduces the toolkit-initialization-failure fallback GOV-027's own qualification describes**, not merely re-read from a test file |
| Fresh `sha256sum` of the live staged artifact (`C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-release-staging\v0.3.0-et073\`) | ZIP `76624b2c18fd4bbe50044528715178c449c50e7fd3d4c8c735edcd3f84249d0a`, EXE `d2b82df810c574cddbd35ff371bbabda955286e69e37c5014b5984cd6243e77f` — **exact match** to every document's recorded value |
| `v0.3.0` tag, local or remote | None |
| Push performed | None — `origin/main` unchanged, ahead 82 / behind 0 |

No test, code, or artifact was modified by this review at any point.

## 12. GOV-027 Scope / Integrity Review

Read the GOV-027 Work Order and Execution Record in full. Scope is RB-12 only: §3/§21 explicitly forbid touching `desktop_app/**`, tests, `.spec`, `pyproject.toml`, RR-002, ET-072/073/074/075 and their reviews, any other Requirement's status, any other RB, and any publication action. §6 changed-file list (§3 above) confirms exact compliance. No release-ready claim anywhere in either document — both explicitly and repeatedly state v0.3.0 remains not release-ready and name RB-4/RB-9/RB-10/RB-11 as independently sufficient standing blockers. No engineering-complete claim is inflated to publication-complete; no single representative fault path (a missing config file) is generalized into "all imaginable pre-root failures" — GOV-027 §12 explicitly draws the boundary at the one sub-case ET-075 actually exercised and separately, honestly qualifies the sub-case it did not. **No overclaim found.**

## 13. Catalog Integrity Review (`spec/04-requirements-catalog.md`)

`git show HEAD --unified=0 -- spec/04-requirements-catalog.md` → exactly two hunks: a `Version` metadata bump (`1.26.0` → `1.27.0`) and a **pure insertion** of one new Revision History row (`@@ -98,0 +99 @@`, zero lines removed). Independently confirmed via a byte-level Python diff of the pre- and post-commit blobs: the new row is an addition only; no existing row's text was altered. **Append-only, confirmed at the byte level.**

## 14. Traceability Matrix Integrity Review (`spec/governance/traceability-matrix.md`)

`git show HEAD --unified=0` → exactly two lines changed (403, 407) — both are single physical lines in this document's convention (one giant paragraph / one giant table-cell row). Line-level diff alone cannot rule out a mid-line rewrite, so this review performed a **character-level diff** (Python `SequenceMatcher`) of both lines between the pre- and post-commit blobs:

- **Line 403** (GOV-008 narrative paragraph): the entire pre-existing text is an exact prefix of the new text; the only change is one appended sentence at the very end. Zero deletions.
- **Line 407** (REQ-12201..12222 Status-cell row): **two** insertions, **zero** deletions — one inserted immediately after the pre-existing RB-12 sentence ("...a pre-root failure remains `stderr`-only.\*\*"), recording "This is superseded by **GOV-027**... RB-12 is now Discharged, with Qualification..."; one inserted at the line's own end, recording the fuller GOV-027 reconciliation narrative. Every character of the pre-existing text — including every other Release Blocker's own recorded state — is preserved verbatim in both cases.

**Independently confirmed: append-only at the byte level, not merely at the line-count level. No historical sentence rewritten, reordered, or deleted. No unrelated Requirement touched.**

## 15. WM_CLOSE / BM_CLICK / taskkill Judgment

Independently re-read the full lineage — `tasks/IR-060-...md`, `tasks/ET-059-...-execution-record.md`, `tasks/IR-063-...md`, `tasks/IR-064-...md`, `tasks/ET-072-...-work-order.md`/`-execution-record.md`, `tasks/IR-116-...md`, `tasks/IR-117-...md` — searching each specifically for any mention of `WM_CLOSE`, dialog dismissal, or a close-affordance requirement. **None found in any of the seven documents.** RB-12's own literal criterion (§5 above) concerns whether a pre-root fatal failure produces a GUI-visible surface while failing closed; it says nothing anywhere about how that surface is subsequently dismissed.

Independently classified: **(A) — an operational observation irrelevant to RB-12's own governing criterion.** `WM_CLOSE` non-responsiveness on a native `#32770` MessageBox-style dialog is ordinary Win32 mechanics (such dialogs conventionally respond to `BM_CLICK`/`WM_COMMAND` on their default button, not `WM_CLOSE`), not evidence against the dialog's authenticity or visibility.

On fail-closed causality specifically: `taskkill /PID` **without** `/F` requests a graceful close, not `TerminateProcess`; in both ET-075 attempts the forced `.Kill()` fallback was never reached — the process's own `WaitForExit` on its own hard-coded `EXIT_STARTUP_FAILED = 1` value (confirmed at `composition.py:39`/`156` by direct source read, §6 above) succeeded first. This is independently judged strong, though not absolutely certain, corroboration that the observed exit code is the application's own, not an artifact of the cleanup method — and this review agrees with IR-123 §16.B and GOV-027 §9 that *which UI action closed the dialog* and *whether the exit code is authentic* are separable questions that should not be conflated. **Fail-closed / non-zero termination is independently judged proven, independent of how the dialog was ultimately dismissed.**

## 16. Root-Initialization Impossibility Boundary

Two structurally distinct pre-root sub-cases exist in `composition.main()`'s `else` branch: (1) `services_factory()` raises while the GUI toolkit itself remains usable — `bootstrap_root_factory()` succeeds and a dialog is shown; this is the sub-case ET-075 actually packaged-tested. (2) `root_factory()`/`bootstrap_root_factory()` itself raises (a genuine Tk/Tcl toolkit failure) — no GUI presentation is possible **by definition**, since a bootstrap root that cannot be constructed cannot host a dialog; the only correct behavior is the stderr/non-zero-exit fallback.

This review independently reproduced sub-case (2) live (§11 above: a failing `bootstrap_root_factory` combined with a failing `services_factory`) and confirmed the exact fallback GOV-027's qualification describes: zero visible-presentation calls, one `stderr` call, exit code `1`, no exception escape, no crash.

**Judgment: the qualification is drawn at the correct, and only physically possible, boundary.** It is not too broad — the discharge is explicitly scoped to the sub-case ET-075's own fault trigger structurally could and did exercise (§9: a config-file removal fires inside `services_factory()`, never inside `root_factory()`, so a post-root or toolkit-failure outcome from that trigger is structurally impossible). It is not too narrow — it does not withhold discharge for a sub-case that could reasonably have been packaged-tested; a genuine Tk/Tcl-runtime-corruption fault inside a self-contained PyInstaller bundle (which vendors its own Tcl/Tk DLLs) is a materially different, and materially rarer, class of fault than a missing application-level config file, and GOV-027 does not claim packaged coverage of it. **No secretly-unresolved RB-12 criterion was found.**

## 17. Other Release Blocker Preservation

Independently re-read the current Catalog Constraints bullet and Matrix GOV-008 narrative, and independently confirmed via the character-level diff (§14) that every character describing RB-1 through RB-11 is byte-identical before and after GOV-027's commit:

| RB | State (independently confirmed unchanged by GOV-027) |
|---|---|
| RB-1 | Discharged, qualified (GOV-016/GOV-017) |
| RB-2 | Discharged, qualified (GOV-026) |
| RB-3 | Discharged, qualified (GOV-025) |
| RB-4 | **Standing** — REQ-12214 published condition unmet; not touched by GOV-027 (§20 of the Work Order explicitly declines to touch it) |
| RB-5 | Discharged (GOV-016) |
| RB-6 | Discharged, qualified (GOV-020) |
| RB-7 | Discharged, qualified (GOV-024) |
| RB-8 | Discharged (GOV-019) |
| RB-9 | **Standing** — Release Gate not discharged |
| RB-10 | **Standing** — sole remaining constituent REQ-12214 |
| RB-11 | **Standing** — no push/tag/GitHub Release authorization exists anywhere |
| RB-12 | **Discharged, with Qualification — this cycle (GOV-027)** |

RB-4 is independently confirmed **not** automatically discharged by ET-070/ET-074's checksum engineering evidence (GOV-021's and ET-074's own disclosed release-boundary judgment, re-confirmed unchanged). RB-9 independently confirmed not started or completed by this cycle. RB-10 independently confirmed not disposed by this cycle — its sole open constituent, REQ-12214, is unchanged. RB-11 independently confirmed not bypassed — no push, no tag, no Release, `origin/main` unchanged at `e8e906e...`. **No publication of any kind occurred.**

## 18. RR-002 Sealed Boundary

`git log --oneline -- tasks/RR-002-v0.3.0-release-readiness-review.md` → **exactly one commit** (`2f118f5`, its own authoring commit) in the file's entire history. GOV-027's commit does not appear. Direct read confirms `**Gate Decision** | **Not Ready**` (line 12) unchanged. **RR-002 remains byte-unchanged and sealed; its Decision was not retroactively rewritten.**

## 19. Fresh Validation Results

See §11 above for the full table. Summary: 565 passed / 7 skipped / 2 pre-existing warnings (full regression, independently re-run); 22 passed (ET-072 focused suite, independently re-run); `pip check` clean; `git diff --check` clean; import inertness independently reproduced live; both pre-root sub-cases (resource/service failure and toolkit-initialization failure) independently reproduced live against the current source, not merely re-read from a test file; the live staged v0.3.0-et073 artifact independently re-hashed and found byte-identical to every document's recorded checksum. No targeted RB-12 test or broader regression check available in this Repository's own toolchain was skipped without reason; the opt-in PyInstaller/Windows-smoke tests (4) and the one symlink test remain skipped for the same pre-existing, documented, environment reasons every prior cycle has recorded (Windows host forbids symlink creation; the opt-in packaging/smoke tests require `ET062_RUN_PYINSTALLER_BUILD=1`/`ET063_RUN_WINDOWS_SMOKE_TEST=1`, which this review's own boundary — no rebuild, no artifact mutation — correctly does not set).

## 20. Ranked Findings

**Blocking findings:** None.
**Major Nonconformance:** None.
**Minor Nonconformance:** None.

**Observations (non-blocking):**

| ID | Observation |
|---|---|
| **O-1** | GOV-027's central judgment call — the two-tier root-initialization qualification (§16 above) — is independently reviewed here and found correctly drawn: neither too broad (scoped exactly to the sub-case ET-075's own fault trigger could and did exercise) nor too narrow (no criterion is secretly left unresolved; the excluded sub-case is genuinely, physically unreachable by GUI presentation and its own fallback is independently reproduced live in §11/§16). Recorded so this reasoning is available to a future reader without needing re-derivation. |
| **O-2** | The WM_CLOSE/`taskkill` dismissal-signal ambiguity (ET-075 §9, IR-123 §16, GOV-027 §9) is independently reconfirmed, via a fresh seven-document negative search (§15), to be Category A — an irrelevant operational observation, not a qualification-worthy limitation and not a remaining RB-12 gap. A future reviewer inheriting this Repository's convention should still re-run this negative search independently rather than accepting this review's own result, exactly as this review did not accept IR-123's or GOV-027's own. |
| **O-3** | A genuinely destructive, packaged-runtime fault that corrupts the bundled Tcl/Tk runtime itself (rather than removing an application config file) has never been attempted by any ET in this lineage, and this review did not attempt one either — it is a materially riskier class of fault (risk of an unrecoverable disposable-copy state, longer runtime, and a fault mode this Repository's own established methodology has not yet designed a safe injection procedure for). This is disclosed as a residual engineering-evidence gap for a possible future ET, not as a defect in GOV-027's own qualification, which already discloses the same boundary honestly (§16). |
| **I-1** | Untracked `wheelhouse/` directory present throughout this review (pre-existing dependency-wheel cache, ET-030/IR-025 disclosed decision). Confirmed unrelated to, and untouched by, GOV-027 or this review. |

## 21. Final Decision

```
Approved with Observation
```

| # | Question | Answer |
|---|---|---|
| 1 | Is GOV-027's RB-12 criterion reconstruction accurate? | **Yes** — verbatim match to IR-060 §32, independently re-derived from source |
| 2 | Is IR-117 (ET-072) sufficient controlling authority? | **Yes** — organization-independent, no Defect, no blocking Condition, independently re-verified at the code and test level |
| 3 | Is IR-123 (ET-075) sufficient controlling authority? | **Yes** — organization-independent, no Defect, no blocking Condition, independently re-verified against a fresh artifact re-hash and fresh test execution |
| 4 | Is the packaged, real, GUI-visible dialog evidence genuine? | **Yes** — same-PID, distinct window class and size from baseline, content matching the source-derived exception text, reproduced twice |
| 5 | Is fail-closed behavior sufficiently proven? | **Yes**, independent of the dialog-dismissal-signal ambiguity (§15) |
| 6 | Does the WM_CLOSE/`taskkill` observation block discharge? | **No** — Category A, irrelevant to RB-12's own criterion (§15) |
| 7 | Is the root-initialization qualification drawn correctly? | **Yes** — neither too broad nor too narrow; independently reproduced live (§16) |
| 8 | Are Catalog/Matrix changes genuinely append-only? | **Yes** — confirmed at the byte/character level, not merely the line level (§13–§14) |
| 9 | Is RR-002 untouched? | **Yes** — byte-unchanged, single commit in its entire history (§18) |
| 10 | Are RB-1 through RB-11 preserved? | **Yes** — byte-identical, confirmed by character-level diff (§17) |
| 11 | Did any publication, push, tag, or GitHub Release occur? | **No** (§2, §19) |
| 12 | Is remediation required? | **No** — no Blocking or Major finding |

## 22. Exact RB-12 Disposition (as independently confirmed by this review)

**RB-12: Discharged, with Qualification.**

> Pre-root fatal application/resource failures (a failure occurring inside `services_factory()`, strictly before `root_factory()` is called, while the GUI toolkit itself remains capable of constructing a temporary root) now receive a best-effort, GUI-visible presentation in the packaged, windowed (`console=False`), frozen v0.3.0 release-candidate runtime — independently verified twice, at the strong evidence tier, by real fault injection against a real OS subprocess (ET-075, IR-123), and independently reconfirmed by this review's own fresh artifact re-hash and fresh code-level reproduction. If the GUI bootstrap itself cannot initialize (a Tk/Tcl toolkit-level failure, distinct from the resource/service failure ET-075 actually packaged-tested), the `stderr`/non-zero-exit-code fallback remains authoritative — verified at source level only (ET-072's own bootstrap-failure-falls-back-to-stderr behavior, independently reproduced live by this review), not independently packaged-verified. This qualification does not require automated `WM_CLOSE` dismissal behaviour. It does not imply all runtime failures anywhere in the application have a dialog. **It does not imply Release Gate approval or release readiness of any kind.**

This authority basis rests on IR-117 (organization-independent review of ET-072) and IR-123 (organization-independent review of ET-075), both independently re-verified as sound by this review rather than merely cited.

## 23. Remaining Qualifications / Observations

- The narrower toolkit-initialization sub-case (§16, §O-1) remains source-level-verified only; a future packaged fault that genuinely breaks the bundled Tcl/Tk runtime, if one is ever safely designed, would close this residual gap — but its absence does not weaken today's disposition, because no document in RB-12's lineage ever required it and the fallback behavior for that sub-case is itself already correctly proven at the level that sub-case allows.
- The dismissal-signal ambiguity (§O-2) remains recorded but immaterial.
- Catalog/Matrix wording continues to carry forward, verbatim, every prior cycle's own historical narrative — a future reader relying on any pre-GOV-027 sentence about RB-12 should read it as historically accurate for its own date, superseded by GOV-027's own appended clause, exactly as RR-002 itself must be read (§18).

## 24. Release Readiness Boundary

**This review does not, and could not, authorize v0.3.0 release readiness.** RB-4 (Standing — REQ-12214 published condition unmet), RB-9 (Standing — Release Gate not discharged), RB-10 (Standing — sole constituent REQ-12214), and RB-11 (Standing — no push/tag/GitHub Release authorization exists anywhere in the Repository) each remain independently sufficient standing blockers, unaffected by this review or by GOV-027. RR-002's sealed **Not Ready** Gate Decision stands. No RR-003 was created, considered, or implied by this review. No RB-9 action, RB-4 publication action, or RB-10/RB-11 disposition was performed or authorized. No push, tag, or GitHub Release was performed.

## Explicit Non-Actions

This review did **not**: modify GOV-027, IR-124, ET-072, IR-116, IR-117, ET-073, IR-118, IR-119, ET-074, IR-120, IR-121, ET-075, IR-122, or IR-123; modify `desktop_app/**`, any test file, `.spec`, or `pyproject.toml`; modify the Requirements Catalog or Traceability Matrix; modify `tasks/RR-002-*`; change any Requirement status; change any Release Blocker's recorded state (it independently confirmed RB-12's state, already recorded by GOV-027, rather than changing it itself); rebuild, checksum-regenerate, or launch the frozen artifact (only re-hashed the existing, unmodified staged files); authorize, imply, or perform publication, push, tag, or GitHub Release; create a remediation work order.

## Files Changed

This review created only itself: `tasks/IR-125-organization-independent-review-of-gov-027-rb-12-pre-root-fatal-error-surface-governance-disposition.md`. No other file was created or modified.

## Traceability

GOV-027 Work Order · GOV-027 Execution Record · IR-124 · IR-060 §31/§32/O-10 (RB-12 origin) · ET-059 · IR-063 · IR-064 · RR-002 §5 · IR-107 · ET-072 Work Order/Execution Record · IR-116 · IR-117 · ET-073 Execution Record · IR-118 · IR-119 · ET-074 Execution Record · IR-120 · IR-121 · ET-075 Work Order/Execution Record · IR-122 · IR-123 · GOV-016/GOV-019/GOV-020/GOV-024/GOV-025/GOV-026 (precedent) · IR-115 (precedent structure for this document) · `spec/04-requirements-catalog.md` · `spec/governance/traceability-matrix.md` · `tasks/RR-002-v0.3.0-release-readiness-review.md`
