# Release Readiness Checklist

| Criterion | Evidence | Current status |
|---|---|---|
| Regression baseline passes | ET-037 current `.venv` run | Pass - 238 passed |
| Installed requirements are internally consistent | ET-037 current `pip check` | Pass |
| Diff hygiene passes | ET-037 current `git diff --check` | Pass |
| Exact/hash-pinned dependency closure is governed | ADR-0008; `requirements-et026.txt` | Pass |
| Wheelhouse policy is explicit | ET-030 / IR-025 | Pass |
| Offline security strategy and assets are governed | ET-031 / ET-033 | Pass, bounded |
| Offline security evidence is fully machine-parseable | ET-034 evidence; ET-038 validation summary | Pass - 6/6 artifacts parse and pass required field checks |
| Dependency freshness is assessed | ET-036 evidence | Pass, time-bounded; 0 outdated |
| Remote release synchronization is verifiable | Git remote/upstream | Not applicable to repository-code readiness; unavailable for push/publication operations |

## Gate rule

The release-governance declaration requires every blocking criterion to pass. ET-038 independently verified that all six ET-034 evidence artifacts parse and satisfy their required field checks, so the declaration is approved. Remote configuration is not a condition of code/governance readiness, but it is required before a remote push, tag, or publication can be performed or verified.
