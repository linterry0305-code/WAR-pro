# IR-139 — Organization-Independent Review of ET-082 Release-Preparation Planning

| Field | Value |
|---|---|
| Document ID | IR-139 |
| Reviews | ET-082 Work Order and Execution Record |
| Review type | **Organization-independent substantive review** |
| Date | 2026-08-12 |
| Decision | **Rejected — remediation required** |

## 1. Organization-Independence Gate

| Question | Answer |
|---|---|
| Did this reviewer author or participate in the ET-082 Work Order? | No. |
| Did this reviewer author or participate in the ET-082 Execution Record? | No. |
| Did this reviewer participate in ET-082 planning reasoning or its commit? | No. |
| Did this reviewer perform a prior substantive review of ET-082? | No. |
| Does this reviewer have authoring, execution, transcript, or private-reasoning continuity with the ET-082 session? | No. |
| Does this reviewer have continuity with candidate-build commit `C`, evidence-document commit `E`, or RB-4/RB-10 checksum-publication reasoning? | No; neither future commit nor those future actions exists. |
| Is any other authorship, execution, or continuity conflict known? | No. |

**Gate result: Passed.** This review was freshly reconstructed from committed repository objects and authoritative records. It does not rely on an ET-082 authoring/execution transcript as evidence.

## 2. Repository Baseline and Git Integrity

| Check | Observed value |
|---|---|
| Repository root / branch | `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill` / `main` |
| Reviewed commit / parent | `51d1cc7d76cc6f66d1e46e6a46682c84cb9adec4` / `2aa925bac486217a2f0d7c8b2704d3c90de0fa8b` |
| Commit subject | `docs(et-082): plan post-IR-137 v0.3.0 release preparation` |
| `origin/main` relation | 99 ahead / 0 behind (locally recorded remote-tracking state) |
| Worktrees | One, this repository on `main` |
| Tags | `v0.1.0`, `v0.2.0`; no `v0.3.0` tag |
| Pre-review worktree | No staged or tracked drift; `wheelhouse/` is the sole pre-existing untracked directory and was not touched. |
| Integrity | `git diff --check`, cached equivalent, and `git fsck --no-dangling --no-reflogs` clean. |

The reviewed commit is in `main` ancestry and adds exactly the ET-082 Work Order and Execution Record. It contains no product, test, ACL, version, package, artifact, checksum, scan, release note/declaration, blocker/requirement disposition, RR-005, tag, push, GitHub Release, publication, or release-authorization change. IR-138 was the highest existing IR identifier and IR-139 was unclaimed before this review.

## 3. Reviewed Authorities and Prior Records

This review freshly read ET-082, IR-138, ET-081/GOV-028, IR-137, ET-079/IR-136, RR-002 through RR-004, ADR-0012 D12, RCR-007, the Requirements Catalog, Traceability Matrix, release-readiness checklist, and relevant ET-069/IR-096/IR-097, ET-070/IR-098/IR-099, ET-073/ET-074, and ET-077/IR-131 evidence.

IR-138 correctly made ET-082 eligible only as a separate planning Work Order. RR-002 through RR-004 remain historical **Not Ready** snapshots. REQ-12214 is implemented at the engineering-evidence tier but release-unverified: its explicit published-checksum condition is unmet. RB-4, RB-9, RB-10, and RB-11 remain Standing. The ET-073/ET-074 Catalog/Matrix citation gap remains informational/non-blocking and must be re-disclosed, not recursively governed.

## 4. Version, Candidate Commit `C`, and Evidence Commit `E`

ET-082 correctly keeps the version bump, build, package, checksum generation, scan, formal documents, RR-005, tag, remote action, publication, and release authorization out of its own scope. Its proposed separation of an immutable artifact-affecting candidate-build commit `C` from a later evidence/document commit `E` is directionally sound:

`C` → exact built artifact bytes → filename/size/SHA-256 and validation evidence → `E` documents the immutable `C`-to-artifact binding → authorized tag/release only later.

The required rule that `E` must not modify product source, version metadata, build configuration, or any artifact-affecting input is also sound. A tag on `E` can unambiguously identify the documentation state while the documents identify the actual build source `C` and the artifact hash.

## 5. Substantive Defect: Impossible Self-Identification of `E`

ET-082 also requires the Release Declaration to state both `C` **and `E`**, while requiring that Declaration to be created in `E` and saying it is finalized only after the release-evidence commit identity is fixed. This is not implementable as written. Git assigns `E`'s final object ID only when `E` is created. A Declaration included in `E` cannot truthfully contain `E`'s final SHA before that commit exists; amending or creating a successor solely to insert that SHA changes the object ID again.

This is a material C/E binding ambiguity, not merely wording. The stated acceptance criterion requires an executable provenance model, but the model contains an unbounded self-reference. It must not be silently resolved during ET-083 execution.

**Required remediation:** define one non-self-referential binding design before ET-083 is authorized. The preferred design is: `E` contains the exact `C` SHA/tree, artifact filename/size/SHA-256, evidence identifiers, and intended tag name; the later authorized annotated tag points to `E`; the post-publication verification record then records `E`, the tag object/target, and the published asset hashes. The Declaration must not claim an `E` SHA from inside `E`. Alternatively, a distinct post-`E` attestation artifact may name `E`, but its authorization, location, and tag target must be explicit.

## 6. Artifact, Checksum, and D12 Evidence Review

