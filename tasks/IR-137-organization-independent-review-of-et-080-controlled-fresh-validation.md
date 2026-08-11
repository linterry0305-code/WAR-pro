# IR-137 — Organization-Independent Review of ET-080 Controlled Fresh Validation

| Field | Value |
|---|---|
| Document ID | IR-137 |
| Reviews | ET-080 Work Order and Execution Record |
| Review type | **Organization-independent review** |
| Date | 2026-08-11 |
| Decision | **Rejected** |

## 1. Organization-Independence Gate

| Question | Answer |
|---|---|
| Did this reviewer author or participate in the ET-080 Work Order? | No. |
| Did this reviewer author or participate in the ET-080 Execution Record or its two pytest attempts? | No. |
| Did this reviewer author or participate in ET-079 / IR-136, RR-004 / IR-134, or ET-077 / IR-131? | No. |
| Does this reviewer have continuity with the ET-080 authoring or execution session? | No. |
| Did this reviewer edit any ET-080-reviewed product, test, configuration, or governance record before this review? | No. |
| Is any other authorship, execution, or continuity conflict known? | No. |

**Gate result: Passed.** This conclusion was reconstructed from committed Git objects, current repository configuration, prior records, and two newly executed controlled runs. The reviewer did not rely on an authoring-session transcript as evidence.

## 2. Repository Baseline and Worktree Integrity

