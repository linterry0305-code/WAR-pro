# ET-030 — Wheelhouse Asset Governance Decision

| Field | Value |
|---|---|
| Status | Closed — IR-025 approved |
| Work type | Governance clarification / repository hygiene |
| Evidence baseline | `58dcaf8` (`docs(et-029): refresh release readiness evidence`) |
| Review package | IR-025 |
| Scope | Documentation and evidence only |

## Objective

Determine the authoritative repository policy for the existing `wheelhouse/` directory without changing its contents, Git treatment, dependencies, or installation behaviour.

## Verified evidence

- `wheelhouse/` contains 12 Windows `win_amd64` wheel files, no source distributions, and no non-wheel files.
- Every current wheel SHA-256 matches both `requirements-et026.txt` and the byte-level ET-026 S2 record.
- The directory is untracked and intentionally not ignored. `git status --short --branch` reports only `?? wheelhouse/`.
- `docs/et-026-s2-manifest-and-wheelhouse-install-record.md` records the policy: keep the platform-specific wheels local and untracked; do not modify `.gitignore`, so the directory remains visible.
- The wheelhouse is used only by the documented offline-install command (`--no-index --find-links wheelhouse`). Runtime execution and the test suite do not reference it.
- The current approved `.venv` reproduced `238 passed in 0.78s`; `pip check` reported `No broken requirements found.`

## Decision

The existing ET-026 S2 policy is confirmed as the current repository policy:

1. `requirements-et026.txt` remains the version-controlled, hash-pinned reproducible-install specification.
2. `wheelhouse/` remains a local, untracked Windows offline-install artifact.
3. `.gitignore` remains unchanged so that the artifact is visible in Git status rather than silently hidden.
4. A wheelhouse for another interpreter, architecture, platform, dependency revision, or retention model requires a separate implementation work order and any required architecture decision.

This clarifies the ET-029 wording: its three listed possibilities were decision categories for review, not an assertion that ET-026 S2 had no current policy.

## Alternatives considered

| Alternative | Decision | Evidence-based reason |
|---|---|---|
| Track the wheelhouse in Git | Not selected | The files are platform-specific binary artifacts and reconstructible from the tracked hashes; ET-026 S2 records that tracking would add binary weight without improving auditability. |
| Ignore it in `.gitignore` | Not selected | ET-026 S2 deliberately preserves its visibility as the sole untracked entry. |
| Move it to external artifact storage | Deferred | No remote, artifact registry, release pipeline, or retention authority is configured. This work order cannot create one. |
| Retain current local/untracked/visible policy | Selected | It is the documented ET-026 S2 result, matches the current working tree, and preserves offline-install support without changing runtime or repository contents. |

## Scope verification

ET-030 changes only this work order, its completion report, IR-025, and the documentation-only traceability entry. It does not modify runtime code, schemas, tests, dependencies, wheelhouse files, CI, Git remote/upstream, or `.gitignore`.

## Follow-on trigger

Stop and open a separate implementation work order before any action that creates, rebuilds, deletes, moves, tracks, ignores, publishes, or otherwise changes `wheelhouse/` or its retention policy.
