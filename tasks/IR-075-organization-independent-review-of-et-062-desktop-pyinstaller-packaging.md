# IR-075 — Organization-Independent Review of ET-062

## Desktop PyInstaller Packaging and Frozen Resource Resolution Verification

| Field | Value |
|---|---|
| Status | **Approved with Observation** |
| Date | 2026-08-01 |
| Review type | Organization-Independent Review of ET-062 (Desktop PyInstaller Packaging and Frozen Resource Resolution Verification) |
| Object under review | ET-062 Work Order, ET-062 Execution Record, IR-074 (session-level, not independent), `desktop_app.spec`, `tests/test_desktop_app_pyinstaller_spec.py`, `tests/test_desktop_app_pyinstaller_packaging.py`, the two edited functions in `tests/test_desktop_app_shell.py` / `tests/test_desktop_app_shell_validation_workflow.py`, commit `fc8c47a4cb35ee8a7d388916bb9321b215f421c9` |
| Reviewer roles discharged | Organization-Independent Reviewer; Software Architecture Reviewer; Governance Reviewer; Requirements & Traceability Auditor |
| Supporting evidence treated as input, not authority | ADR-0012, RCR-007, the Requirements Catalog (v1.15.0), the Traceability Matrix (GOV-008 section), ET-030–ET-034 (build-tool acquisition precedent), IR-073 (organization-independent, unmodified), `desktop_app/resource_locator.py` (ET-056, unmodified), `tests/test_desktop_app_resource_locator.py` (ET-056, unmodified) |

## Phase 0 — Independence Declaration

| Question | Answer |
|---|---|
| Fresh session, no transcript continuity with ET-062's authoring, execution, or IR-074? | **Yes.** This session opened with no memory of, and no transcript continuity with, any session that wrote ET-062's Work Order or Execution Record, built the PyInstaller bundle, edited the two pre-existing tests, or authored IR-074. |
| Did this reviewer participate in ET-062's design, execution, or IR-074's authoring? | **No.** Commit `fc8c47a` and every task document under review were encountered here only as objects under review, first read during this session. |
| Does this satisfy the Repository's own established organization-independent precedent? | **Yes** — same clauses IR-070/IR-072/IR-073 tested: different working session, different agent instance, no participation in authoring, authorizing, executing, testing, recording, or reviewing the object under review. |
| Residual limitation | Independence rests on this reviewer's declaration plus the fact that every finding below was re-derived from primary artifacts (repository state, git objects, source diffs, freshly re-executed tests, and one external provenance re-check against PyPI's own published JSON metadata) — not accepted from ET-062's, IR-074's, or the Execution Record's own prose. |

**Independence holds. Proceeding to build IR-075.**

## 1. Repository Baseline

Re-derived directly from the repository and the git object store; no value below was assumed from any prior document or from this session's own instructions.