ET-082 correctly treats ET-073/ET-074 and ET-070's draft as historical/local engineering evidence, not final v0.3.0 publication evidence. It correctly requires fresh final-artifact identity, SHA-256, package validation, applicable offline-security evidence, unsigned/SmartScreen disclosure, and no-auto-update disclosure. ADR-0012 D12 and RCR-007 require these release-facing facts; the existing standalone disclosure and unpublished draft cannot substitute for formal final Release Notes/Declaration.

The proposed sequencing—build first, establish final artifact hashes and evidence, then create final documents—is correct except for the self-identification defect in Section 5. Formal documents may name `C` and the immutable artifact facts; publication verification must be recorded after the externally visible action, not predeclared as already complete.

## 7. RB and REQ Dependency Analysis

| Item | Review conclusion |
|---|---|
| REQ-12214 | Its public-checksum component remains unmet. A local manifest or a planned upload is not publication evidence. |
| RB-4 | Correctly remains Standing until REQ-12214 has eligible publication-facing evidence. |
| RB-10 | Correctly remains Standing on REQ-12214; it is not a pre-build prerequisite and cannot be discharged by planning. |
| RB-9 | Correctly remains the aggregate RR-005/release-readiness gate, not an independently remediable item. |
| RB-11 | Correctly remains a separate authorization boundary. A positive readiness decision is not tag/push/publication authorization. |

ET-082 does not improperly discharge or promote any blocker or requirement. This portion is Approved as analysis only.

## 8. Checksum-Publication Circularity

ET-082 correctly identifies a genuine sequencing problem: REQ-12214/RB-4 require a published checksum, while the checklist requires all applicable evidence and no blocking item for `Approved for Release`, and separately requires explicit remote-action authority. This is a governance-design and authorization problem, not an evidentiary fact that local preparation may invent away.

The record correctly rejects local checksum evidence, draft wording, a tag, or intended upload as substitutes for publication. Its proposed two-stage/atomic-publication concept is a viable direction only if a future, explicit governance decision defines the exact authorized transaction and post-publication verification/disposition mechanism. ET-082 does not supply that decision, and may not do so implicitly.

No new GOV predecessor is required merely to remediate ET-082's planning defect. A new, separately authorized GOV/RCR/release-specific decision **is required before** any attempt to convert a positive readiness result into a transaction that publishes the checksum, tag, release assets, or other remote state. It is not authorized by ET-082, ET-083, RR-005, or this IR.

## 9. RR-005 and ET-083 Eligibility

RR-005 is properly described as append-only, organization-independently reviewed, and unable by itself to authorize a release. While published-checksum status is unmet, the controlling checklist requires RR-005 to be **Not Ready**; a qualified or conditional positive result cannot be invented to bypass that rule.

ET-083 is **not currently eligible**, because ET-082 is rejected and its mandatory candidate/evidence binding model is not executable. After an approved remediation of that model, ET-083 may be separately authorized for bounded local release preparation only: candidate `C`, build/package evidence, checksums, scan/security evidence, and formal documents. It must still exclude RR-005, blocker/REQ disposition, tag, push, GitHub Release, publication, and release authorization. The publication-circularity governance decision is a later predecessor to release authorization, not permission for ET-083 to decide it silently.

## 10. Authorization Leakage Review

No authorization leakage was found in ET-082's performed scope. It performed planning only and did not execute version bump, build, package, checksum, scan, formal Release Notes/Declaration, blocker disposition, RR-005, tag, push, GitHub Release, publication, or release authorization. The only material defect is the future execution model's impossible `E` self-reference.

## 11. Ranked Findings and Decision

| Rank | Finding | Disposition |
|---|---|---|
| F-1 | The required Release Declaration-in-`E` must state `E`'s own final SHA, an impossible Git self-reference that prevents a stable C/E provenance model. | **Major — remediation required.** |
| O-1 | ET-073/ET-074 Catalog/Matrix citation gap remains informational/non-blocking. | Re-disclose in the next applicable RR/GOV record; no recursive GOV cycle. |

**Final decision: Rejected — remediation required.** ET-082 correctly identifies most boundaries and the checksum-publication circularity, but its mandatory C/E implementation model cannot execute as written. No release readiness, authorization, or ET-083 eligibility follows from this decision.

## 12. Required Next Work Order

> **ET-082-R1 — Remediate v0.3.0 Candidate/Evidence Commit Binding Plan**

Its scope must be limited to correcting ET-082's planning documents and must define a non-self-referential C/E/tag/post-publication-attestation model. It must preserve the checksum-publication circularity finding and state that a distinct later governance authorization is required before any external publication transaction. It must not change product/test/ACL/version metadata, build/package, generate/publish a checksum, scan, create formal release documents, alter blockers/requirements, create RR-005, tag, push, create a GitHub Release, publish, or authorize release. It requires a subsequent organization-independent review before ET-083 can be considered.

## 13. Review Artifact and Validation

This IR is the sole review artifact. Review validation used fresh Git baseline, commit/parent/diff inspection, tags, worktree/status, `git diff --check`, cached equivalent, `git fsck --no-dangling --no-reflogs`, and the authority records named above. No test, build, package, checksum generation/publication, scan, Release Notes/Declaration creation, blocker/REQ disposition, RR-005, tag, push, GitHub Release, publication, or release authorization was performed.

## Traceability

ET-082; IR-138; ET-081; GOV-028; IR-137; ET-079; IR-136; RR-002; RR-003; RR-004; ADR-0012 D12; RCR-007 REQ-12214/12216/12217; `spec/04-requirements-catalog.md`; `spec/governance/traceability-matrix.md`; `spec/governance/release-readiness-checklist.md`; ET-069/IR-096/IR-097; ET-070/IR-098/IR-099; ET-073; ET-074; ET-077/IR-131.
