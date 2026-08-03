# GOV-018 - Reconcile RB-10 Requirement Membership and REQ-12215 Status Consistency (Work Order)

| Field | Value |
|---|---|
| Baseline | HEAD `fb15248d37655908cb611452261b7c06a8ddc51d` (IR-083) |
| Trigger | User-issued instruction to independently re-derive and, if confirmed, reconcile a suspected internal contradiction between REQ-12215's recorded status and RB-10's carried-forward membership description in the current `spec/04-requirements-catalog.md` and `spec/governance/traceability-matrix.md` |
| Type | Documentation-only governance reconciliation (no requirement advancement, no Release Blocker discharge) |

## 1. Scope

Reconcile exactly one documentation defect: the live, current text of the Requirements Catalog (DOC-004) and Traceability Matrix (GOV-008 section) both continue, in un-dated present-tense passages, to state "REQ-12214..12217 remain not implemented" after the same documents already record REQ-12215 as advanced by GOV-016 to "implemented (engineering-complete), release-unverified." Since REQ-12215 is numerically inside the REQ-12214..12217 range, this range statement is a stale, incorrect carry-forward of RB-10's original four-member definition (IR-058 §23), not merely an ambiguity.

**Nothing else.** No RB-8 disclosure document, no RB-4 checksum, no RB-6 security review, no RB-7 SBOM, no RB-12 engineering work, no Release Gate, no push, no tag, no Release, no production code change, no test change, no ADR/RCR change, no edit to any sealed ET/IR/GOV record (ET-063, IR-078, IR-079, GOV-016, IR-080, GOV-017, IR-081, ET-064, IR-082, IR-083), no `pyproject.toml` change, no `wheelhouse/` change.

## 2. Independent re-derivation required before any edit

This cycle SHALL, before touching any file:

1. Re-acquire the Repository baseline fresh (root, branch, HEAD full SHA, HEAD subject, HEAD parent, `origin/main`, ahead/behind, tags, `git status --short`, staged files, unstaged tracked files, untracked files, `git diff --check`). If any tracked modification cannot be safely attributed, stop.
2. Re-read RCR-007's own formal text for REQ-12214, REQ-12215, REQ-12216, REQ-12217.
3. Re-read IR-058 §23 for RB-10's original definition.
4. Re-read ET-063's Work Order and Execution Record, IR-078, IR-079, GOV-016's Work Order and Execution Record, IR-080, GOV-017's Work Order and Execution Record, and IR-081, for every REQ-12215 and RB-10 mention.
5. Re-read the current Catalog and Matrix in full for every live (non-Revision-History, non-historically-scoped) mention of REQ-12214..12217 and REQ-12215.
6. Confirm, from these primary sources and not from any prior summary: REQ-12215's current authoritative status; whether RB-5 is Discharged; RB-10's current carried-forward membership text; whether the Catalog/Matrix still place REQ-12215 inside a "not implemented" set; and whether this is a pure wording ambiguity, a genuine contradiction, or no defect at all.
7. If no contradiction is confirmed, stop and produce a Stop Condition Report instead of proceeding. Do not create GOV-018.

## 3. Requirements (R-1..R-9)

| # | Requirement |
|---|---|
| R-1 | REQ-12215's existing recorded status (`implemented (engineering-complete), release-unverified`) SHALL be preserved exactly, not downgraded or upgraded. |
| R-2 | RB-5's existing recorded status (`Discharged`) SHALL be preserved exactly. |
| R-3 | RB-10's remaining-member description SHALL be corrected to only the Requirements independently re-confirmed as still not implemented from among REQ-12214, REQ-12216, REQ-12217 — none may be assumed without independently re-checking its current status. |
| R-4 | RB-10 itself SHALL remain recorded `Standing`. It SHALL NOT be described as Discharged, partially discharged, or reduced in severity. |
| R-5 | No other Release Blocker's (RB-1..RB-4, RB-6..RB-12) recorded state SHALL be changed. |
| R-6 | The Catalog and Matrix edits SHALL be the minimum necessary to remove the live contradiction; no sealed ET/IR/GOV record, ADR, RCR, production code, test, or `pyproject.toml` SHALL be touched. |
| R-7 | RB-10's aggregation logic SHALL be independently determined and recorded: whether RB-10 is purely an aggregate of its constituent Requirements (discharged only when all are implemented and reconciled) or carries an additional independent discharge criterion beyond them. |
| R-8 | This cycle SHALL make no release-readiness claim and SHALL NOT begin RB-8, RB-4, RB-6, RB-7, RB-12, Release Gate, Security, SBOM, push, tag, or Release work. |
| R-9 | After editing, the Catalog/Matrix-relevant test, full regression, `pip check`, and `git diff --check` SHALL all be re-run, with no new failure and no skip/xfail used to hide a problem. |

## 4. Stop Conditions

Stop immediately and do not proceed to commit if any of the following is true:

- The described contradiction does not actually exist in the Repository.
- REQ-12215's current formal status cannot be confirmed from primary sources.
- RB-10's membership range cannot be confirmed from authoritative documents.
- The fix would require modifying RCR-007, ADR-0012, or any sealed ET/IR/GOV record.
- The fix would require modifying production code or tests.
- A Major Nonconformance or broader governance damage is discovered.
- Full regression gains a new failure.
- Any action would require rewriting Git history.
- Any edit would fall outside `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, this Work Order, or its Execution Record.

## 5. Authorized files

- `spec/04-requirements-catalog.md`
- `spec/governance/traceability-matrix.md`
- `tasks/GOV-018-reconcile-rb-10-requirement-membership-and-req-12215-status-consistency-work-order.md` (this file)
- `tasks/GOV-018-reconcile-rb-10-requirement-membership-and-req-12215-status-consistency-execution-record.md`

No other file. `wheelhouse/` is untouched and remains untracked, per the ET-030 policy already governing it.

## 6. Definition of Done

1. Repository baseline independently re-acquired and reported.
2. Contradiction independently reproduced from primary sources (Catalog/Matrix current text), not assumed.
3. REQ-12215's authoritative status, RB-5's status, RB-10's historical definition, and RB-10's current defect all stated with citations.
4. RB-10's aggregation logic determined and disclosed.
5. Catalog and Matrix edited to the minimum necessary; every prior sealed record, ADR, RCR, production code, test file, and `pyproject.toml` left untouched.
6. Catalog/Matrix-relevant test, full regression, `pip check`, `git diff --check` all re-run with no new failure.
7. Session-level review performed inline in the Execution Record, checking for: contradiction not actually eliminated; RB-10 wrongly discharged; other Requirement/Blocker accidentally changed; REQ-12215 downgraded; release-readiness overclaim; out-of-scope file touched; Catalog/Matrix/GOV-018 inconsistency. Any Defect found is corrected before closing.
8. If and only if all of the above hold, exactly one local commit is created containing only the four authorized files, subject `docs(gov-018): reconcile RB-10 requirement membership`. No push, tag, amend, rebase, reset, or staging of `wheelhouse/`.