| Check | Observed value |
|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` |
| Current branch | `main` |
| HEAD (full SHA) | `fc8c47a4cb35ee8a7d388916bb9321b215f421c9` |
| HEAD subject | `feat(desktop): add PyInstaller onedir packaging` |
| Parent | `fe2c7cf5545ffe01ce21633ad4a85e2a0aa00155` (IR-073) |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` (the v0.2.0 release commit) |
| Ahead / behind vs `origin/main` | ahead 25, behind 0 |
| `git status --porcelain` (before this review's own write) | Exactly one entry: `?? wheelhouse/` — pre-existing, untracked, out of scope for every review in this chain |
| Staged / modified (tracked) / deleted files | None |
| Git operation in progress (merge/rebase/cherry-pick/bisect/revert) | None |
| `git diff --check` | Clean, exit 0 |
| Recent history | `fc8c47a` (ET-062) ← `fe2c7cf` (IR-073) ← `6121f96` (GOV-013) ← `acd57e6` (IR-072) ← `5f2c4c4` (ET-061-R1) ← `61c7c46` (ET-061) — an unbroken committed chain |

**Baseline verdict: matches ET-062's own disclosed baseline (Work Order §2) exactly. No divergence found. Proceeding.**

## Review Scope — documents re-read in full this session

ADR-0012, RCR-007, ET-062 Work Order, ET-062 Execution Record, IR-074 (full), the current Requirements Catalog (`spec/04-requirements-catalog.md`, v1.15.0 — version-history entries and the two rows for REQ-12212/REQ-12213), the current Traceability Matrix (`spec/governance/traceability-matrix.md`, GOV-008 section), `desktop_app.spec`, `desktop_app/resource_locator.py` (ET-056, unmodified), `tests/test_desktop_app_pyinstaller_spec.py`, `tests/test_desktop_app_pyinstaller_packaging.py`, `tests/test_desktop_app_resource_locator.py` (the `_MEIPASS`-simulation helper only, for contrast), the full diff of the two edited pre-existing test functions (`git show fc8c47a`), ET-030, ET-032, ET-033 (build-tool/security-asset acquisition precedent), `pyproject.toml`.

## 2. Build-Tool Governance Findings

**Question:** was PyInstaller's first-ever introduction into this Repository (version selection, install source, acquisition method, provenance evidence) properly authorized?

**Independently re-derived findings:**

- `git grep -i pyinstaller -- adr/ tasks/RCR-*` confirms only ADR-0012 and RCR-007 mention it pre-ET-062, and both **explicitly decline** to authorize installation themselves — ADR-0012's Consequences clause: *"It does not itself authorize... installing Tkinter's PyInstaller tooling, creating `desktop_app/`, creating any `.spec` file, or building a binary — those remain separately authorized implementation Work Orders per the Discovery record's Phase K sequence."* That same sentence names the Phase K sequence as: *Application Service Extraction, Resource Locator, Desktop Shell, Validation and Error Presentation, Report Preview and Export, **PyInstaller Packaging**, Windows Smoke Test, Security and SBOM, Release Candidate and Publication.* **PyInstaller Packaging is named as one single phase/Work Order, not split into a separate acquisition phase and a separate implementation phase.** This is independently verified by direct reading of ADR-0012, not accepted from ET-062's own citation of it.
- Version fixation (`6.21.0`) is reasoned, not reflexive: independently re-verified against PyPI's own published JSON metadata (`https://pypi.org/pypi/pyinstaller/6.21.0/json`, fetched fresh by this review) — the `win_amd64` wheel's classifiers do include `Programming Language :: Python :: 3.14` and `requires_python: <3.16,>=3.8`, consistent with this project's pinned `3.14` interpreter. This is not merely "latest by default"; the compatibility basis is real.
- **SHA-256 provenance independently re-verified.** This review fetched PyPI's own JSON API for `pyinstaller==6.21.0` directly (not from any Repository document) and confirmed the published digest for `pyinstaller-6.21.0-py3-none-win_amd64.whl` is exactly `7fae06c494ce0ebfe6bd3055c0e409def884f63af2e3705d06bd431ad9237fc7` — **byte-identical** to the Execution Record's §2 claim. This is genuine, externally-checked provenance evidence, not a self-reported figure taken on faith.
- ET-030/ET-032/ET-033 precedent independently re-read: ET-032 was explicitly **"Blocked — explicit acquisition/install authorization required"** because *no prior instruction of any kind* specified acquisition parameters for the security-scanning tool; ET-033 then supplied a distinct, Product-Owner-authorized acquisition record before ET-034 used the tool. This three-step separation exists because ET-032's authorization was **silent** at the outset.
- ET-062's situation differs materially at its root: this session's own chat-based execution instruction that created ET-062 **already named** the exact version-selection method, install source, and integrity-evidence requirement *before* any acquisition occurred — it was never silent in the way ET-032 was. Combined with ADR-0012's own framing of "PyInstaller Packaging" as one Phase K item (not two), the stricter ET-032→033→034 separation is a defensible alternative reading but not the only correct one, and its absence here is not the same defect ET-032 was blocked for.
- `pyproject.toml`'s eight-package closure is confirmed unmodified (`grep -in pyinstaller pyproject.toml` → no match; the eight-package `dependencies` block re-read in full, byte-identical to the ADR-0008/RCR-001 closure). `wheelhouse/` remains the sole pre-existing untracked entry, unchanged.

**Independent determination:** the Build-Tool Governance Gate resolution in ET-062/IR-074 §1 is **correct on the merits**, not merely internally consistent. The single disclosed judgment call — one Work Order performing both the acquisition decision and its execution, rather than mirroring ET-032/033/034's three-step split — is a reasonable reading of ADR-0012's own single-phase Phase K framing and is distinguishable from ET-032's blocked case because ET-062's authorizing instruction was never silent about acquisition parameters. This is recorded as a non-blocking observation (Finding F-1 below), consistent with IR-074's own disclosure, not as a defect.

## 3. Packaging Findings

Independently re-read `desktop_app.spec` in full:

| Check | Independent verification |
|---|---|
| Onedir, never onefile | `EXE(..., exclude_binaries=True)` immediately followed by `COLLECT(...)`; no `exclude_binaries=False` form anywhere in the file — confirmed by direct reading, matching ADR-0012 D4 |
| Minimal resource set | `datas` contains exactly the four `config/*.yaml` files (`decision_weights.yaml`, `evidence_lifetime.yaml`, `extraction_rules.yaml`, `source_trust.yaml`), each mapped to `config/`; no `Tree()` call; no other directory referenced — confirmed by direct reading |
| No unauthorized Repository resource | No `war_pro`, `schemas`, `docs`, `references`, `spec`, `adr`, `tasks`, `examples`, `templates`, or `wheelhouse` path literal appears in the spec file, independently re-confirmed by direct reading (not merely by re-running the guard test) |
| No dependency on the source tree | `pathex=[str(REPO_ROOT)]` is used only for PyInstaller's own import-graph discovery at build time, not embedded as a runtime search path in the frozen output; the actual frozen bundle's independence from `ROOT` is verified at the test level (§4 below), not merely asserted in the spec |
| Single entry point | `Analysis([str(REPO_ROOT / "desktop_app" / "__main__.py")], ...)` — the only script passed to `Analysis` |

**Independent verdict: the spec file matches its own claims and ADR-0012 D4/D7 exactly. No defect found.**

## 4. Frozen Resource Resolution Findings

This is the item the review instructions flagged for direct scrutiny: is verification driven by a real Bundle, not a simulated `sys._MEIPASS`?

Independently read `tests/test_desktop_app_pyinstaller_packaging.py` in full, and contrasted it against `tests/test_desktop_app_resource_locator.py` (ET-056):

- `tests/test_desktop_app_resource_locator.py` proves the existing helper **does** simulate `sys._MEIPASS` for its own frozen-mode cases: `monkeypatch.setattr(sys, "_MEIPASS", str(meipass), raising=False)` against a synthetic, hand-made fixture directory. This is the pre-existing, disclosed simulation baseline.
- `tests/test_desktop_app_pyinstaller_packaging.py`'s `onedir_bundle` fixture instead invokes `subprocess.run([sys.executable, "-m", "PyInstaller", str(SPEC_PATH), ...])` — a **real, external PyInstaller build process**, writing to `tmp_path_factory`'s own directory (independently outside `ROOT`, confirmed by `test_the_bundle_does_not_depend_on_the_repository_source_tree`'s own `not onedir_bundle.is_relative_to(ROOT)` assertion). This is a genuine onedir bundle on disk, not a fixture.
- The resolution test then does **`monkeypatch.delattr(sys, "_MEIPASS", raising=False)`** (explicitly removing `_MEIPASS` rather than setting it) and instead sets `sys.frozen = True` and `sys.executable = str(exe_path)`, forcing `ResourceLocator`'s own, unmodified `_frozen_base_candidates()` down its **executable-directory / `_internal`** search branch — which only succeeds if the real, on-disk `_internal/config/` produced by the real build actually exists and is discoverable. This is independently confirmed correct by direct reading of `desktop_app/resource_locator.py`'s `_frozen_base_candidates()`/`_resolve_frozen_base_path()` logic (unmodified, ET-056).
- **Independent nuance not fully surfaced by IR-074:** this method is real-bundle verification in the sense the instructions ask about (no synthetic `_MEIPASS` value, no hand-made fixture directory — the file layout is exactly what PyInstaller itself produced) but it still monkeypatches `sys.frozen`/`sys.executable` on the **pytest-hosting interpreter**, rather than launching `WAR Pro.exe` as its own OS process and observing that process's own, self-set `sys.frozen`/`sys._MEIPASS`/`sys.executable` values. No test in this Repository — before or after ET-062 — has ever executed the frozen `.exe` as a subprocess. This is disclosed, not hidden: the module's own docstring states it is "REQ-12213 frozen-packaging/resource-resolution verification only... does not claim a Windows 11 UI smoke test or any binary-level end-to-end release acceptance," and ADR-0012 D12/REQ-12215 explicitly defer that exact gap to a future Windows 11 Smoke Test. This is recorded as a non-blocking observation (Finding F-2 below), not a defect — the claim boundary in the Execution Record (§16) and the test docstring are already honest about it.
- Content identity (`filecmp.cmp(..., shallow=False)`) and CWD-independence (`monkeypatch.chdir()` away from both `ROOT` and the bundle directory, and independent confirmation that `desktop_app/resource_locator.py` contains no `Path.cwd()` call by direct reading) were both independently re-confirmed by direct source reading, not merely by re-running the test.

**Independent verdict: the frozen-resolution verification is real-bundle-driven and correctly avoids `_MEIPASS` simulation as the instructions frame the question; a residual, disclosed distinction (no true subprocess execution of the frozen `.exe`) remains and is correctly deferred to the future Windows 11 Smoke Test, not overclaimed as already satisfied.**

## 5. Requirements Findings

Verbatim requirement text re-checked against **RCR-007 (Approved)** directly, not accepted from the Catalog's own prose.

| Requirement | Catalog v1.15.0 registered state (independently re-read, unedited by ET-062) | ET-062's own claim (Execution Record §16 / Work Order §11) | Independent verdict |
|---|---|---|---|
| REQ-12212 | **Not implemented** | "Engineering implementation completed... pending independent review and later governance reconciliation. **Not** claimed implemented/satisfied/closed." | **No overclaim.** ET-062's own claim is strictly narrower than what the Catalog still (correctly) shows; the two are consistent by design — this ET does not edit the Catalog. |
| REQ-12213 | **Partially implemented**, "frozen binary end-to-end pending" | "Frozen packaging / config-resource-resolution verification completed. Binary-level end-to-end UI acceptance remains pending a future Windows 11 Smoke Test." | **No overclaim.** Matches the Catalog's own pre-existing "partially implemented... pending" framing exactly; the new evidence (§4 above) supports exactly the increment claimed — real-bundle config resolution — and nothing further. |
| REQ-12214..12217 | Not implemented | Not touched, not claimed | **Correct** — no packaging/release/checksum/smoke-test/SBOM/signing claim appears anywhere in ET-062's own text |
| RCR-007 / ADR-0012 normative text | Unchanged | Not touched | **Correct** — `git log --oneline -- adr/ADR-0012-*.md` and `-- tasks/RCR-007-*.md` both independently show only the original `05e5a76` authoring commit; no commit since, including `fc8c47a`, touched either file |

**No overclaim identified anywhere. No underclaim identified either** — ET-062's own claim boundary in Execution Record §16 is, if anything, more conservative than what the independently-verified evidence (§3, §4 above) would support (it explicitly declines to claim REQ-12213 "complete," only "frozen packaging verification completed").

## 6. Architecture Findings

| Boundary | Independent verification |
|---|---|
| `desktop_app/**` unmodified | `git show fc8c47a --stat` independently enumerated 8 changed files: `desktop_app.spec`, three `tasks/ET-062-*`/`IR-074` documents, two new `tests/test_desktop_app_pyinstaller_*.py` files, and one function each in two pre-existing test files. **No path under `desktop_app/` appears in the commit.** `desktop_app/resource_locator.py` independently re-read and confirmed byte-identical in logic to its ET-056 form (no `chdir`, no `_MEIPASS`-writing code, no environment-variable override). |
| `war_pro/` not imported, not bundled | Independently confirmed: no `war_pro` path literal in `desktop_app.spec`; no `war_pro` reference in either new test module (re-read in full) |
| ADR-0008/RCR-001 eight-package runtime closure unchanged | `pyproject.toml` re-read in full; the eight-package `dependencies` block is byte-identical to the ADR-0008 closure; no `pyinstaller` entry anywhere; `pip check` independently re-run by this review (see §7) — clean |
| No new outbound network call in owned runtime code | No `desktop_app/**` file was touched by `fc8c47a` (confirmed above); PyInstaller's own PyPI acquisition is a build-time action outside any Desktop App code path, independently distinguishable from REQ-12204's runtime no-network boundary, which governs the application's own code, not this session's build-tooling acquisition |
| Catalog / Traceability Matrix / ADR / RCR untouched | `git show fc8c47a --stat -- spec/04-requirements-catalog.md spec/governance/traceability-matrix.md` independently returns empty; `git log -- adr/ADR-0012-*.md` and `-- tasks/RCR-007-*.md` show no commit past `05e5a76` |

**Independent verdict: no Architecture Violation found. Every boundary ET-062 claims to have preserved is independently confirmed preserved.**

## 7. Regression Findings

Re-executed independently in this session, in the Repository's pre-existing `.venv` — no package installed, upgraded, or removed by this review:

| Check | Result |
|---|---|
| `python -m pytest -q` (full regression, no opt-in flag) | **556 passed, 1 failed, 5 skipped, 2 warnings** — reproduces the Execution Record §13 "after" figure exactly |
| The one failure | `tests/test_desktop_app_shell_validation_workflow.py::test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1` — same node as the disclosed, pre-existing GOV-013-era baseline failure (Catalog version advanced past `1.14.0`); independently confirmed **not** a new or changed failure, and **not** touched by `fc8c47a`'s diff |
| `python -m pytest -q tests/test_desktop_app_pyinstaller_spec.py` | **5 passed** — independently re-run in isolation |
| `git diff --check` | Clean, exit 0 |
| `python -m pip check` | `No broken requirements found.` |
| `git status --porcelain` | Exactly one entry, `?? wheelhouse/` — pre-existing, unrelated |

The opt-in, real-build packaging-validation module (`tests/test_desktop_app_pyinstaller_packaging.py`, gated behind `ET062_RUN_PYINSTALLER_BUILD=1`) was **not** re-executed by this review: running it would require installing/using PyInstaller and performing a new local build, an action this review's own governance role (read-only, non-modifying, no new package operation) correctly does not perform. Its four cases were independently re-read line-by-line instead (§3, §4 above) and found to test exactly what the Execution Record claims; the Execution Record's own reported result (**4 passed in ~21s**) is treated as ET-062's own evidence, not independently re-executed by this review — recorded as an explicit evidence boundary, not silently assumed.

**Independent verdict: no new failure. The one known failure is unchanged in identity and cause. Regression discipline holds.**

## 8. Test Guard Findings

Independently diffed both edited functions via `git show fc8c47a -- tests/test_desktop_app_shell.py tests/test_desktop_app_shell_validation_workflow.py`:

- `tests/test_desktop_app_shell.py::test_no_packaging_artifact_was_introduced` → renamed `test_only_the_et062_authorized_spec_file_exists_and_no_build_or_dist_persists`. Original assertion `list(ROOT.glob("*.spec")) == []` → new assertion `list(ROOT.glob("*.spec")) == [ROOT / "desktop_app.spec"]`. The `not (ROOT / "build").exists()` / `not (ROOT / "dist").exists()` / `list(DESKTOP_APP_DIR.rglob("*.spec")) == []` lines are **unchanged**.
- `tests/test_desktop_app_shell_validation_workflow.py::test_req_12212_remains_unsatisfied_and_no_packaging_artifact_exists` → renamed `test_req_12212_frozen_packaging_verified_but_no_build_or_dist_persists`. Same narrowing pattern, same unchanged `build`/`dist` absence assertions.
- **Guard intent independently confirmed preserved, not weakened**: neither rewritten assertion permits "any `.spec` file" (which would have been a lax, over-permissive rewrite) — each now demands **exactly** `desktop_app.spec`, still forbidding proliferation of additional spec files, and both continue to forbid any `build/`/`dist/` persistence.
- **Authorization boundary independently confirmed**: neither file is the one Forbidden-Files-protected node (`test_the_requirements_catalog_and_traceability_matrix_are_untouched_by_et_061_r1`, confirmed byte-unmodified by this review's own regression run, §7). Both edited functions fall within the Work Order's own "relevant desktop targeted tests" / Source-Level Tests authorization (§9), independently re-read from the Work Order text itself, not accepted from the Execution Record's characterization of it.
- **Scope discipline**: each file changed by exactly 4 net lines (a docstring line and one changed assertion; `git show` confirms `+8/-4`, i.e., one function per file), with every other test function and assertion in both files left untouched — independently confirmed by reading the full diff, not just the function names.

**Independent verdict: both edits are legitimate, narrowly-scoped guard updates that are the direct, foreseeable, and correctly-narrowed consequence of ET-062's own authorized action, not a rule-bent workaround. No defect found.** This review notes, as IR-074 itself already disclosed, that a stricter alternative (leaving both tests failing as a second disclosed baseline exception, matching the GOV-013 precedent) was available and not taken — recorded as a non-blocking observation (Finding F-3 below), not a defect, since the chosen path preserves rather than weakens each test's protective purpose.

## 9. Findings

| ID | Severity | Type | Blocking | Summary |
|---|---|---|---|---|
| **F-1** | Low | Governance-process judgment call | No | ET-062 folded the PyInstaller acquisition decision and its execution into a single Work Order, rather than mirroring ET-032→033→034's three-step acquisition-only-then-implementation separation. Independently determined to be a defensible reading of ADR-0012's own single-phase "PyInstaller Packaging" Phase K framing, and distinguishable from ET-032's blocked case because ET-062's authorizing instruction was never silent about acquisition parameters (§2 above). Not a defect; worth a future governance-hygiene note if this Repository later wants a uniform rule for build-tool acquisitions. |
| **F-2** | Low | Test-methodology disclosure gap | No | No test in this Repository, before or after ET-062, has executed the frozen `WAR Pro.exe` as an actual OS subprocess and observed its own, self-set `sys.frozen`/`sys._MEIPASS` values; the new packaging-validation test instead monkeypatches those attributes on the pytest-hosting interpreter while pointing at a real, on-disk PyInstaller-built bundle (§4 above). This is honestly disclosed in the test module's own docstring and in the Execution Record's claim boundary, and the residual gap is explicitly assigned to the future Windows 11 Smoke Test (ADR-0012 D12/REQ-12215) — not overclaimed as already closed. Recorded so a future reviewer of that Smoke Test knows this specific gap is what it must close. |
| **F-3** | Informational | Test-remediation-style alternative | No | The two pre-existing "no packaging artifact" tests were narrowed rather than left failing as a second disclosed baseline exception (the posture this Repository used for the GOV-013-era Catalog-version test). Both approaches are legitimate under this Repository's own precedent; the chosen one preserves rather than weakens guard intent (§8 above). No action required. |

No Defect, no Condition, and no finding rises to blocking. All three findings are disclosed judgment calls or methodology notes, not overclaims, underclaims, traceability gaps, regressions, or architecture violations.

## Final Review Decision

```
ET-062: Approved with Observation
```

**Basis.** Every substantive claim in ET-062's Work Order and Execution Record — the Build-Tool Governance Gate resolution, the onedir/minimal-resource spec design, the real-bundle frozen-resolution verification, the REQ-12212/REQ-12213 claim boundary, the architecture-boundary preservation, the regression figures, and the two test-guard edits — was independently re-derived in this fresh session from primary sources (git objects, source diffs, re-executed tests, direct reading of `desktop_app.spec` and `desktop_app/resource_locator.py`, and one externally-verified PyPI provenance re-check) and found accurate, with no overclaim and no underclaim. The three findings above (F-1, F-2, F-3) are non-blocking disclosed judgment calls and methodology notes, consistent with IR-074's own honest self-disclosure, not defects that invalidate ET-062's evidence.

## 10. ET-062 Closure Eligibility

| Question | Independent determination |
|---|---|
| Is REQ-12212 eligible to enter a future Governance Reconciliation cycle? | **Yes.** ET-062 supplies independently-verified engineering-implementation evidence (a real onedir build succeeds, guarded by static tests) sufficient for a future GOV cycle to advance the Catalog/Matrix wording from "not implemented" to an "implemented at source level / engineering-complete, release-unverified" framing — matching the precedent GOV-013 used for REQ-12209/12210/12211. This review does not perform that reconciliation itself. |
| Is REQ-12213 eligible to enter a future Governance Reconciliation cycle? | **Yes**, narrowly. The Catalog's existing "partially implemented... frozen binary end-to-end pending" wording may be reconciled to additionally cite ET-062's real-bundle config-resolution verification as newly-discharged evidence, while explicitly preserving "binary end-to-end / Windows 11 Smoke Test pending" as the still-open residual (per F-2 above). No broader advancement is supported. |
| Is ET-062 Eligible for Closure? | **Yes.** This organization-independent review found no Defect and no blocking Condition. A future GOV cycle may record ET-062 as Closed, citing IR-074 (session-level) and this IR-075 (organization-independent) exactly as GOV-013 cited IR-071/IR-072 for ET-061-R1. This review does not itself perform that closure or reconciliation act. |

## 11. Files Created

- `tasks/IR-075-organization-independent-review-of-et-062-desktop-pyinstaller-packaging.md` (this file)

## Explicit Non-Actions

| Non-action | Confirmed |
|---|---|
| Production code, tests, ADR, RCR, Requirements Catalog, or Traceability Matrix modified | **No** |
| `pyproject.toml` modified | **No** |
| `desktop_app/`, `tests/`, `desktop_app.spec`, `adr/` touched | **No** |
| ET-062, IR-074, or any prior task document edited | **No** — all read-only |
| A real PyInstaller build performed by this review | **No** — evidence re-read and independently cross-checked (git diff, direct source reading, PyPI provenance fetch, re-executed default-suite tests), not re-built |
| Package installed, upgraded, or removed | **No** |
| GOV-014, Windows 11 Smoke Test, or ET-063 started | **No** |
| Any Runtime modified | **No** |
| Push, tag, or release | **No** |

## Traceability

IR-075 (this review — organization-independent); ET-062 (Work Order, Execution Record, both treated as objects under review, unmodified), commit `fc8c47a4cb35ee8a7d388916bb9321b215f421c9`; IR-074 (session-level supporting review, not organization-independent, unmodified, sealed); ADR-0012 (Accepted, unmodified since `05e5a76`); RCR-007 (Approved, unmodified since `05e5a76`); ET-030–ET-034 (Closed, cited as build-tool-acquisition precedent, unmodified); IR-073 (organization-independent, `fe2c7cf5`, unmodified); GOV-013 (Closed, unmodified); DOC-004 **v1.15.0** (`spec/04-requirements-catalog.md`, unmodified by this review); `spec/governance/traceability-matrix.md` (GOV-008 section, unmodified by this review); GOV-014 (**not started, not scoped, not derived by this review**); ET-063 (**not started, not scoped, not derived by this review**).
