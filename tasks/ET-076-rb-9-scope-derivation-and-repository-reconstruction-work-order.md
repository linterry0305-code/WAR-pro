# ET-076 - RB-9 Scope Derivation and Repository Reconstruction (Work Order)

## 1. Identifier and status

| Field | Value |
|---|---|
| Status | **Proposed — not authorized for implementation execution, publication, or Release Blocker discharge; this Work Order's own governance/planning content is executed by its paired Execution Record** |
| Date | 2026-08-10 |
| Identifier | **ET-076** — `ls tasks/ET-076*` returned no hit before this file was created; unclaimed. Highest prior ET is `ET-075`. |
| Work type | **Architecture / Governance Planning Work — Software Architect, Technical Lead, Governance Reviewer, Requirements & Traceability Auditor, Release Readiness Reviewer, Git Integrity Reviewer, and Work Order Designer roles combined. Not Runtime Development, not Release Execution.** |
| Baseline at authoring | Root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `8ce94e8fdae88440531eba6f01876de7ae5145c1` ("docs(ir-125): organization-independently review gov-027 rb-12 pre-root fatal error surface governance disposition"); parent `3a840c71513b4265bc47ea9ca65ecd80b4c406bc` (GOV-027); `origin/main` `e8e906ec94ffb15f0606f0400c67a2b3685e8c35` (`v0.2.0^{}`); ahead 83 / behind 0; `git status --short` = `?? wheelhouse/` only; local tags `v0.1.0`/`v0.2.0` (no `v0.3.0`); remote tags `v0.1.0`/`v0.2.0` only (no `v0.3.0`) |
| Trigger | Chat instruction: fresh-reconstruct RB-9's controlling definition, authority, dependencies, and execution boundary, and derive the next legitimate Work Order. Explicitly **not** a publication or Release cycle. |
| Precedent | **ET-060** (Desktop MVP Scope Derivation and Repository Reconstruction) — the sole prior planning-only, scope-derivation-and-repository-reconstruction ET in this Repository. This Work Order adopts ET-060's own structure (Phase A re-verification, an 8-part Scope proposal, the same Authorization boundary shape) rather than the RB-disposition shape of a GOV cycle or the checklist-instantiation shape of an RR cycle, because this cycle's own deliverable is a **scope proposal for a future document**, not a disposition of existing evidence (GOV's shape) and not a v0.3.0-specific checklist instantiation (RR's shape). |

## 2. Objective

