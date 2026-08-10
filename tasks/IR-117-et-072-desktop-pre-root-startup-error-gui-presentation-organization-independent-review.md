# IR-117 - ET-072 Desktop Pre-root Startup Error GUI Presentation Organization-Independent Review

## 1. Review Identity and Independence

| Field | Value |
|---|---|
| Status | **Approved with Observation** |
| Date | 2026-08-10 |
| Review type | **Organization-independent review — new-session independent review.** No participation in authoring the ET-072 Work Order, performing its execution, or writing IR-116. Every fact below was re-derived directly from the Repository, the commit object, current source, current tests, and fresh test execution in this session, rather than accepted from ET-072's Completion Report, IR-116's conclusion, or any SHA/ID supplied in the governing prompt |
| Scope | ET-072 commit `bb2d8055082c335de6c1e35b1757fbd4c7e7dc4f`: the Work Order, the Execution Record, IR-116, the actual diff, and re-executed tests |

**Fact vs. inference vs. observation, kept distinct throughout**, per this Repository's established convention (IR-064 §1).

## 2. Independence Gate

| # | Question | Answer |
|---|---|---|
| 1 | Did you author ET-072? | No |
| 2 | Did you author its Work Order? | No |
| 3 | Did you amend its Work Order? | No |
| 4 | Did you modify `composition.py`? | No |
| 5 | Did you modify any ET-072 test? | No |
| 6 | Did you author IR-116? | No |
| 7 | Did you participate in RB-12 Scope Derivation? | No |
| 8 | Did you participate in choosing the bootstrap-root architecture? | No |
| 9 | Do you have transcript continuity with ET-072 execution? | No |
| 10 | Do you already know ET-072's conclusions from agent memory rather than Repository evidence? | No — memory searched for `ET-072`/`IR-116`/`RB-12`/`wuzhi-invest`/`composition.py` before this review began; no prior reference found |

**No Stop Condition triggered. Independent review proceeds.**

## 3. Repository Baseline (independently re-acquired this session)

| Check | Value |
|---|---|
| Root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` |
| Branch | `main` |
| HEAD | `bb2d8055082c335de6c1e35b1757fbd4c7e7dc4f` |
| HEAD parent | `3b1b908f48ddd90701ff943fe8c7f303c07e2c97` — single parent |
| HEAD subject | `feat(desktop): add best-effort GUI presentation for pre-root startup failures (ET-072)` |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` (`v0.2.0^{}`) |
| Ahead / behind | 74 / 0 (73 at ET-072's own pre-commit baseline; +1 for ET-072's own commit — consistent, no push occurred) |
| `git status --short` | `?? wheelhouse/` only (ten untracked wheel files; pre-existing, not read, hashed, staged, or committed by this review) |
| Local tags | `v0.1.0`, `v0.2.0` — no `v0.3.0` or other tag |
| Remote tags | `v0.1.0`, `v0.2.0` only (`git ls-remote --tags origin`) |
| Tags at HEAD | none |
| `git diff` / `git diff --cached` | empty |
| `git diff --check` | exit 0 |

**No unexplained tracked drift, no unexpected commit after ET-072, no unexpected tag or Release. Baseline verdict: Match.**

## 4. ET-072 Commit Verification

`git diff-tree -r bb2d8055` (commit object, not working tree):

```
M 100644 100644  desktop_app/shell/composition.py
A 000000 100644  tasks/ET-072-...-execution-record.md
A 000000 100644  tasks/ET-072-...-work-order.md
A 000000 100644  tasks/IR-116-...-review.md
M 100644 100644  tests/test_desktop_app_shell_startup_errors.py
M 100644 100644  tests/test_desktop_app_shell_validation_workflow.py
```

Exactly six paths, all mode `100644`, no binary, single parent. This matches the authorized set precisely — no substantive change outside it.

## 5. Work Order Integrity / In-Flight Amendment Audit

