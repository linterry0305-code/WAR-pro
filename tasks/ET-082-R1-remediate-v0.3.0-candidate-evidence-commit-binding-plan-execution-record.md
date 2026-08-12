# ET-082-R1 — Remediate v0.3.0 Candidate/Evidence Commit Binding Plan (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/ET-082-R1-remediate-v0.3.0-candidate-evidence-commit-binding-plan-work-order.md` |
| Date | 2026-08-12 |
| Result | **Completed — organization-independent review pending** |
| Scope result | Planning remediation only; no release-preparation or external action was executed |

## 1. Repository Baseline

Fresh reconstruction found repository root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`, branch `main`, HEAD `c23a6ab6e69f4b42a16c76a1dafc775be15db1ec`, parent `51d1cc7d76cc6f66d1e46e6a46682c84cb9adec4`, subject `docs(ir-139): independently review et-082 release planning`, and `origin/main` at 100 ahead / 0 behind. One worktree exists. Local and remote tags are `v0.1.0` and `v0.2.0`; no `v0.3.0` tag exists.

## 2. Git Integrity

No staged or unstaged tracked drift existed. `wheelhouse/` was the sole pre-existing untracked directory and was untouched. `git diff --check`, cached `git diff --check`, and document-ID search were clean; `ET-082-R1` and `ET-083` had no existing Work Order artifact before authoring. No product or release state changed.

## 3. IR-139 Finding Reconstruction

IR-139 is an organization-independent review of ET-082 and rejected it solely for F-1: ET-082 required a Release Declaration created in evidence commit `E` to state `E`'s own final SHA. It otherwise approved ET-082's separation of candidate build source, artifact evidence, later document commit, and the preservation of the published-checksum governance boundary.

## 4. ET-082 Defect Confirmed

**Confirmed.** A Git commit object's final SHA is calculated from its complete contents. A Declaration inside `E` cannot truthfully know `E`'s final SHA until `E` exists. Amending it to add the SHA produces a different SHA, causing an unbounded self-reference. The defect is material and must be corrected before ET-083 is considered.

## 5. Self-Reference Root Cause

The rejected model incorrectly assigned a post-creation identity (`E` SHA) to content that must exist before creation of `E`. It also blurred pre-publication documentation facts with post-tag and post-publication facts. Neither placeholder values nor iterative amendment is a valid provenance control.

## 6. Candidate Commit `C` Definition

`C` is the later immutable candidate-build source: the authorized v0.3.0 version and artifact-affecting inputs are committed once, then the build is run exactly from that SHA/tree. The build record must bind the artifact filename, size, SHA-256, toolchain/build command, package validation, and applicable scan evidence to `C`.

## 7. Artifact Binding Definition

The artifact is bound exclusively to `C` and its resulting bytes. Its filename, byte size, SHA-256, packaging validation, offline security/dependency evidence, and relevant test evidence must exist before `E` is prepared. `E` documents those immutable facts but never becomes the build source.

## 8. Evidence Commit `E` Definition

`E` is a later release-evidence/document commit that may contain formal Release Notes, Release Declaration, checksum manifest/evidence references, `C` SHA/tree, artifact facts, evidence identifiers, intended tag name, and provenance wording. It must not alter product source, version metadata, build configuration, or any artifact-affecting input.

## 9. Why `E` Does Not Self-Reference

The Declaration in `E` names only identities known before `E`: `C`, artifact facts, and evidence identifiers. It does not assert `E` SHA, an actual tag target, an actual publication, an uploaded checksum location, or GitHub Release identity. `E` becomes identifiable only after it is created, without requiring its contents to change.

## 10. Tag Target Strategy

Only a later authorized annotated tag points to `E` (`tag → E`). This makes the tag identify the formal documentation state while the documentation expressly identifies `C` as the source of the distributable bytes. No tag points to `C` unless a separate future governance decision explicitly changes this model.

## 11. Release Notes Model

Formal Notes are written after artifact evidence exists and before `E` is committed. They identify `C`, artifact filename/size/SHA-256, validation/scan evidence, intended tag, and required unsigned/SmartScreen/no-auto-update disclosures. They do not claim tag or publication completion.

## 12. Release Declaration Model

The Declaration follows the same availability rule: it declares `C` plus artifact/hash/evidence facts and the intended tag. It states that the later tagged release-document commit contains the documentation for bytes built from `C`; it does not contain its own `E` SHA or an assertion about an actual immutable tag target or publication.

## 13. Post-Publication Attestation Model

After separately authorized tag and publication actions, a separate post-publication verification/attestation record must capture actual `E` SHA, tag object and target, actual published asset names/sizes/hashes, published checksum location/identity, GitHub Release identity where used, and verifier results. ET-082-R1 creates neither that record nor any external fact.

## 14. Complete Provenance Chain

`source/version state → C → artifact bytes → artifact SHA-256 → scan/validation evidence → E → tag(E) → publication → post-publication attestation`.

Each edge is forward-only, immutable after creation, and independently verifiable. The artifact is never claimed to have been built from `E`.

## 15. Identity Availability Timeline

| Stage | Facts available | Facts deliberately unavailable |
|---|---|---|
| Before `C` | authorized source/version inputs | `C`, artifact, `E`, tag, publication identities |
| After `C` and build | `C` SHA/tree and artifact/evidence facts | `E`, actual tag and publication identities |
| During `E` authoring | `C` and artifact/evidence facts; intended tag | `E` SHA, actual tag target, publication facts |
| After tag/publication | actual `E`, tag, and publication identities | none of those facts are retro-inserted into `E` |

## 16. Circular Dependency Re-check

No C/E self-reference remains. The separate published-checksum/readiness/authorization cycle remains real and is not reframed as a C/E issue. This record supplies no conditional exception, atomic authorization, or publication equivalence.

## 17. Checksum Publication Circularity Status

**Unresolved governance/authorization issue.** Local checksum is not published checksum; upload-ready is not published; intended publication is not publication. A distinct later GOV/RCR/release-specific decision must explicitly authorize any transaction that can create the required external facts and define its post-publication verification.

## 18. RB-4 / RB-9 / RB-10 / RB-11 Status

All remain Standing. RB-4 and RB-10 cannot be disposed until REQ-12214 has eligible publication-facing evidence. RB-9 remains the aggregate release-readiness gate. RB-11 remains the distinct release-authorization boundary. No status is promoted or discharged here.

## 19. REQ-12214 Status

REQ-12214 remains **implemented (engineering-complete), release-unverified**. Its required published SHA-256 condition remains unmet. This planning remediation neither generates nor publishes a checksum.

## 20. RR-005 Implications

RR-005 remains a future append-only readiness review and must re-disclose the ET-073/ET-074 Catalog/Matrix observation. Until published-checksum evidence exists, the checklist requires `Not Ready`; a qualified positive readiness result cannot be invented. Positive readiness would still not authorize tag, push, publication, or release.

## 21. Files Changed

- `tasks/ET-082-R1-remediate-v0.3.0-candidate-evidence-commit-binding-plan-work-order.md`
- `tasks/ET-082-R1-remediate-v0.3.0-candidate-evidence-commit-binding-plan-execution-record.md`

No historical record was rewritten, and no product, test, ACL, version, packaging, governance registry, or release artifact was changed.

## 22. Validation Performed

Read-only validation covered repository root, branch, HEAD/parent/subject, remote relation, worktree, local and remote tags, status, staged/unstaged diff, `git diff --check`, document-ID collision, ET-082, IR-139, IR-138, ET-081, GOV-028, IR-137, ET-079, IR-136, RR-002 through RR-004, ADR-0012 D12, RCR-007, Catalog, Matrix, checklist, and relevant historical release evidence. No regression, build, package, checksum, scan, formal release document, tag, push, publication, or GitHub Release was performed.

## 23. Commit Details

The planned single local commit contains only the two files in Section 21 with subject:

`docs(et-082-r1): remediate release commit binding plan`

It is not pushed by this Work Order.

## 24. Final Remediation Decision

**Remediation model adopted for review:** build exactly from immutable `C`; record artifact facts before `E`; let `E` document `C` and artifact facts without naming itself; later tag `E`; record actual E/tag/publication facts only after external action in a separately authorized attestation.

## 25. Organization-Independent Review Status

`ET-082-R1 Completed — Organization-Independent Review Pending`. This session makes no organization-independence claim. A fresh independent review must confirm the model and boundaries before ET-083 is considered.

## 26. ET-083 Eligibility

ET-083 becomes eligible only after the required organization-independent approval of ET-082-R1. If later authorized, it remains bounded to local candidate preparation: `C`, build/package/checksum/security evidence, and formal documents. It must exclude RR-005, requirement/blocker disposition, tag, push, GitHub Release, publication, post-publication attestation, and release authorization.

## 27. Exact Recommended Next Work Order

> **IR-140 — Organization-Independent Review of ET-082-R1 Candidate/Evidence Commit Binding Remediation**

If approved, the next execution Work Order is:

> **ET-083 — v0.3.0 Release-Preparation Execution: Candidate Commit, Artifact Evidence, and Formal Release Documents**

ET-083 must not silently resolve the published-checksum circularity. Any later external publication transaction requires its own explicit governance/authorization predecessor.

## Traceability

ET-082; IR-139; IR-138; ET-081; GOV-028; IR-137; ET-079; IR-136; RR-002; RR-003; RR-004; ADR-0012 D12; RCR-007; `spec/04-requirements-catalog.md`; `spec/governance/traceability-matrix.md`; `spec/governance/release-readiness-checklist.md`; ET-069; ET-070; ET-073; ET-074.