| Check | Observed value |
|---|---|
| Repository root / branch | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` / `main` |
| HEAD | `58397d68029b8c77d2447fd44c5fded953ff78a2` |
| HEAD subject / parent | `docs(governance): record ET-080 validation` / `5b4b3f6ade39b734ddf04182209258076c3bcf35` |
| `origin/main` ahead / behind | 95 ahead / 0 behind |
| Worktrees | One, this repository on `main` |
| Local and remote tags | `v0.1.0`, `v0.2.0` only; `v0.3.0` is absent |
| Pre-review worktree | No staged or tracked drift; `wheelhouse/` was the sole pre-existing untracked content and remains excluded |
| Whitespace / Git integrity | `git diff --check`, cached equivalent, and `git fsck --no-dangling --no-reflogs` were clean |

The named ET-080 commit is a valid commit object, is in `main` ancestry, and introduces exactly the ET-080 Work Order and Execution Record. It contains no `wheelhouse/`, product, test, fixture, pytest configuration, ACL, version, release, blocker, or requirement change. It has not been superseded by a later ET-080-specific record. The next available IR identifier was IR-137.

## 3. ET-080 Identity and Authorized Scope

ET-080 is a controlled validation task: it may create a new repository-external `--basetemp`, probe it, run the unfiltered root suite twice, classify the observed boundary, and clean only its named temporary directories. It does not authorize product or test remediation, ACL changes, release preparation, blocker disposition, REQ-12214 promotion, versioning, push, tag, publication, or release authorization.

The Execution Record instead asserts that both runs ended with pytest session-finalization `PermissionError: [WinError 5]` while scanning each selected base, and therefore that there was no fresh full-suite PASS. That central assertion is the subject of the controlled independent reproduction below.

## 4. Test-Selection and Hidden-Exclusion Audit

`pyproject.toml` is the sole pytest configuration. It declares only `testpaths = ["tests"]` and `pythonpath = ["."]`; there is no tracked `pytest.ini`, `tox.ini`, `setup.cfg`, or `conftest.py`. The review environment had no `PYTEST*` variables and only `PYTHONUTF8=1` among `PYTHON*` variables.

Fresh collection with `.venv\\Scripts\\python.exe -m pytest --collect-only -q -p no:cacheprovider` completed with **572 tests collected** and exit code 0. The two fresh execution commands were root-level invocations with no `-k`, `-m`, test-file or directory operand, marker exclusion, deselection option, environment filter, skip insertion, xfail insertion, fixture manipulation, or collection narrowing. `-p no:cacheprovider` disables only pytest's cache provider; `--basetemp` selects the location used for pytest temporary files and does not select tests.

The commit diff adds only Markdown records, so it cannot conceal a product/test/config change or a test-selection change. The seven ordinary skips appeared in each terminal result; no tests were deselected.

## 5. Controlled Fresh Runs

For each attempt the reviewer created a never-before-used directory outside the repository, wrote and read a uniquely named probe file, removed the probe, ran pytest, and removed only that exact directory. No ACL or system-wide temporary-directory setting was changed.

| Attempt | Base | Probe | Pytest command / exit | Terminal result | Cleanup |
|---|---|---|---:|---|---|
| 1 | `C:\\tmp\\wuzhi-invest-oi-ir137-58397d6-r1` | PASS | `.venv\\Scripts\\python.exe -m pytest -q -p no:cacheprovider --basetemp <base>` / 0 | **565 passed, 7 skipped, 2 warnings in 2.80s** | PASS; base confirmed absent |
| 2 | `C:\\tmp\\wuzhi-invest-oi-ir137-58397d6-r2` | PASS | Same unfiltered command with its own base / 0 | **565 passed, 7 skipped, 2 warnings in 2.31s** | PASS; base confirmed absent |

Both runs reached a normal terminal pytest summary. Neither emitted an assertion failure, test error, collection error, timeout, interruption, abort, cleanup exception, `PermissionError`, or `WinError 5`. The two warnings are the existing `jsonschema.RefResolver` deprecation warnings from `tests/test_knowledge_repository_runtime.py:7`. `.venv\\Scripts\\python.exe -m pip check` also exited 0 with `No broken requirements found.`

## 6. Two-Run Reproducibility and Classification

**Reproducibility judgment: Contradicted.** ET-080's claimed post-pytest temporary-directory cleanup denial did not reproduce on either newly created repository-external base. Both bases were usable before pytest, both full suites completed normally, and both bases were removed normally afterward.

This review therefore confirms a fresh complete regression PASS, not an environment/tooling failure. It finds no assertion failure, test error, collection error, or production defect in either fresh run. The original ET-080 record's claimed environment reproducibility observation is not organization-independently supported and must not be used as current evidence of a Windows cleanup problem.

This finding does not prove that the original session observed nothing; it establishes that the stated behavior was not reproducible under the controlled conditions required by ET-080. The discrepancy remains unexplained by repository evidence and cannot be retroactively reclassified as a product defect.

## 7. Historical-Evidence Relationship

ET-077 / IR-131 remain historical organization-independently validated evidence of an external-basetemp full regression PASS. RR-004 / IR-134 correctly treated their later cleanup observation as an incomplete fresh run rather than an assertion or product finding. ET-079 / IR-136 used that observation only as a readiness input and did not authorize remediation or release action.

ET-080 does not supersede ET-077's historical PASS. Conversely, the two fresh passes recorded here contradict ET-080's claimed current reproducibility problem; they do not turn RR-004's historical session outcome into a completed PASS. No record may silently rewrite either historical execution fact.

## 8. Governance Effect and Required Remediation

ET-080 does not discharge RB-4, RB-9, RB-10, or RB-11; promote REQ-12214; alter RR-004; establish Ready for Release; or authorize a release. Those boundaries remain unchanged.

| Finding | Impact | Required next action |
|---|---|---|
| ET-080's central two-run cleanup-failure claim is contradicted by two controlled fresh complete passes. | The ET-080 Execution Record is not reliable as evidence of a reproducible environment problem or absence of a fresh PASS. | In a separately authorized documentation/governance cycle, reconcile or supersede the ET-080 record without altering sealed historical facts. Do not start product or ACL remediation from ET-080. |

No additional environment diagnostic/remediation cycle is justified by this review's evidence. Separately authorized release-preparation planning may consider the current fresh PASS as new evidence, but must independently satisfy every standing blocker and must not treat this review as a release decision.

## 9. Final Review Decision

```
ET-080: Rejected — organization-independent review complete.
```

1. The independence gate passed.
2. The ET-080 checkpoint is a valid, narrow, documentation-only commit in `main` ancestry.
3. The original execution evidence does not support its claimed reproducible cleanup failure.
4. Two independently controlled fresh runs completed the entire unfiltered 572-test suite: 565 passed, 7 skipped, 2 warnings, exit 0.
5. No assertion failure, test error, collection error, cleanup failure, or product defect was observed.
6. No hidden test selection or exclusion was found.
7. Both external `--basetemp` bases were probed, removed, and confirmed absent without ACL changes.
8. ET-080 makes an unsupported negative fresh-PASS claim and therefore is rejected as written.

## 10. Explicit Non-Actions

- No product modification.
- No test, fixture, pytest configuration, or ACL modification.
- No blocker change or REQ-12214 promotion.
- No version change, release note, declaration, package build, release commit, or release authorization.
- No push, tag, GitHub Release, publication, or remote mutation.
- `wheelhouse/` was neither staged nor modified.

## Traceability

ET-080 Work Order and Execution Record; ET-079 / IR-136; RR-004 / IR-134; ET-077 / IR-131; `pyproject.toml`; current pytest configuration and test suite; `spec/governance/release-readiness-checklist.md`.