Read directly: Work Order §20 records a scope amendment adding `tests/test_desktop_app_shell_validation_workflow.py`, restricted to one named test, with an explicit rationale (an ET-059-era test directly asserted the old RB-12 gap). Execution Record §14 and IR-116 §7 corroborate the same account independently in their own words.

**Independently confirmed, from the diff itself (not the narrative):** exactly one test in that file changed — a rename plus a behavior flip — and no other test or assertion in the file was touched (§7 below). This is consistent with the amendment being minimal and purpose-scoped, not an after-the-fact rationalization of unrelated work.

**Limitation, disclosed rather than silently passed over:** all six files, including the Work Order containing §20 itself, landed in a **single atomic commit** with no intermediate commit history. Git provides no independent timestamp or ordering evidence that could confirm or contradict the claim that §20 was written *before* the test file was touched — that ordering rests on the Work Order's and Execution Record's own self-report, which this review cannot forensically corroborate from Git alone. This is the same category of structural limitation this Repository has already disclosed elsewhere for authorization sourcing (IR-064 §2 lineage: "not a Repository-resident artifact"), not a new defect introduced by ET-072.

**Assessment:** no evidence of the modification preceding authorization was found; the narrative is internally consistent, minimally scoped, and matches the actual diff exactly. Absent contradicting evidence, this does not rise to a Minor or Major Nonconformance — but the ordering claim's unverifiability is recorded as **Observation O-1**.

## 6. Pre-ET RB-12 Gap (independently reconstructed)

Confirmed by direct read, not by trusting the Work Order's paraphrase:

- RR-002 §5, row RB-12 (quoted verbatim in the Repository): *"Standing, partially advanced only — ET-059's visible startup-error dialog covers the window-construction-failure path; a pre-root failure remains `stderr`-only (unchanged since GOV-017, reconfirmed by IR-093)."*
- IR-060 §D-2/O-10 (ET-058 independent closure review): raised the gap originally — a message box would require creating a new root during a failed startup, which was forbidden at that time; flagged as invisible in a `--noconsole` packaged build.
- ET-059 added the visible dialog only for the existing-root (window-construction-failure) branch; the pre-root branch was untouched by that ET.

**Match — the Work Order's §2 gap description is accurate to its cited sources, word for word on the RR-002 quote.**

## 7. Production Change Audit

`git diff` of `desktop_app/shell/composition.py`, parent → ET-072, read directly:

- New code is confined to a new `else:` branch (the `root is None` case) inside the existing `except STARTUP_FAILURES` handler.
- The existing-root branch (`if root is not None:`) is byte-for-byte unchanged.
- The success path (`window.start()` / `return EXIT_OK`) is unchanged.
- No service/root ordering change: `services_factory()` still runs before `root_factory()`.
- No new GUI toolkit import; `bootstrap_root_factory` defaults to the same `create_root` already imported.
- No import-time Tk construction (§14 below).
- Exception handling is narrowly scoped: one `try/except Exception: pass` around the bootstrap-presentation attempt, one around `withdraw()`, one around `destroy()` in `finally` — none broader than the presentation boundary itself.

**Match — exactly the change the Work Order and Execution Record describe.**

## 8. Bootstrap Root Dependency Design

`bootstrap_root_factory` is a separate keyword-only parameter, not a reuse of `root_factory`, confirmed by `inspect.signature(composition.main).parameters` showing two distinct entries. Both default to production `create_root`. `desktop_app/__main__.py` is not in the changed-file set (§4) and requires no update, since the new parameter has a safe default. Tests can inject either seam independently without ambiguity. No dual-role overload found in the code read.

## 9–12. Failure-Path Behavior (independently reproduced, not re-read from the Execution Record)

Re-ran `tests/test_desktop_app_shell_startup_errors.py` fresh: **22 passed**. Each named claim was cross-checked against the actual assertions in the diff (not summarized secondhand):