Re-derive, from the Repository alone (no reliance on the initiating chat instruction's own restated SHAs, IDs, or conclusions, treated as navigation hints only), RB-9's true origin, controlling wording, current disposition, and dependency relationships; confirm RB-12's closure loop requires no further action this cycle; reconstruct the current state of all twelve Release Blockers; and determine the next real governance/engineering scope for RB-9. Produce a bounded scope proposal suitable for a future Work Order. **Author no implementation, no publication action, no Release Blocker discharge, no Requirements Catalog or Traceability Matrix edit, and no RR-002 edit.**

## 3. Authorization boundary

Confined to: reading the Repository (all files, read-only); running the existing test suite read-only as a sanity check; running read-only `git` commands; authoring this Work Order, its Execution Record, and a session-level IR (IR-126). **Forbidden**: `desktop_app/**`, `war_pro/**`, `decision/**`, `committee/**`, `tests/**`, `adr/**`, `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, `spec/governance/release-readiness-checklist.md`, `pyproject.toml`, `wheelhouse/**`, `tasks/RR-002-*`, any other pre-existing committed ET/GOV/IR/RR/ADR/RCR document, any `RR-003`/`GOV-028` artifact, checksum publication, code signing, release notes/declaration publication, `git push`, `git tag`, GitHub Release, artifact upload, or distribution.

## 4. Required Phase A re-verification (independent, not copied from the chat instruction)

| # | Item | Requirement |
|---|---|---|
| A-1 | Repository Baseline | Re-read HEAD, parent, branch, working tree, tags, `origin/main`, ahead/behind directly via `git` — not accepted from the initiating instruction's own table |
| A-2 | IR-125 / GOV-027 / RB-12 closure-loop verification | Independently confirm IR-125 exists, is organization-independent, reviewed GOV-027 at the correct commit, and reached Approved with Observation with no Blocking or Major finding, such that no further RB-12 closure GOV is warranted this cycle |
| A-3 | RB-9 origin and lineage | Locate RB-9's first-defining document, its literal wording, and every subsequent ET/GOV/IR/RR document affecting its disposition; identify the current controlling document |
| A-4 | Full RB-1..RB-12 reconstruction | Independently re-derive each Release Blocker's current status and controlling authority document, not copied from the chat instruction's own list |
| A-5 | REQ-12214 / RB-4 / RB-10 reconstruction | Independently re-read the Requirements Catalog and Traceability Matrix current text, and the ET-070/ET-073/ET-074 lineage, for REQ-12214's controlling status and its relationship to RB-4 and RB-10 |
| A-6 | RR-002 boundary | Independently confirm RR-002's sealed status, its own stated non-authorizations, and whether any later document supersedes or reopens it |
| A-7 | Artifact authority chain | Independently confirm which release-candidate build (ET-069 vs. ET-073) and which checksum record (ET-070 vs. ET-074) is the current authoritative basis, and whether any production-code commit has landed since |
| A-8 | Document ID collision check | Confirm `ET-076`, and the IDs of any recommended successor document, are unclaimed |

## 5. Deliverables

- This Work Order.
- The ET-076 Execution Record (Phase A findings, RB-9 dependency graph, Scope proposal in the 8-part structure below).
- IR-126 (session-level review of this Work Order and its Execution Record — **not** organization-independent; this session authored both).
- A final chat-facing Completion Report in the structure requested by the initiating instruction, with no full Work Order/Execution Record/command dump reproduced in that report.

## 6. ET-076 Scope must address, at minimum

1. Scope
2. Authority / Governing documents
3. Affected Components (documents, not code)
4. Dependencies
5. Acceptance Criteria
6. Out of Scope
7. Risk
8. Suggested Successor document

## 7. Definition of Done

1. Phase A items A-1..A-8 all independently re-verified against the Repository, not against the initiating chat instruction's own prose.
2. `git diff --name-only -- desktop_app war_pro decision committee tests adr spec/04-requirements-catalog.md spec/governance/traceability-matrix.md spec/governance/release-readiness-checklist.md pyproject.toml tasks/RR-002-v0.3.0-release-readiness-review.md tasks/RR-002-v0.3.0-release-readiness-review-work-order.md` confirmed empty after this Work Order's execution.
3. No `RR-003`, `GOV-028`, or any other successor artifact created this cycle.
4. Full regression suite run read-only as a sanity check only (not new evidence, not a modification).
5. Execution Record discloses any divergence between this session's derived RB-9 state and the initiating chat instruction's own restated state, with a stated reason if divergence exists.
6. IR-126 authored, stating its own independence level truthfully (session-level — same session, same agent instance authored ET-076 itself), and explicitly recommending a future organization-independent review of ET-076 in a new session.
7. No Release Blocker discharged, narrowed, or reinterpreted; no Requirement status changed; no publication, push, tag, or GitHub Release action taken or implied.
8. One commit covering exactly: this Work Order, the Execution Record, and IR-126. No push, no tag, no Release, no `RR-003`, no `GOV-028`.

## Traceability

ET-076 (this Work Order); trigger: initiating chat instruction (RB-9 fresh reconstruction and Scope Derivation); GOV-027 (RB-12 disposition, Discharged with Qualification); IR-125 (organization-independent review of GOV-027, Approved with Observation); IR-058 §23 (RB-9 origin); GOV-021 (RB-9 operative Standing reasoning); RR-002 (sealed, Not Ready); ET-060 — the precedent scope-derivation-and-repository-reconstruction ET pattern this follows; `RR-003` / `GOV-028` (**not authorized, not scoped beyond this document's own recommendation, not created**).
