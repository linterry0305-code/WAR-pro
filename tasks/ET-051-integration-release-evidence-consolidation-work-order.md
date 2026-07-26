# ET-051 - Integration / Release Evidence Consolidation Work Order

| Field | Value |
|---|---|
| Status | Authorized |
| Date | 2026-07-26 |
| Version target | v0.2.0 |
| Authorization | User authorized "ET-051" for execution on 2026-07-26, scoped to Integration/Release evidence consolidation only. |
| Prerequisites | ET-049 Closed (IR-044 Approved); ET-050 Deferred (IR-045 Approved). |
| Baseline inspected | `HEAD`, `main`, `origin/main`, `v0.1.0^{}` all resolve to `434cf37c06c7f8652a28f9cda9fa30b99646c365`. |

## Formal scope per plan and governance record

`docs/war-pro-v0.2.0-requirements-and-architecture-plan.md`, Execution plan table:

> Integration / Release | ET-051 | Consolidate regression, compatibility, traceability, security/freshness evidence, and rollback evidence. | Release candidate review package. | Focused tests, full regression, `pip check`, schema checks, diff hygiene. | IR-044; depends on completed in-scope ETs.

Same document, "v0.2 release gate":

> Release readiness is met only when all approved in-scope requirements have GOV-001 traceability, each implementation ET has an approved IR, contracts/schemas have version and compatibility evidence, no frozen v1.0 contract changes exist, no network or unauthorized source access occurs, focused and full regression pass, `pip check` and `git diff --check` pass, dependency-security/freshness evidence meets ET-041 cadence or has an explicitly accepted risk, and rollback is documented and exercised as applicable.

ET-051's deliverable is a **Release candidate review package**: a consolidated evidence document. It is distinct from ET-052 ("Release readiness declaration/checklist... a v0.2 release recommendation only") and from `tasks/RR-001-v0.2.0-release-readiness-review.md` (the existing release-readiness gate instance, which this work order does not edit or supersede).

## Authorized scope

1. Re-verify the final status of ET-047, ET-047-A, ET-047-B, ET-048, ET-048-R1, ET-049, ET-050 directly from their execution records and IR decisions.
2. Re-verify ADR-0009/0010/0011 lifecycle status, RCR-004/005/006 decision status, and GOV-001 (`spec/governance/traceability-matrix.md`) consistency.
3. Re-run and consolidate: focused Runtime tests, full regression, `pip check`, `git diff --check`, JSON Schema Draft 2020-12 meta-schema validation, and cross-schema `$ref` resolution for the five KREP schemas.
4. Confirm reported test counts, versions, and file names match the actual current Repository state (not copied from prior records without verification).
5. Review dependency-security/freshness evidence currency against the ET-041 renewal cadence, and review rollback documentation/verifiability given the current uncommitted, additive-only working-tree state.
6. Append the ET-049 (IR-044) and ET-050 (IR-045) outcomes to the GOV-001 REQ-12101..12109 traceability row, since GOV-003 (`spec/governance/requirement-change-process.md`) step 6 requires GOV-001 to be kept current after a governance decision; this is a factual append of already-decided outcomes, not a new governance decision.
7. Produce the ET-051 Execution Record (the Release candidate review package) and submit it for an independent IR review.
8. State plainly whether ET-051 can be Closed and whether ET-052's preconditions are cleared.
9. If any inconsistency, gap, or broken governance-chain link is found, stop and report it rather than fabricating or backfilling evidence.

## Explicitly out of scope

- Any Contract, Schema, ADR, or Runtime change.
- Any new public API or feature.
- Editing `tasks/RR-001-v0.2.0-release-readiness-review.md` (that record's re-evaluation belongs to ET-052).
- Editing the original `docs/war-pro-v0.2.0-requirements-and-architecture-plan.md` planning document.
- Any release candidate commit, tag, GitHub Release, or fabricated release artifact.
- Starting ET-052.
- Commit, push, tag, or publication.

## Acceptance criteria

1. Every ET/IR/ADR/RCR status claim in the Execution Record is independently re-verified against the actual file content at review time, not copied from a prior summary.
2. All test counts, schema versions, and file references match a freshly executed check, with the exact commands and results recorded.
3. Any discrepancy found halts the consolidation and is reported, not silently reconciled or invented.
4. The GOV-001 update, if made, is a minimal, additive, factual append with no retroactive rewriting of prior decisions.
