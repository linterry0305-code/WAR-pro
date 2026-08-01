# ET-060 - Desktop MVP Scope Derivation and Repository Reconstruction (Work Order)

## 1. Identifier and status

| Field | Value |
|---|---|
| Status | **Proposed — not authorized for implementation execution; this Work Order's own governance/planning content is executed by its paired Execution Record** |
| Date | 2026-07-30 |
| Identifier | **ET-060** — `git grep`/`git ls-files "tasks/ET-060*"` returned no hit before this file was created; unclaimed. Distinct from the pre-existing `ET-053` reservation (DOC-004/GOV-001 Lifecycle-Status Reconciliation) per ADR-0012's own Non-goals disclosure |
| Work type | **Architecture / Governance Planning Work — Software Architect, Technical Lead, Architecture Reviewer, Governance Reviewer, Requirements & Traceability Auditor, and Work Order Designer roles combined. Not Runtime Development** |
| Baseline at authoring | Root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `e6f9325bd14269ffef24925d19ed15576d432206`; Parent `498131c5ccef7dc99bdd892068e3611363bba445`; `git status --short` = `?? wheelhouse/` only; ahead 19 of `origin/main` / behind 0; tags `v0.1.0`, `v0.2.0` (neither at HEAD) |
| Trigger | IR-066 §10 ("Desktop MVP Ready for ET-060 Planning: **YES**") — the one gate GOV-012's Execution Record §9 named (GOV-012's own organization-independent closure) is now discharged |
| Precedent | ET-045 (v0.2.0 Requirements and Architecture Planning) — a prior planning-only ET producing a plan document and no implementation |

## 2. Objective

Re-derive, from the Repository alone (no reliance on prior-session summaries or on IR-066's recommendation text), the true current state of the Windows Desktop MVP, and determine the next real Engineering Scope. Produce a bounded ET-060 Scope proposal suitable for a future ET-061 Work Order. **Author no implementation, no ET-061, and no modification to `desktop_app/`, `tests/`, `adr/`, the Requirements Catalog, or the Traceability Matrix.**

## 3. Authorization boundary

Confined to: reading the Repository (all files, read-only); running the existing test suite read-only as a sanity check; authoring this Work Order, its Execution Record, and IR-067. **Forbidden**: `desktop_app/**`, `tests/**`, `adr/**`, `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, `pyproject.toml`, `wheelhouse/**`, any `ET-061` artifact, and every pre-existing committed ET/IR/GOV/ADR document (all sealed, read-only inputs).

## 4. Required Phase A re-verification (independent, not copied)

| # | Item | Requirement |
|---|---|---|
| A-1 | Repository Baseline | Re-read HEAD, parent, branch, working tree, tags, `origin/main` directly via `git` — not accepted from IR-066's table |
| A-2 | Latest ET / IR / GOV consistency | Independently confirm the most recent ET (ET-059), IR (IR-066), and GOV (GOV-012) agree with each other and with HEAD |
| A-3 | GRG (Desktop MVP Governance Readiness Gate) | Independently re-check the gate IR-066 §8 recorded as `PASS` |
| A-4 | Accepted ADRs | Re-read all Accepted ADRs bearing on the Desktop MVP (ADR-0012 primarily; ADR-0008 for the dependency-closure boundary) and restate the Architecture Boundary in this session's own words |
| A-5 | Desktop Runtime actual completion | Re-derive, by reading `desktop_app/` source directly (not by trusting prose), exactly what exists and what does not |
| A-6 | Requirements Catalog | Re-read REQ-12201..12222's current text and independently classify Implemented / Partial / Not Implemented |
| A-7 | Traceability Matrix | Re-read the GOV-008 section and confirm Repository/Requirements/Tests/Reviews remain mutually consistent |

## 5. Deliverables

- This Work Order.
- The ET-060 Execution Record (Phase A findings, Scope proposal in the 8-part structure below).
- IR-067 (session-level review of this Work Order and its Execution Record).
- A final chat-facing summary in the exact 10-section structure requested by the initiating instruction, with no full Work Order/Execution Record/command dump reproduced in that summary.

## 6. ET-060 Scope must address, at minimum

1. Scope
2. Architecture Boundary
3. Affected Components
4. Requirements
5. Acceptance Criteria
6. Out of Scope
7. Risk
8. Suggested Successor ET

## 7. Definition of Done

1. Phase A items A-1..A-7 all independently re-verified against the Repository, not against any prior session or IR-066's prose.
2. `git diff --name-only -- desktop_app tests adr spec/04-requirements-catalog.md spec/governance/traceability-matrix.md pyproject.toml` confirmed empty after this Work Order's execution.
3. No `ET-061` artifact created.
4. Full regression suite run read-only as a sanity check only (not new evidence, not a modification).
5. Execution Record discloses any divergence between this session's derived scope and IR-066's/GOV-012's prior expectation, with a stated reason if divergence exists.
6. IR-067 authored, stating its own independence level truthfully (session-level, per the same-session-same-agent disclosure pattern established by IR-063/IR-059/IR-055/IR-065).
7. One commit covering exactly: this Work Order, the Execution Record, and IR-067. No push, no tag, no Release, no `ET-061`.

## Traceability

ET-060 (this Work Order); trigger: IR-066 §10; GOV-012 (**Closed**, IR-066); ET-059 (**Closed**, `64e95472`, IR-063, IR-064); ADR-0012 (Accepted); DOC-004 **v1.14.0**; `spec/governance/traceability-matrix.md` (GOV-001, GOV-008 section); ET-045 — the precedent planning-only-ET pattern this follows; ET-061 (**not authorized, not scoped beyond this document's own recommendation, not created**).
