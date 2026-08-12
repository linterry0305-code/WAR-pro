# ET-082-R1 — Remediate v0.3.0 Candidate/Evidence Commit Binding Plan (Work Order)

| Field | Value |
|---|---|
| Document ID | ET-082-R1 |
| Status | Authorized — planning remediation only |
| Date | 2026-08-12 |
| Authority | User-provided ET-082-R1 Work Order; required by IR-139 F-1 |
| Remediates | ET-082 planning model only; it does not rewrite historical ET-082 records |
| Baseline | `main` at `c23a6ab6e69f4b42a16c76a1dafc775be15db1ec`; `origin/main` 100 ahead / 0 behind; `wheelhouse/` is the sole pre-existing untracked directory |

## Objective

Correct IR-139 F-1 by defining an executable, non-self-referential provenance model for the future candidate-build commit (`C`), artifact evidence, release-evidence/document commit (`E`), annotated tag, and post-publication attestation. This is an append-only remediation plan; it neither changes nor ratifies the rejected ET-082 model.

## Scope

- Freshly reconstruct the authoritative release-planning and governance records named in IR-139.
- Create this Work Order and its append-only Execution Record only.
- Define the binding and identity-availability rules that a later, separately authorized ET-083 must follow.
- State the required later organization-independent review and the exact next Work Order recommendation.

## Mandatory boundaries

This Work Order must not modify product, tests, ACLs, packaging code, version metadata, `pyproject.toml`, requirements, blockers, Catalog, Matrix, ADR, RCR, RR, release notes, release declaration, package, artifact, checksum, scan evidence, tag, remote, GitHub Release, publication, or release authorization. It must not build, package, test, scan, generate a checksum, tag, push, or publish.

## Binding model to be recorded

1. **Candidate commit `C`** is an immutable, versioned, artifact-affecting source commit. A later authorized build uses exactly `C`; its execution evidence records `C` SHA and tree, version, build inputs/toolchain, artifact filename, byte size, SHA-256, and validation/scan evidence identifiers.
2. **Artifact evidence** is derived from the bytes built from `C`. It is not derived from `E`, and `E` must never be presented as the artifact build source.
3. **Evidence commit `E`** is created only after the artifact facts exist. It contains formal Release Notes and Release Declaration that name `C`, artifact facts, evidence identifiers, intended tag name, and provenance wording. `E` may not modify product source, version metadata, build configuration, or another artifact-affecting input.
4. A Declaration stored in `E` must **not** state `E`'s own final SHA, tag object/target, publication identity, or any fact unavailable when `E` is created. It instead identifies `C` and the immutable artifact facts that already exist.
5. Only a later explicitly authorized annotated tag may point to `E` (`tag → E`). The tag makes the final `E` identity externally referable without changing `E`.
6. A separate post-publication verification/attestation record, created after tag and publication, records actual `E` SHA, tag object and target, actual GitHub Release identity, published asset identities, published checksum location/identity, and verification results. It is not part of ET-083 unless separately authorized.

## Release-document rules

Formal Release Notes and Release Declaration may state only facts available before `E` is made: `C` SHA/tree, artifact filename/size/SHA-256, evidence identifiers, intended tag, the unsigned/SmartScreen and no-auto-update disclosure, and the statement that the tagged release-document commit contains documentation for bytes built from `C`. They must not pre-assert tag creation, publication, or post-publication verification.

## Provenance and authorization rules

The complete future chain is:

`source/version state → C → artifact bytes → SHA-256 → validation/scan evidence → E → tag(E) → publication → post-publication attestation`.

Each arrow must be independently verifiable, point forward in time, and use an identity available at that step. The model introduces no placeholder SHA, amend loop, backward reference, or self-reference.

The published-checksum circularity remains unresolved: local checksum is not published checksum; upload-ready is not published; intended publication is not publication; and no conditional or atomic exception is implied. A distinct later GOV/RCR/release-specific authorization must define any external publication transaction before tag, push, upload, GitHub Release, or other publication occurs.

## Status preservation

RB-4, RB-9, RB-10, RB-11, and REQ-12214 remain unchanged. This remediation neither discharges a blocker nor promotes a requirement. RR-005 remains an append-only future readiness review; without eligible published-checksum evidence it must be `Not Ready`, and even a positive future readiness result would not authorize external release actions.

## Acceptance criteria

1. The C/artifact/E/tag/attestation roles are explicit and mutually non-overlapping.
2. No Release Notes or Declaration in `E` requires `E`'s own SHA or a later publication fact.
3. The tag target is explicitly `E`, not `C`, with the artifact still explicitly bound to `C`.
4. Actual E/tag/publication facts are assigned only to a separately authorized post-publication attestation.
5. ET-082, IR-139, RR-002 through RR-004, ADR-0012 D12, RCR-007, Catalog, Matrix, checklist, and RB/REQ status are preserved without alteration.
6. Only this Work Order and its Execution Record are changed; `git diff --check` is clean.
7. ET-083 is stated as eligible only after a later organization-independent approval of this remediation.

## Traceability

ET-082; IR-139; IR-138; ET-081; GOV-028; IR-137; ET-079; IR-136; RR-002; RR-003; RR-004; ADR-0012 D12; RCR-007 REQ-12214/12216/12217; `spec/04-requirements-catalog.md`; `spec/governance/traceability-matrix.md`; `spec/governance/release-readiness-checklist.md`; ET-069; ET-070; ET-073; ET-074.