- **Service-factory failure (§9):** `test_pre_root_service_failure_attempts_bootstrap_presentation` — root stays `None` until bootstrap; one bootstrap root created, `withdraw_calls == 1`, one `visible_error_reporter` call, `destroy_calls == 1`, `mainloop_calls == 0`, `EXIT_STARTUP_FAILED`.
- **Root-factory failure (§10):** `test_root_factory_failure_attempts_bootstrap_presentation` confirms the same path fires; `test_root_factory_failure_with_failing_bootstrap_falls_back_to_stderr_only` confirms that when the bootstrap factory itself also raises, no exception escapes `main()`, `visible_error_reporter` is never called, `stderr` still fires exactly once, exit code unchanged.
- **Presenter failure (§11):** `test_a_failing_visible_error_reporter_during_bootstrap_does_not_prevent_the_stderr_signal` confirms the bootstrap root is still created and destroyed even though the reporter raises; failure is swallowed at the presentation boundary only.
- **Cleanup failure (§12):** `test_a_failing_bootstrap_root_destroy_does_not_prevent_the_stderr_signal` confirms a `destroy()` failure does not suppress the visible presentation already delivered, does not suppress `stderr`, and does not convert the outcome to `EXIT_OK`.

No exception boundary found broader than its stated scope.

## 13–14. Existing-Root and Success-Path Regression

`test_window_construction_failure_does_not_invoke_bootstrap_root_factory` and `test_successful_startup_does_not_invoke_bootstrap_root_factory`, both re-run and passing, independently confirm `bootstrap_root_factory` is never invoked on either the ET-059 existing-root path or the ET-058 success path, and that both paths' own behavior (destroy count, `mainloop_calls`, exit codes) is unchanged.

## 15. Import Inertness (independently verified, not by grep alone)

This review does not rely on `git grep`. A live check was run in this session: `tkinter.Tk` was monkeypatched to raise if constructed, then `desktop_app.shell.composition`, `desktop_app.shell.main_window`, and `desktop_app.__main__` were imported fresh.

**Result: zero `Tk()` construction calls during import.** `composition.main`'s `bootstrap_root_factory` default was independently confirmed to be a bare reference to `main_window.create_root`, not a call.

## 16. Test-File Amendment Rationale

Read the actual diff of `tests/test_desktop_app_shell_validation_workflow.py` directly. The old body asserted `visible_calls == []` for a pre-root failure — a direct, named lock-in of the exact gap ET-072 exists to close. The new body asserts the opposite **and adds an assertion the old test did not have** (`bootstrap_roots[0].destroy_calls == 1`), using the same fake-bootstrap pattern as the primary test file. No other test or assertion in the file was touched.

**Assessment: the test was updated because correct behavior changed — not the reverse.** The new assertion set is strictly not weaker than the old one.

## 17. Focused Test Sufficiency

The 8 new tests, read individually, cover: default-factory identity, service failure, primary root failure, bootstrap-factory failure (fallback), visible-reporter failure, destroy failure, existing-root non-invocation (regression guard), and success-path non-invocation (regression guard). Import inertness is covered by the pre-existing ET-058 suite plus this review's own independent live check (§15). All eight areas named at Work Order §17 have direct behavioral coverage — not merely an increase in execution count.

## 18. Full Regression (independently re-executed)

`.venv\Scripts\python.exe -m pytest -q -rs` run fresh in this session:

```
565 passed, 7 skipped, 2 warnings
```

Identical to both the Execution Record's and IR-116's recorded counts. Skip reasons (4 opt-in PyInstaller/Windows-smoke, 1 symlink, 2 pre-existing `jsonschema.RefResolver` deprecation warnings) match the pre-existing baseline exactly — no new skip, no new warning, no new failure.

`python -m pip check` → `No broken requirements found.` `git diff --check` on the commit → exit 0 (no conflict marker, no whitespace error).

