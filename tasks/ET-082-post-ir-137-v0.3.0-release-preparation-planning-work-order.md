# ET-082 — Post-IR-137 v0.3.0 Release-Preparation Planning (Work Order)

| Field | Value |
|---|---|
| Document ID | ET-082 |
| Status | Authorized — planning only |
| Date | 2026-08-12 |
| Authorization | User-provided ET-082 Work Order; eligibility independently confirmed by IR-138 |
| Baseline | `main` at `2aa925bac486217a2f0d7c8b2704d3c90de0fa8b`; `origin/main` 98 ahead / 0 behind; `wheelhouse/` is the sole pre-existing untracked directory |

## Objective

Define, without executing it, a lawful v0.3.0 release-preparation sequence: candidate-version and commit identity, artifact/checksum/document binding, D12 publication-facing evidence, readiness-review inputs, and the boundary between readiness and release authorization.

## Scope

- Reconstruct the current Repository and governing evidence, including ET-079 through ET-081, IR-136 through IR-138, GOV-028, RR-002 through RR-004, ADR-0012 D12, RCR-007, the Catalog, Matrix, checklist, and ET-069/070/073/074 evidence.
- Create this Work Order and its append-only Execution Record only.
- Recommend a later, separately authorized execution sequence and identify any governance ambiguity that execution must not silently resolve.

## Mandatory boundaries

This Work Order does **not** change product, tests, ACLs, `pyproject.toml`, version metadata, requirements, blockers, Catalog, Matrix, ADR, RCR, RR, release notes, release declaration, package, artifact, checksum, scan evidence, tag, remote, GitHub Release, publication, or release authorization. It does not build, package, scan, or run regression tests.

## Acceptance criteria

1. Verify IR-138's decision, observation, and ET-082 eligibility from the committed record.
2. Keep ET-073/ET-074 as historical local engineering evidence only; do not treat it as publication evidence for a final release candidate.
3. Specify an immutable candidate-build commit and a distinct evidence/document commit, with an explicit artifact-to-source binding, so a documentation commit cannot obscure artifact provenance.
4. State the D12 evidence locations and freshness requirements for a future final artifact.
5. State the RB-4/RB-9/RB-10/RB-11 and REQ-12214 dependency direction without changing their dispositions.
6. Identify the published-checksum/readiness/authorization circularity rather than inventing an unstated exception to the checklist.
7. Define the minimum RR-005 evidence package and require a later organization-independent review.

## Traceability

IR-138; ET-081; GOV-028; IR-137; ET-080; IR-136; ET-079; RR-002; RR-003; RR-004; ADR-0012 D12; RCR-007 REQ-12214/12216/12217; `spec/governance/release-readiness-checklist.md`; `spec/04-requirements-catalog.md`; `spec/governance/traceability-matrix.md`; ET-069; ET-070; ET-073; ET-074.
