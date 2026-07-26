# RCR-004 / ADR-0009 Decision Package — Knowledge Repository Boundaries

| Field | Value |
|---|---|
| Package ID | KREP-V02-DECISION-001 |
| Status | Ready for formal RCR / ADR review; no approval or implementation authorization |
| Date | 2026-07-24 |
| Scope | REQ-12103 selector and REQ-12105 receipt boundaries only |
| Artifacts | RCR-004 and ADR-0009 (Proposed) |
| Baseline | `HEAD`, `main`, `origin/main`, `v0.1.0^{}` = `434cf37c06c7f8652a28f9cda9fa30b99646c365` |

## Scope and evidence boundary

The working tree was inspected only with `git status --short --untracked-files=no`. This package reads only explicitly named governance, plan, contract, schema and validation documents. It neither reads, lists, modifies, hashes, nor infers `wheelhouse/`.

It is a decision proposal: REQ-12101..12109 remain unregistered and neither ET-047 nor ET-048 is started.

## Decision summary

| Issue | Recommendation | Reason |
|---|---|---|
| REQ-12103 | Exact ID with optional exact topic, manifest-bound source and single inclusive date; exactly one eligible match. | Reuses existing fields without ranking, priority, aliasing or lifecycle administration. |
| REQ-12105 | Hybrid receipt: snapshot resolution evidence and reference upstream immutable facts. | Supports offline audit without copying content or creating another authority. |

## Retained open items for ET-047 after authorization

1. Manifest/receipt JSON Schema IDs, canonical serialization, digest application and compatibility versioning.
2. Fixed-path normalization and explicit symlink policy.
3. Stable error-code namespace and schema-level sensitive-field controls.
4. Fixture corpus and focused tests.

## Candidate requirement follow-up

| Candidate | Result |
|---|---|
| REQ-12103 / REQ-12105 | Final candidate wording is in RCR-004, pending approval and registration. |
| REQ-12101, 12102, 12104, 12106, 12107, 12108, 12109 | No semantic adjustment. At registration add relevant cross-references to the approved matrix only. |

## Non-goals and constraints

- No network, database, API, UI, search, ranking, fallback, acquisition, mutation, generic repository or ResearchBuilder lookup responsibility.
- No second registry or validation truth source; manifest selects membership/binding only and ET-020 remains authoritative.
- No implicit latest-wins, priority, substitution, lifecycle override, partial success or silent repair.
- No product code, schema, runtime, API, dependency, test expectation, release artifact, DOC-004, GOV-001, ET-053, ET-047 or ET-048 change.

## Formal-review requests

1. Approve, reject or revise REQ-12103's selector/lifecycle rules.
2. Approve, reject or revise REQ-12105's hybrid receipt and ownership matrix.
3. Decide whether ADR-0009 becomes Accepted only during the subsequent GOV-003 baseline-update decision.
4. If approved, authorize document updates only; do not authorize implementation.

## Verification record

| Check | Result |
|---|---|
| Baseline alignment | Pass — all four references resolve to `434cf37c06c7f8652a28f9cda9fa30b99646c365`. |
| Branch/upstream | Pass — `main` tracks `origin/main`. |
| Worktree boundary | Pass — `git status --short --untracked-files=no` used. |
| REQ authority | Pass — REQ-12101..12109 remain absent from DOC-004/GOV-001. |
| ADR state | Pass — ADR-0009 remains Proposed. |
| Regression | Not run: Markdown decision records only; no executable change. |

## Recommended next Work Order

Submit **IR-040 — RCR-004 / ADR-0009 Knowledge Repository Decision Package Review**. If approved, open a separate GOV-003 baseline-update Work Order, then review it before starting ET-047. ET-048 remains blocked.

## Traceability

RCR-004; ADR-0009; ET-046 / IR-039; GOV-003; V02-PLAN-001; KREP-V02-DISCOVERY-001; KREP-V02-BOUNDARY-001.