## 19. Fail-Closed Semantics

Read directly from source: `error_reporter(message)` executes unconditionally after the `if/else` block, for every member of `STARTUP_FAILURES`, regardless of whether either visible-presentation branch succeeds, fails, or is never reached. `return EXIT_STARTUP_FAILED` follows unconditionally. No path re-enters the `try` block or reaches `window.start()` / `EXIT_OK` after a caught failure. **Preserved in full, including when every GUI presentation attempt fails.**

## 20. RB-12 Advancement Boundary

The Work Order (§16), Execution Record (§9, §21), and IR-116 (§12, §15) each state, consistently, **"further advanced, not discharged"** — not Closed, not release-ready. This wording is confirmed accurate against the actual remaining gap: no PyInstaller build, no `--noconsole` binary, and no real display were exercised in the ET-072 session or in this review (this review also performed no such build — none was authorized or needed to assess source-level correctness). The remaining gap is precisely the packaging-stage / windowed-binary verification RR-002 §5 and IR-064 §15 already named.

## 21. ET-069 / ET-070 Staleness

`tasks/ET-069-*` and `tasks/ET-070-*` exist and, by commit-graph position, predate ET-072 by several commits (ET-069/070/071 → `cde8cdb`/`3b3c0a5` (GOV-025/IR-113) → `3b1b908f` (IR-115, ET-072's own parent) → ET-072). ET-072 modifies `desktop_app/shell/composition.py`, which the frozen release-candidate build (ET-069) and its checksums (ET-070) were built against at an earlier `HEAD`.

**Confirmed: ET-069/ET-070 remain valid historical evidence of the source as it existed at their own build time, but are stale for any future release/publication use against post-ET-072 `HEAD`.** The Work Order §15 and Execution Record §18–§19 disclose this correctly and do not modify, delete, or invalidate either record.

## 22. Other Evidence Freshness

`git diff --name-only -- spec` between the parent and ET-072 is empty — Catalog and Matrix are untouched, so RB-2, RB-3, RB-6, RB-7, RB-8, and ET-071's own evidence are not reopened by this ET. The blocker states these records already carry (several GOV-disposed, others Standing) are preserved exactly as they stood at ET-072's parent commit. A future release process would still need its own freshness check against a rebuilt artifact — not performed here, and not claimed as performed by any ET-072 document.

## 23. State Preservation

Confirmed by the same `spec`/`adr`/`tasks/RCR-007*`/`pyproject.toml` diff checks (§4, §22): no Catalog, Matrix, ADR, RCR, RR-002, Requirement-status, or RB-state edit exists in this commit. **RB-12 remains Standing** (further advanced, not discharged — §20).

## 24. IR-116 Assessment

IR-116 discloses, in its own header and repeatedly through its body, that it is **session-level only**, produced by the same session/agent that authored and executed ET-072, and explicitly states it does not satisfy this Repository's organization-independence precedent. It discloses the Work Order §20 amendment, the release-evidence staleness determination, and the packaging-stage gap (O-2) without overclaim. No instance was found in IR-116 of a claim exceeding what its own re-executed evidence supports.

## 25. Fresh Validation (performed independently in this session)

| Check | Result |
|---|---|
| Focused suite | 22 passed |
| Full `pytest -q -rs` | 565 passed, 7 skipped, 2 warnings |
| `pip check` | No broken requirements found |
| `git diff --check` | exit 0 |
| Binary tracked in ET-072 commit | None (all `100644`, no binary flag) |
| Artifact mutation | None — `wheelhouse/` remains untracked `??`, untouched |
| `v0.3.0` tag | None, local or remote |
| Push | None — `origin/main` unchanged, ahead 74 / behind 0 |
| Working tree at end of this review (before this IR's own commit) | Clean except pre-existing `?? wheelhouse/` |

## 26. Findings Classification

**Blocking findings:** None.
**Major Nonconformance:** None.
**Minor Nonconformance:** None.

**Observations (non-blocking):**

| ID | Observation |
|---|---|
| **O-1** | **Work Order §20 amendment ordering cannot be independently forensically verified from Git alone**, because the Work Order, its amendment, and the amended test file all landed in a single atomic commit with no intermediate history. The account is internally consistent and the actual diff matches the amendment's stated scope exactly (§5, §16), but this review cannot itself rule out reordering the way it could if the amendment had its own commit. Not treated as a defect, consistent with this Repository's own precedent of disclosing non-Repository-verifiable authorization sourcing rather than blocking on it (IR-064 §2) |
| **O-2** | **No packaged-binary or real-display verification was performed** for the pre-root bootstrap dialog, by this ET or by this review. RB-12 cannot move from "advanced" to "discharged" until a future packaging-stage ET verifies the dialog renders in a `--noconsole` PyInstaller build. Carried forward from IR-116 O-2, independently reconfirmed still accurate |
| **O-3** | **Catalog/Matrix now understate RB-12's advancement** (safe-direction staleness). Not reconciled by this review; a future GOV item's work. Carried forward from IR-116 O-3, independently reconfirmed still accurate |

## 27. Final Decision

```
Approved with Observation
```

| Question | Answer |
|---|---|
| Is ET-072's source remediation correct? | **Yes** — independently reproduced at the code and test level |
| Is the Work Order's in-flight amendment legitimate? | **Yes**, as disclosed and internally consistent; ordering itself is structurally unverifiable from Git alone (O-1), which is a limitation, not an established nonconformance |
| Is the test-file scope expansion proper? | **Yes** — narrowly scoped to one test, strictly not weaker, changed because behavior correctly changed |
| Is the bootstrap-root architecture safe? | **Yes** |
| Is fail-closed semantics fully preserved? | **Yes** |
| Is RB-12 further advanced but not discharged? | **Yes** |
| Are ET-069/ET-070 correctly treated as stale for future publication use? | **Yes** |
| Is remediation required? | **No** — no blocking or major finding |
| Can ET-072 serve as formal input to a future packaging-stage verification ET? | **Yes** |

**Approval does not constitute RB-12 discharge, a new Release Candidate, or release-readiness.**

## 28. Remediation Determination

None required. O-1 through O-3 are process/governance observations for future ETs and GOV items, not defects in ET-072 itself.

## 29. Future Packaging-Stage Eligibility

ET-072 is a valid, source-level formal input to a future packaging-stage verification ET (the one that would build a `--noconsole` PyInstaller binary and confirm the bootstrap dialog actually renders on a real display), subject to that future ET performing its own fresh baseline and rebuild — not to rebuilding or re-verifying anything already covered here.

## 30. Confirmations

- RB-12 not discharged by this review.
- No other RB changed.
- No Requirement status changed.
- No rebuild performed.
- No artifact mutation performed.
- No checksum regeneration performed.
- No RR change.
- No publication performed.
- No push performed.
- No tag created.
- No GitHub Release created.

## Traceability

IR-117 (this review, **organization-independent, new-session**); ET-072 Work Order (`Authorized for execution`, with §20 scope amendment) and ET-072 Execution Record (`Complete — session-level review pending`), both treated as objects under review; IR-116 (session-level review, superseded in independence status by this document, not in content — IR-116's findings are independently reconfirmed, not overridden); RB-12 (IR-060 O-10 → ET-059 → IR-063/IR-064 → RR-002 §5 → ET-072, further advanced → this review, independently reconfirmed further advanced, not discharged); ADR-0012 (Accepted, unmodified) D3/D9; RCR-007 (Approved, unmodified); ET-058 (`fd03b4e8`) and ET-059 (`64e95472`), both unmodified in substance; ET-069/ET-070 (stale for future publication use, independently reconfirmed, §21); GOV-026/IR-115 (`3b1b908f`), baseline continuity only.
