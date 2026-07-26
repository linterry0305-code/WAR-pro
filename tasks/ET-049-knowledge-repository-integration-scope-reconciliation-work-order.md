# ET-049 - Knowledge Repository Integration Scope Reconciliation Work Order

| Field | Value |
|---|---|
| Status | Authorized |
| Date | 2026-07-26 |
| Version target | v0.2.0 |
| Authorization | User authorized "ET-049 (Integration)" for execution on 2026-07-26. |
| Prerequisites | ET-048 Closed (IR-043-R1 Approved); GOV-001 (`spec/governance/traceability-matrix.md`) REQ-12101..12109 row. |
| Baseline inspected | `HEAD`, `main`, `origin/main`, `v0.1.0^{}` all resolve to `434cf37c06c7f8652a28f9cda9fa30b99646c365`. |

## Purpose

`docs/war-pro-v0.2.0-requirements-and-architecture-plan.md` (V02-PLAN-001) names an "Integration" phase, ET-049, with the goal "Integrate existing validator and create repository receipt," non-goal "duplicate validation or modify Research/Presentation," and deliverables "Validation adapter, receipt, error matrix, tests."

Before writing any new code, this work order requires ET-049 to first determine, from the Repository's actual current state, whether that Integration deliverable is already satisfied. The planning document predates the ET-047-A / ET-047-B contract-amendment split and the ET-048 / ET-048-R1 implementation, so its phase boundaries may no longer match what was actually authorized and delivered.

## Authorized scope

1. Compare the ET-049 planning goal against the ET-048 Work Order's authorized scope, the ET-048 and ET-048-R1 execution records, IR-043 / IR-043-R1, and the GOV-001 REQ-12101..12109 traceability row.
2. Independently re-verify, by inspection and by re-running tests, whether `war_pro/knowledge/repository.py` already integrates `KnowledgeValidationPipeline` and already produces a repository receipt (hybrid and invalid-request) covering the Contract-defined result-code error matrix.
3. If the Integration deliverable is already fully satisfied, record that finding with evidence; do not create a duplicate validation adapter, a second receipt path, or any other new code, schema, or Contract change to manufacture distinct ET-049 output.
4. If a genuine, previously undelivered Integration gap is found, stop and report it rather than implementing it under this work order without further scoping.

## Explicitly out of scope

- Any Contract, Schema, or ADR change.
- Any new public API, CLI, or feature.
- `ResearchBuilder` / Research or Presentation integration (this remains an explicit non-goal per the v0.2.0 plan and per `docs/knowledge-repository-boundary-specification.md`).
- ET-050, ET-051, ET-052 work of any kind.
- Commit, push, tag, or publication.

## Acceptance criteria

1. The scope-reconciliation finding is supported by direct evidence: code inspection, re-run focused tests, re-run full regression, `pip check`, `git diff --check`.
2. If no code change is required, the execution record states that explicitly and shows no unauthorized diff was introduced.
3. The execution record states whether the ET-049 Integration deliverable is met and whether the preconditions for ET-051 are cleared, without starting ET-051 itself.
