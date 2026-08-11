# ET-078 — Release Sequencing Reconstruction (Work Order)

| Field | Value |
|---|---|
| Status | Authorized — governance planning only |
| Date | 2026-08-11 |
| Identifier | ET-078; confirmed unclaimed before authoring |
| Trigger | User authorization following the organization-independent approval of IR-131 / ET-077 |
| Baseline | `main` at `2e30f576a7a0fa91ae84ca11c286a4af2664be4b`; `origin/main` `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; 89 ahead / 0 behind; `wheelhouse/` is the sole pre-existing untracked content |

## Objective

Reconstruct the next legitimate v0.3.0 release-governance sequence after ET-077's independently validated fresh regression evidence. Determine whether the next action is a new release-readiness re-evaluation, a publication-authorization governance step, a blocker disposition, or another existing controlling mechanism. Do not execute the recommended successor.

## Scope and boundaries

This Work Order may read repository, Git, release-governance, requirements, traceability, ET, IR, GOV, RR, artifact, and test-evidence records; author this Work Order, its Execution Record, and the paired session-level IR-132; and run read-only Git checks.

It must not change production code, tests, pytest configuration, requirements, Catalog, Matrix, ADRs, RCRs, RR-002, RR-003, blocker dispositions, or release documents. It must not create RR-004, a GOV-028 record, a release commit, tag, push, GitHub Release, publication, artifact, checksum publication, or an `Approved for Release` decision.

## Required reconstruction

1. Confirm ET-077 / IR-131 changes only the fresh regression evidence position and does not alter a blocker or requirement state.
2. Re-evaluate, as sequencing inputs only, RR-003's A–H/D12 reasons and distinguish those now resolved from those still unmet.
3. Reconstruct RB-4, RB-9, RB-10, RB-11, and REQ-12214's current controlling states and dependency direction.
4. Determine whether existing governance requires a separate disposition/GOV before another readiness review.
5. Identify the next unclaimed successor document ID without creating it.

## Acceptance criteria

- The recommended next step follows the Release Readiness Checklist and does not pre-judge its decision.
- Publication authorization is not recommended ahead of a supported release-gate result.
- Any Catalog/Matrix ET-073/ET-074 citation observation is classified accurately and not converted into an unnecessary GOV cycle.
- Every non-action above is preserved.

## Review and commit rule

IR-132 is session-level only because it is authored in the same session. Organization-independent review is deferred to a distinct future session. If completed, one local commit may contain only this Work Order, its Execution Record, and IR-132. No push or tag.

## Traceability

IR-131; ET-077; RR-003; IR-129; ET-076; IR-127; GOV-021; GOV-024 through GOV-027; `spec/governance/release-readiness-checklist.md`; ADR-0012 D12; RCR-007.
