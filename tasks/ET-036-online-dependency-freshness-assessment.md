# ET-036 - Online Dependency Freshness Assessment

| Field | Value |
|---|---|
| Status | Closed - IR-031 approved |
| Work type | Documentation / official-PyPI metadata evidence |
| Evidence baseline | `3f54784` |
| Review package | IR-031 |
| Authorization | Official PyPI metadata queries only; no download, installation, or upgrade |

## Objective and Scope

Assess the approved eight-package exact/hash-pinned closure for version freshness without changing it. The assessment uses only the official PyPI JSON metadata API and retains a machine-readable, per-package metadata summary in `evidence/et-036/pypi-freshness-summary.json`.

ET-036 does not download distributions, run `pip install`, upgrade a package, change `pyproject.toml` or `requirements-et026.txt`, add an artifact to `wheelhouse/`, or alter runtime, source, CI, remote, or `.gitignore` behavior.

## Method

For each exact pin, query `https://pypi.org/pypi/<package>/json`. Select the highest PEP 440 final release that has a non-yanked distribution with a declared `Requires-Python` match for at least one supported project target, Python 3.11 through 3.15. Pre-releases, development releases, invalid versions, fully yanked releases, and releases whose non-yanked distributions support none of those targets are excluded. This is semantic version comparison, not a string comparison.

The evidence identifies the source URL, UTC query time, response SHA-256 and byte length, locked/latest versions, latest-release upload time, declared target support, excluded-release count, marker, result, classification, and limitations. The immutable closure inputs are also SHA-256 recorded.

## Result and Decision

All eight pins equal the selected latest stable, non-yanked, target-compatible PyPI versions. No package is outdated and no upgrade implementation ET is proposed. `typing-extensions` remains conditional below Python 3.13. `rfc3339-validator` has no newer release but its 2021 release date is a maintenance-age observation, not an outdated or vulnerability conclusion.

## Boundaries and Residual Risk

Freshness is not a vulnerability scan, license review, compatibility proof, Windows-wheel check, transitive-closure proof, release-note review, or upgrade approval. PyPI metadata is time-bounded and was not cross-checked against another official project source. Any future pin, hash, wheelhouse, CI, compatibility, or runtime change requires a separate implementation ET and any applicable ADR/RCR review.

## Validation and Rollback

Run `.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider`, `.venv\Scripts\python.exe -m pip check`, and `git diff --check`. The expected regression baseline is 238 passed. This evidence/documentation-only commit is reversible by one `git revert` and does not restore or alter runtime, dependencies, wheelhouse, CI, or remote state.
