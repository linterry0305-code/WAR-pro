# IR-131 — Organization-Independent Review of ET-077 Fresh Pytest Environment Validation

| Field | Value |
|---|---|
| Document ID | IR-131 |
| Reviews | ET-077 Work Order, ET-077 Execution Record, and IR-130's stated session-level boundary |
| Review type | **Organization-independent review** |
| Date | 2026-08-11 |
| Decision | **Approved** |

## 1. Organization-Independence Gate

| Question | Answer |
|---|---|
| Did this reviewer author or participate in the ET-077 Work Order? | No. |
| Did this reviewer author or participate in the ET-077 Execution Record? | No. |
| Did this reviewer author or participate in IR-130? | No. |
| Did this reviewer perform ET-077's pytest execution or choose its temporary-directory workaround? | No. |
| Does this reviewer have continuity with the preceding ET-077 session transcript? | No. |
| Did this reviewer edit any ET-077-reviewed source, test, configuration, or governance document before this review? | No. |
| Is any other authorship, execution, or continuity conflict known? | No. |

**Gate result: Passed.** The conclusion below was reconstructed from committed Git objects, repository files, test code, configuration, and fresh command evidence. IR-130 correctly describes itself as session-level only and is not used as a substitute for this review.

## 2. Repository and Git Reconstruction

