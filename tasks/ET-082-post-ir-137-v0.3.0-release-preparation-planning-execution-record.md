# ET-082 — Post-IR-137 v0.3.0 Release-Preparation Planning (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/ET-082-post-ir-137-v0.3.0-release-preparation-planning-work-order.md` |
| Date | 2026-08-12 |
| Result | **Completed — organization-independent review pending** |
| Scope result | Planning only; no release-preparation action was executed |

## 1. Repository baseline and Git integrity

Fresh reconstruction found repository root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`, branch `main`, HEAD `2aa925bac486217a2f0d7c8b2704d3c90de0fa8b`, parent `f87416cab4b7c4df68dfefdbd39c7f604c6d8245`, subject `docs(ir-138): independently review et-081 reconciliation`, and `origin/main` at 0 behind / 98 ahead. One worktree exists. Tags are `v0.1.0` and `v0.2.0`; no `v0.3.0` tag exists. No staged or unstaged tracked drift was present; `wheelhouse/` was the sole pre-existing untracked directory and was untouched. `git diff --check`, cached `git diff --check`, and `git fsck --no-dangling --no-reflogs` were clean. ET-082 and RR-005 were unclaimed before authoring.

## 2. Recent-governance and eligibility reconstruction

ET-079/IR-136 established a planning successor after RR-004. ET-080's claimed cleanup reproducibility was rejected by IR-137: its two independent external-`--basetemp` runs completed 565 passed, 7 skipped, 2 warnings. ET-081/GOV-028 correctly retained ET-080 as historical fact while making IR-137's result controlling active evidence. IR-138 then decided **Approved with Observation** and explicitly states that ET-082 is eligible as the next separate, planning-only Work Order.

IR-138 Observation O-1 is the uncured ET-073/ET-074 Catalog/Matrix citation gap. It is informational and non-blocking, must be re-disclosed in a later applicable RR/GOV record, and must not trigger recursive GOV. It is a planning input for RR-005 traceability, not a release-preparation prerequisite or a blocker.

## 3. Release context and current version

ADR-0012 D12 requires a binary checksum publication, offline-scan evidence, signed-versus-unsigned disclosure, and a no-auto-update claim before a v0.3.0 tag/Release. RCR-007 requires the binary/zip to be accompanied by a **published** SHA-256 checksum (REQ-12214), an offline security/dependency review (REQ-12216), and Release Notes/Declaration disclosure of unsigned status and SmartScreen warning (REQ-12217).

`pyproject.toml` currently declares `version = "0.2.0"`. No formal v0.3.0 Release Notes or Release Declaration exists; the standalone unsigned/SmartScreen disclosure is source material only. The ET-070 Release Notes file is explicitly a draft and is bound to ET-069's superseded bytes, so it cannot be republished as final material.

ET-073's staged zip and onedir artifact remain present at its recorded external staging root. ET-074's formal manifest and matching hashes describe those bytes, but both records expressly remain local engineering evidence, not a published checksum or a final release package. They are historical evidence and do not avoid a fresh final-artifact evidence cycle.

## 4. Candidate version and commit strategy

The version bump belongs in the future **release-preparation execution**, before any release build. It should be included in a single immutable **candidate-build commit** (`C`), alongside only artifact-affecting version/release-preparation inputs. The future build must use exactly `C`; its execution record must capture `C`'s full SHA, tree identity, version, build command/toolchain, artifact name, size, and artifact SHA-256.

After build and verification, a separate immutable **release-evidence commit** (`E`) may add only formal Release Notes, Release Declaration, checksum manifest/evidence references, and the explicit statement that the distributed bytes were built from `C`. It must not modify any artifact-affecting file, version metadata, build configuration, or product source. `E` is the proposed final release-document commit and, if future governance authorizes a tag, the tag should point to `E`, not ambiguously to `C`.

The required binding is therefore: `C` → v0.3.0 build → named artifact bytes → SHA-256 manifest → scan/validation evidence → `E` documents that name `C` and the exact hashes → approved tag on `E` → GitHub Release that uploads the exact named artifact and exact manifest. The Release Declaration must state both `C` (build source) and `E` (release-document/tag target). The GitHub Release must link both commits and upload only the artifact/manifest whose hashes match `E`. A post-publication verifier must compare uploaded asset names and hashes with `E` before recording publication verification.

This deliberately distinguishes preparation, candidate-build, and final release-document commits. It avoids provenance ambiguity without changing the artifact after it is hashed.

## 5. Formal documents and D12 evidence plan

Formal Release Notes are drafted from verified facts but finalized only after final-artifact hash and validation evidence exist. The Release Declaration is finalized last, after the same evidence and the release-evidence commit identity are fixed. Both must cite immutable commit IDs, artifact filename/size/hash, test/package-validation evidence, and the unsigned/SmartScreen/no-auto-update wording. Neither existing draft nor standalone disclosure is a formal publication artifact.

| Evidence | Future timing | Required release-facing use |
|---|---|---|
| Candidate version, source commit/tree, build toolchain, artifact inventory | Build time | Declaration; RR-005 |
| Artifact SHA-256 and checksum manifest | Post-build, before documents | Notes, Declaration, release asset set, RR-005 |
| Package validation and current regression evidence | Before RR-005 | Declaration and RR-005; only valid evidence may be cited |
| Offline security/dependency evidence | Reassess against final-artifact policy before RR-005 | Declaration and RR-005; any final-artifact freshness gap must be explicit |
| Unsigned/SmartScreen and no-auto-update disclosure | Final documents before publication | Notes, Declaration, GitHub Release body |
| Upload/asset/hash availability | Publication execution and post-publication verification | GitHub Release and later publication-verification record |

Existing ET-073/ET-074 artifact, checksum, validation, and ET-066-R1 security/SBOM evidence are historical/local engineering inputs only. The future execution must determine and document whether each is still applicable to `C` and the final bytes; it must freshly generate every artifact-bound identity/checksum/package evidence that does not bind to those bytes. No such generation occurred here.

## 6. RB and requirement dependency position

| Item | Current state | Direction and future eligibility |
|---|---|---|
| REQ-12214 | implemented (engineering-complete), release-unverified | Requires an exact final artifact plus publicly available checksum evidence; a local manifest is insufficient. |
| RB-4 | Standing | Cannot be considered for disposition until REQ-12214's publication-facing condition is evidenced. |
| RB-10 | Standing; REQ-12214 sole constituent | Cannot be considered until RB-4/REQ-12214 evidence is eligible; it is not a pre-build prerequisite. |
| RB-9 | Standing aggregate gate | Re-evaluate only in RR-005, after all candidate evidence and all other applicable inputs are assembled; it is not separately remediable. |
| RB-11 | Standing | A positive RR-005 is an eligibility input only. Explicit release authorization must follow it; it cannot be discharged beforehand. |

No current blocker requires a disposition before a candidate build. RB-4, RB-10, and REQ-12214 need publication-facing evidence, so their formal disposition cannot be inferred from preparation-only artifacts. RB-11 is intentionally last.

## 7. Circular-dependency finding and breaking boundary

There is a real governance circularity: REQ-12214/RB-4 require a **published** checksum, while the checklist requires no remaining blocker for `Approved for Release`, and the checklist separately requires explicit push/publication authority before remote action. Existing authorities do not define a pre-publication equivalent of “published,” nor an exception allowing a positive gate to assume later publication.

ET-082 must not invent that exception. The lawful break is procedural, not evidentiary: complete immutable local candidate and release-evidence records first; obtain a separately authorized governance decision that explicitly defines whether an atomic, conditional publication transaction is permitted and exactly which actions it authorizes; then use a post-publication verification/disposition record to establish the public fact. Until such authority exists, RR-005 may assess readiness but must return `Not Ready` if published-checksum status is still unmet. A draft, local file, tag, or intended upload cannot stand in for publication.

## 8. Proposed release-preparation sequence

1. Separate authorization for bounded release-preparation execution.
2. Create candidate-build commit `C`: version bump to v0.3.0 and any authorized artifact-affecting inputs; verify its identity and clean worktree.
3. Build exactly from `C`, without post-build mutation; capture artifact inventory, provenance, package validation, and fresh artifact hashes.
4. Produce/revalidate applicable final-artifact security and offline-scan evidence; stop if policy freshness or scope cannot be supported.
5. Create release-evidence commit `E`: formal Notes, Declaration, checksum manifest, and exact `C`/artifact/hash links only; verify `E` changes no build inputs.
6. Re-disclose the ET-073/ET-074 citation observation and assemble an append-only RR-005 evidence package.
7. Conduct RR-005 and then an organization-independent review. Its result is evidence-led and may be `Not Ready`.
8. If published-checksum status remains the only gating circularity, obtain the distinct governance decision described in Section 7; do not tag, push, or publish without it.
9. Only under explicit release authorization, tag `E`, push, create the GitHub Release, upload the exact artifact and checksum manifest, and publish the defined disclosures as the authorized transaction.
10. Create a separate post-publication verification/disposition record; verify tag, branch, release body, uploaded filenames, and hashes before any RB/REQ disposition is considered.

## 9. RR-005 evidence package and authorization boundary

RR-005 must be append-only and include: candidate version; `C` and `E` identities; artifact filename/size/hash; checksum-manifest identity; current test and package-validation evidence; final-artifact security/offline evidence or qualified boundary; unsigned/SmartScreen/no-auto-update text; Notes and Declaration state; RB-4/RB-10 and REQ-12214 eligibility; RB-9 aggregate result; RB-11 authorization eligibility; and re-disclosure of O-1. It must be reviewed organization-independently. A positive RR-005 does not itself authorize tag, push, upload, checksum publication, GitHub Release, or other externally visible action.

`release-ready` is the possible conclusion of a supported RR-005 plus its independent review. `release` requires a separate explicit authorization artifact that names the exact `E`, tag, remote actions, assets, checksum manifest, and publication text. The authorization should distinguish reversible local preparation from irreversible/external actions; no destructive or externally visible phase is authorized by this record.

## 10. Validation, files, and final decision

Read-only validation performed: current Git baseline, tags, worktree, tracked-diff checks, `git fsck`, document-ID search, `pyproject.toml`, ADR-0012, RCR-007, checklist, Catalog/Matrix, ET-069/070/073/074 evidence, ET-079 through ET-081, IR-136 through IR-138, GOV-028, and RR-002 through RR-004. No test, build, package, scan, checksum generation, or remote action was run.

Files changed by ET-082 are this Work Order and this Execution Record only. No release state changed.

```
ET-082 Completed — Organization-Independent Review Pending
```

## 11. Exact recommended next Work Order after ET-082 approval

> **ET-083 — v0.3.0 Release-Preparation Execution: Candidate Commit, Artifact Evidence, and Formal Release Documents**

Its authorization must be bounded to Steps 2–6 above. It must not tag, push, publish, create a GitHub Release, discharge a blocker, promote REQ-12214, create RR-005, or grant release authorization. It must preserve the Section 7 circularity finding for later governance handling.

## Traceability

IR-138; ET-081; GOV-028; IR-137; ET-080; IR-136; ET-079; RR-002; RR-003; RR-004; ADR-0012 D12; RCR-007; `spec/governance/release-readiness-checklist.md`; `spec/04-requirements-catalog.md`; `spec/governance/traceability-matrix.md`; `pyproject.toml`; `evidence/et-073/`; `evidence/et-074/`; `evidence/et-070/release-notes-draft.md`; `docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md`.
