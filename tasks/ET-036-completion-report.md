# ET-036 Completion Report

| Field | Value |
|---|---|
| Task | ET-036 |
| Status | Closed - IR-031 approved |
| Execution baseline | `3f54784` |
| Work type | Official-PyPI metadata assessment only |

## Outcome

With explicit authorization, ET-036 queried official PyPI JSON metadata for every package in the approved eight-package closure. The parseable evidence summary records the query provenance and comparison method. All eight locked versions equal the latest eligible stable version at the recorded query times; no package is outdated and no implementation ET is recommended.

| Package | Locked | Latest stable | Published (UTC) | Outdated | Classification |
|---|---:|---:|---|---|---|
| jsonschema | 4.26.0 | 4.26.0 | 2026-01-07 | No | No update candidate |
| attrs | 26.1.0 | 26.1.0 | 2026-03-19 | No | No update candidate |
| jsonschema-specifications | 2025.9.1 | 2025.9.1 | 2025-09-08 | No | No update candidate |
| referencing | 0.37.0 | 0.37.0 | 2025-10-13 | No | No update candidate |
| rpds-py | 2026.6.3 | 2026.6.3 | 2026-06-30 | No | No update candidate |
| typing-extensions | 4.16.0 | 4.16.0 | 2026-07-02 | No | No update candidate |
| rfc3339-validator | 0.1.4 | 0.1.4 | 2021-05-12 | No | No update candidate; maintenance-age observation |
| six | 1.17.0 | 1.17.0 | 2024-12-04 | No | No update candidate |

## Retained Evidence and Boundaries

`evidence/et-036/pypi-freshness-summary.json` is the machine-readable record. It includes every official endpoint, query timestamp, response digest, selection exclusions, PEP 440 comparison outcome, marker handling, and declared Python-target metadata. No release was selected solely by string order; no pre-release, development release, yanked-only release, or target-incompatible release was accepted.

No distribution was downloaded; no package was installed, updated, or otherwise modified. `pyproject.toml` and `requirements-et026.txt` remain unchanged, including their exact/hash-pinned closure. The pre-existing untracked `wheelhouse/` remains unchanged. No runtime, source, CI, remote, or `.gitignore` change occurred.

## Validation

| Check | Result |
|---|---|
| Full regression | 238 passed |
| Dependency integrity | `.venv\Scripts\python.exe -m pip check` reported no broken requirements |
| Diff hygiene | `git diff --check` passed |
| Review | IR-031 approved |

## Residual Risk

The result is a time-bounded PyPI metadata comparison, not a statement that dependencies are secure, supported, compatible in every environment, or approved for change. It does not replace the ET-034 offline vulnerability evidence, a future database refresh, release-note review, an independent official-source cross-check, or a future authorized recheck. The repository still has no remote/upstream, so publication/synchronization state is not verifiable.