| Check | Observed value |
|---|---|
| Repository root | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` |
| Branch / HEAD | `main` at `2ea777d1bc38e9197ec08d67dee103e541a439c1` |
| HEAD subject | `test(et-077): validate fresh pytest environment` |
| HEAD parent / ET-077 baseline | `9138c96883235c9a6d01ee7f63f4a27b6a4d1477` |
| `origin/main` | `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` |
| Ahead / behind | 88 ahead / 0 behind |
| Worktree | One worktree, this repository on `main` |
| Tracked or staged drift before this IR | None |
| Untracked content | `wheelhouse/` only; pre-existing and excluded |
| `git diff --check` / cached equivalent | Clean |
| Git object integrity | `git fsck --no-dangling --no-reflogs` completed cleanly |

ET-077 Work Order, Execution Record, and IR-130 are all first introduced by `2ea777d`. That commit is in current `main` ancestry and is the only commit after its declared baseline; therefore no later commit supersedes its evidence. Its diff adds exactly those three Markdown files. It does not alter production code, tests, pytest configuration, fixtures, test discovery, requirements, release records, blockers, RR-003, or artifacts.

The highest existing IR identifier was IR-130, so **IR-131** is the first available identifier.

## 3. Full-Suite Authenticity and Test-Selection Review

`pyproject.toml` is the only pytest configuration and declares only `testpaths = ["tests"]` and `pythonpath = ["."]`. There is no `pytest.ini`, `tox.ini`, `setup.cfg`, or `conftest.py` in the repository. The review environment had no `PYTEST*` variable and only `PYTHONUTF8=1` among `PYTHON*` variables; it cannot select or exclude tests. Collection using `.venv\\Scripts\\python.exe -m pytest --collect-only -q -p no:cacheprovider` reported **572 tests collected**.

ET-077's command is a root-level invocation of `python -m pytest -q -p no:cacheprovider --basetemp <directory>`. It names no test file or directory, uses neither `-k` nor `-m`, passes no deselection option, and disables only pytest's cache plugin. `--basetemp` controls pytest's temporary-files location; it is not a test-selection option. The fresh run reproduced 565 passed plus 7 skipped, exactly accounting for all 572 collected tests. It reported no deselected tests, failures, errors, collection errors, or timeouts.

No hidden selection or exclusion was found. The ET-077 commit also adds no `skip`, `xfail`, marker, rename, fixture, or configuration change. The seven skips are normal reported skips, not unreported exclusions.

## 4. Controlled Temporary-Directory Semantics

The Execution Record's chosen ET-077 path, `C:\\tmp\\wuzhi-invest-et077-9138c96`, is outside the repository. The independently-created fresh path was `C:\\tmp\\wuzhi-invest-oi-review-2ea777d-r2`, also outside the repository and not the ET-077 path. A create/write/read/remove probe succeeded before pytest, and the directory was removed and confirmed absent in a `finally` cleanup step after validation.

The fresh command retained the repository as its working directory and did not set `PYTHONPATH`, change application source-root resolution, replace test data, alter config or fixtures, monkeypatch product logic, disable safety checks, or skip tests. Its only pytest-specific environment direction was `--basetemp`. The resource locator has no environment-variable resource-root override and resolves a source checkout from its own module location; frozen-mode candidates come only from simulated `sys._MEIPASS` and `sys.executable` locations. Accordingly, the controlled external directory is legitimate environment isolation for pytest's `tmp_path` files, not test manipulation.

## 5. Source-Root False-Positive Reconstruction

The three assertions named by ET-077 are present and test the same privacy/security invariant:

| Test | Invariant |
|---|---|
| `test_frozen_runtime_without_a_resource_root_fails_closed` | `AnalysisService()` in a simulated frozen runtime with no resource root raises `ResourceError`, not `AnalysisError`, and its error text does not expose `ROOT`. |
| `test_frozen_runtime_never_falls_back_to_the_source_tree` | `ResourceLocator()` with an empty simulated frozen root raises `ResourceError` and its error text does not expose `ROOT`. |
| `test_a_frozen_runtime_without_resources_fails_closed_with_no_source_tree_fallback` | The real startup composition fails without creating a window, reports one error without `ROOT`, and leaves its temporary directory empty. |

`desktop_app/resource_locator.py` resolves frozen resource candidates from `sys._MEIPASS` and the simulated executable directory, then raises `ResourceError` listing searched candidates when no packaged `config/` exists. It explicitly does not fall back to `_SOURCE_BASE_PATH` in frozen mode. Each test supplies `tmp_path` as the simulated frozen/executable location. If pytest allocates `tmp_path` beneath the repository, the correctly reported searched path contains the repository root as an ancestor; the tests' intentional `str(ROOT) not in ...` containment check then fails even though the product did not choose or reveal a source-tree fallback. This is path-containment/string exposure caused by test-environment placement.

With the external `--basetemp`, `tmp_path` is outside `ROOT`, so the same test setup verifies the intended invariant without its synthetic path itself containing `ROOT`. The fresh complete pass, together with the unchanged frozen-resolution implementation and unchanged tests, supports the classification of the three earlier failures as environment-induced false positives rather than a masked product defect.

## 6. Fresh Validation Evidence

| Command | Exit code | Observed result |
|---|---:|---|
| `.venv\\Scripts\\python.exe -m pytest -q -p no:cacheprovider --basetemp C:\\tmp\\wuzhi-invest-oi-review-2ea777d-r2` | 0 | **565 passed, 7 skipped, 2 warnings in 2.37s** |
| `.venv\\Scripts\\python.exe -m pip check` | 0 | `No broken requirements found.` |

The two warnings are both the existing `jsonschema.RefResolver` deprecation warning at `tests/test_knowledge_repository_runtime.py:7`. The fresh output has no deselected count because no selection filter was used, and no failure/error/collection/timeout/permission result. Cleanup reported `CLEANUP=PASS`.

## 7. Evidence-Overclaim and Product-Defect Review

ET-077's recorded full-suite result is independently reproduced exactly and is correctly bounded to fresh regression evidence. Its Execution Record distinguishes permission/setup failure from assertion results, identifies the source-root issue as test-environment placement, retains the two warnings and seven skips, and expressly says it does not discharge blockers, change REQ-12214, modify RR-003, authorize release, or claim a permanent product fix. No evidence overclaim was found.

No genuine product defect was identified in this review scope. This approval confirms only the credibility of ET-077's regression evidence; it is not a release-readiness approval, blocker disposition, or publication authorization.

## 8. Final Decision

```
ET-077: Approved — organization-independent review complete.
```

1. The `565 passed / 7 skipped / 2 warnings` evidence is credible.
2. It is a complete, unfiltered regression-suite result.
3. The controlled temporary directory did not change test or product semantics.
4. The three source-root failures are environment-induced false positives, not a product defect.
5. No hidden test selection or exclusion exists.
6. ET-077 does not overclaim its evidence.
7. Fresh regression evidence may be treated as closed for this baseline; no blocking remediation is required for ET-077.

This result does **not** change any blocker, REQ-12214 state, or RR-003 historical `Not Ready` decision. It permits a separately authorized, new governance cycle to assess release sequencing using this evidence; it does not start or predetermine that assessment.

## 9. Explicit Non-Actions

No blocker disposition changed. No REQ-12214 state changed. RR-003 was not modified. No push, tag, GitHub Release, publication, release artifact, checksum publication, or remote mutation was performed. `wheelhouse/` was not added or modified.

## Traceability

ET-077 Work Order and Execution Record; IR-130; IR-127; IR-129; `pyproject.toml`; `desktop_app/resource_locator.py`; `tests/test_desktop_app_analysis_service_resource_resolution.py`; `tests/test_desktop_app_resource_locator.py`; `tests/test_desktop_app_shell_startup_errors.py`.
