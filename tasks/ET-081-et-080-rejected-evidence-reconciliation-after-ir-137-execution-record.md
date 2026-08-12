# ET-081 — ET-080 Rejected-Evidence Reconciliation After IR-137 (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/ET-081-et-080-rejected-evidence-reconciliation-after-ir-137-work-order.md` |
| Date | 2026-08-12 |
| Result | Complete — append-only reconciliation recorded; organization-independent review pending |
| Baseline | `main` at `2d07de4e12b9e0058a1e155b6e90ef21aa7ad886` (`docs(ir-137): independently review et-080 validation`), parent `58397d68029b8c77d2447fd44c5fded953ff78a2`. |

## 1. Fresh Repository and Git Reconstruction

The Repository root is `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch is `main`. `origin/main` resolves to `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; the baseline is 96 ahead and 0 behind. One worktree exists, on `main`. Local and remote tags are `v0.1.0` and `v0.2.0` only. Before this Work Order's files, there was no staged or unstaged tracked drift; `wheelhouse/` was the sole pre-existing untracked directory. `git diff --check`, its cached equivalent, and `git fsck --no-dangling --no-reflogs` were clean.

The highest available ET identifier was ET-080; ET-081 was unused. The highest GOV identifier was GOV-027; GOV-028 was unused. No collision was found.

## 2. Evidence Reconstructed

- ET-077 and IR-131 remain organization-independently validated evidence of a complete, unfiltered root suite using repository-external `--basetemp`: 572 collected, 565 passed, 7 skipped, 2 warnings, exit 0. IR-131 found no hidden exclusion and no product defect.
- RR-002, RR-003, and RR-004 are separate historical `Not Ready` snapshots. They are not amended by this cycle.
- ET-080 recorded two session-finalization `PermissionError: [WinError 5]` observations and claimed no fresh full-suite PASS. Its narrow commit is historical and remains in `main` ancestry.
- IR-137 is an organization-independent review of ET-080 with Decision `Rejected`. It independently ran the unfiltered suite twice on newly created, repository-external bases. Each run reported 565 passed, 7 skipped, 2 warnings, and exit 0; bases were probed and then removed normally. No PermissionError, WinError 5, assertion failure, test error, collection error, or product defect was observed.

## 3. Reconciliation Decision

ET-080 remains a historical executed record. Its factual statement that its own two attempts ended in cleanup errors is not erased. However, its central evidentiary claim — that a cleanup failure was reproducible and that no fresh PASS existed — is rejected by IR-137 and shall not be used as active evidence of a reproducible environment problem, a regression failure, or a reason for product, test, or ACL remediation.

IR-137 is the controlling independent classification for the ET-080 evidence relationship. It closes the temporary-directory reproducibility concern within the controlled scope evaluated: a repository-external `--basetemp`, create/read/write/remove probe, unfiltered root suite, and post-run cleanup. This does not guarantee every future Windows environment, but no current evidence supports another diagnostic or remediation cycle. A new controlled validation would require a separately authorized, materially new trigger; it is not a release-preparation predecessor.

## 4. Sequencing and Historical Boundaries

ET-079/IR-136 Phase 1 is **satisfied by new independent evidence and superseded only in its former prerequisite rationale**. Its remaining governance sequence is preserved: separately authorized release-preparation planning; a new append-only readiness re-evaluation; then only after a supported positive Gate Decision, separately authorized release-authorization governance.

No remediation Work Order is required for ET-080. This append-only reconciliation is the required supersession relationship. It does not discharge RB-4, RB-9, RB-10, or RB-11; promote REQ-12214; alter any RR; or make a readiness decision.

RB-4 remains tied to REQ-12214's published-checksum condition; RB-10 remains standing on REQ-12214; RB-11 remains the explicit authorization/publication boundary; RB-9 remains the aggregate gate to be re-evaluated only in a future readiness record. `pyproject.toml` remains version `0.2.0`; version, formal v0.3.0 Release Notes/Declaration, target-commit/package/artifact binding, and D12's published checksum, unsigned/SmartScreen, and no-auto-update release-facing content are planning matters, not ET-081 actions.

The ET-073/ET-074 Catalog/Matrix citation observation remains informational and non-blocking. It is to be re-disclosed in a later applicable readiness or governance record; it does not require recursive GOV.

## 5. Non-Actions and Findings

No product defect, test defect, ACL-remediation obligation, new blocker, or new product/test evidence was found. No product, test, ACL, packaging, version, Release Notes, Release Declaration, artifact, checksum, requirement, blocker, RR, Catalog, Matrix, ADR, RCR, tag, push, GitHub Release, publication, or release authorization was modified or performed.

## 6. Next Work Boundary

The exact recommended successor is:

> **ET-082 — Post-IR-137 v0.3.0 Release-Preparation Planning**

Its scope is planning only: define the candidate-version and release-commit/artifact/checksum binding model; plan formal Release Notes and Release Declaration; plan D12 publication-facing content and lawful evidence path; identify the later append-only readiness-review evidence package and its organization-independent review. It must not execute release preparation, build, change version metadata, create release documents, discharge blockers, promote REQ-12214, create RR-005, or authorize/publish a release.

## Traceability

ET-077 / IR-131; ET-079 / IR-136; ET-080 / IR-137; RR-002 / RR-003 / RR-004; ADR-0012 D12; RCR-007 REQ-12214; `spec/governance/release-readiness-checklist.md`; `spec/04-requirements-catalog.md`; `spec/governance/traceability-matrix.md`; `evidence/et-073/`; `evidence/et-074/`.
