# GOV-022 - Correct GOV-021's RB-10 Narrowing-Precedent Misstatement (Work Order)

| Field | Value |
|---|---|
| Status | **Authorized** — this session's own detailed execution instruction (naming the exact defect, the authorized files, the explicit no-state-change boundary, and the Definition of Done) is the authorization source, not a Repository-resident artifact, matching GOV-014's/GOV-016's/GOV-018's/GOV-019's/GOV-020's/GOV-021's own precedent. |
| Date | 2026-08-07 |
| Identifier | **GOV-022** — `ls tasks \| grep -oE "^GOV-[0-9]+" \| sort -t- -k2 -n -u \| tail -1` shows the highest existing identifier is GOV-021; GOV-022 unclaimed before this file was created. Highest prior IR is IR-101 (already committed, `018cbe7e43aa8cf25d771d8cb6c4009d707c8ce4`); this cycle's own session-level review is **IR-102** (`ls tasks \| grep -oE "^IR-[0-9]+" \| sort -t- -k2 -n -u \| tail -1` → `IR-101`, confirming `IR-102` unclaimed). |
| Governing process | `spec/governance/requirement-change-process.md` (GOV-003) |
| Trigger | **IR-101** (organization-independent review of GOV-021, Approved with Observation, no Defect, no Blocking Finding, commit `018cbe7e43aa8cf25d771d8cb6c4009d707c8ce4`), Finding 1 (§13, §19, §22): a **Major Nonconformance, non-blocking, precedent-citation accuracy defect** in GOV-021's Work Order §5 Decision 3 and Execution Record §8. IR-101 §22 explicitly determines this requires remediation in a *future* GOV cycle, not as a condition of its own Approval — this is that future cycle. |
| Precedent | **GOV-018** — this Repository's own established precedent for a documentation-only correction of a stale/incorrect RB-10 characterization, performed without reopening, amending, or rewriting the earlier record that carried the error. GOV-018 corrected *live Catalog/Matrix text*; this cycle corrects a claim confined to *GOV-021's own Work Order/Execution Record prose* — the sealed originals are left byte-identical, and the correction is recorded in this new document instead (per the governing instruction's own Remediation Doctrine: append/supersede/clarify, not historical rewrite). |
| Baseline at authoring | Root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `018cbe7e43aa8cf25d771d8cb6c4009d707c8ce4` (IR-101); parent `fba1a43b871c4cdfad9a3c01624f97ca9de25e84` (GOV-021); `origin/main` `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; ahead 59 / behind 0; untracked: `wheelhouse/` only; `git diff --check` clean; `git diff --cached --check` clean; no staged content; no unstaged tracked modification; local tags `v0.1.0`, `v0.2.0` only, no `v0.3.0`. |
| Type | **Documentation-only governance correction.** No requirement advancement, no Release Blocker discharge, no RB-10 membership change, no REQ-12214 status change, no release-readiness claim. |

## 1. Scope

Correct exactly one documentation defect, identified by IR-101 §13/§19 Finding 1: GOV-021's Work Order §5 Decision 3 and Execution Record §8 both assert that this Repository's RB-10 narrowing precedent (established by GOV-018, GOV-019, GOV-020) required a constituent Requirement to reach **"full implementation"** before being removed from RB-10's named-constituent list. Independently re-verified this cycle against the Requirements Catalog's own Revision History (rows `1.20.0`, `1.21.0`, `1.22.0`, `spec/04-requirements-catalog.md`): this is a **factual misstatement**. In each of the three actual instances in this Repository's history, the constituent Requirement was removed from RB-10's list upon reaching **"implemented (X-complete), release-unverified"** — the same intermediate tier REQ-12214 itself now occupies (per GOV-021) — never upon reaching full, unqualified, release-verified implementation.

**Nothing else.** No RB-10 status change, no RB-10 membership change, no REQ-12214 status change, no RB-4/RB-9/RB-11 change, no release-readiness claim, no production code, no test change, no ADR/RCR change, no edit to GOV-021's own committed Work Order or Execution Record, no edit to IR-100 or IR-101, no edit to the Requirements Catalog or Traceability Matrix (independently reconfirmed this cycle, §2 below, to contain no instance of the erroneous "full implementation" phrasing — the defect is confined to GOV-021's own Work Order/Execution Record prose).

## 2. Independent re-derivation required before any edit

This cycle SHALL, before writing any new file:

1. Re-acquire the Repository baseline fresh (root, branch, HEAD full SHA, HEAD subject, HEAD parent, `origin/main`, ahead/behind, tags, `git status --short`, staged files, unstaged tracked files, untracked files, `git diff --check`). If any tracked modification cannot be safely attributed, stop.
2. Re-read IR-101 in full, confirming the exact scope of Finding 1 (§13, §19, §20, §22, §23) and that it does not dispute RB-10's recorded Standing outcome or REQ-12214's recorded status.
3. Re-read GOV-021's Work Order §5 Decision 3 and Execution Record §8 verbatim, to quote the exact misstatement rather than paraphrase it.
4. Re-read the Requirements Catalog's Revision History rows `1.18.0` (GOV-016), `1.20.0` (GOV-018), `1.21.0` (GOV-019), `1.22.0` (GOV-020), `1.23.0` (GOV-021) verbatim, to independently reconstruct the actual RB-10 narrowing history.
5. Search the live (current) text of `spec/04-requirements-catalog.md` and `spec/governance/traceability-matrix.md` for the phrase "full implementation"; if found in either file's live narrative, correcting that file becomes part of this cycle's authorized scope (§5 below); if not found, those two files are excluded from this cycle's writes.
6. Confirm RB-10's current recorded status (Standing), REQ-12214's current recorded status (`implemented (engineering-complete), release-unverified`), and RB-4/RB-9/RB-11's current recorded status (all Standing) are unchanged since GOV-021/IR-101.
7. If IR-101's finding cannot be reproduced from primary sources, or if the historical table it implies is inconsistent with the Catalog's own Revision History, stop and produce a Stop Condition report instead of proceeding. Do not create GOV-022.

## 3. Requirements (R-1..R-9)

| # | Requirement |
|---|---|
| R-1 | **RB-10** SHALL remain recorded **Standing**, unchanged. |
| R-2 | **REQ-12214** SHALL remain recorded exactly `implemented (engineering-complete), release-unverified`, unchanged. |
| R-3 | RB-10's named-constituent list SHALL NOT be changed (remains `{REQ-12214}`). This cycle does not narrow RB-10 to zero, does not discharge it, and does not re-adjudicate whether REQ-12214 should be removed from the list — that remains a future, separately authorized governance decision, per IR-101 §20's own explicit non-requirement. |
| R-4 | **RB-4, RB-9, RB-11**, and every other Release Blocker (RB-1, RB-2, RB-3, RB-5, RB-6, RB-7, RB-8, RB-12) SHALL remain recorded exactly as GOV-021 last left them. No Release Blocker's state is touched by this cycle. |
| R-5 | GOV-021's own Work Order and Execution Record files SHALL NOT be edited; they remain sealed, byte-identical to HEAD. IR-100 and IR-101 SHALL NOT be edited. The correction SHALL be recorded in this new GOV-022 Work Order and its Execution Record only. |
| R-6 | The Execution Record MUST state, explicitly and in full: (a) the prior statement, quoted verbatim from GOV-021 Work Order §5 and Execution Record §8; (b) why it is inaccurate, citing the Catalog's own Revision History rows verbatim; (c) the corrected precedent, stated as a governance-reconciliation-decision doctrine, not a mechanical full-implementation gate; (d) that this correction does not itself imply REQ-12214 should now be removed from RB-10; (e) that REQ-12214 remains subject to its own unmet "published" condition and current governance state. |
| R-7 | No release-readiness claim SHALL be made. `v0.3.0` remains explicitly **not release-ready**. |
| R-8 | An edit to `spec/04-requirements-catalog.md` or `spec/governance/traceability-matrix.md` is authorized **if and only if** §2 step 5 confirms the live text of that file actually contains the erroneous "full implementation" phrasing; otherwise those files SHALL NOT be touched. |
| R-9 | After drafting, `git diff --check`, `git diff --cached --check`, `pip check`, and a full `pytest` regression SHALL all be re-run fresh this cycle, with no new failure and no skip/xfail used to hide a problem. |

## 4. Stop Conditions

Stop immediately and do not proceed to commit if any of the following is true:

- IR-101's Finding 1 cannot be reproduced from primary sources (GOV-021 Work Order/Execution Record text, Catalog Revision History).
- The corrected precedent would require re-adjudicating RB-10's current Standing status or REQ-12214's current recorded status.
- RB-10, REQ-12214, RB-4, RB-9, or RB-11's recorded state is found to have already changed since GOV-021/IR-101 (governance drift).
- The fix would require modifying GOV-021's own committed Work Order or Execution Record, IR-100, or IR-101.
- The fix would require modifying ADR-0012, RCR-007, or any other sealed ET/IR/GOV record beyond what §2 step 5 authorizes.
- The fix would require modifying production code, tests, or `pyproject.toml`.
- Full regression gains a new failure.
- Any action would require rewriting Git history.
- Any edit would fall outside the files authorized by §5.
- An unexpected `v0.3.0` tag, an unexpected push, or any publication evidence is found.

## 5. Authorized files

- `tasks/GOV-022-correct-gov-021-rb-10-narrowing-precedent-misstatement-work-order.md` (this file)
- `tasks/GOV-022-correct-gov-021-rb-10-narrowing-precedent-misstatement-execution-record.md`
- `tasks/IR-102-session-level-review-of-gov-022-rb-10-precedent-correction.md` (session-level review, required by this Repository's own convention following any GOV cycle)
- `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md` — **conditionally authorized**, only if §2 step 5 confirms the live text of the relevant file contains the erroneous "full implementation" phrasing. Independently pre-checked at Work Order authoring time via `grep -n "full implementation"` against both files: **zero matches in either file**. Unless the Execution Record's own fresh re-check (§2 step 5, repeated) finds otherwise, these two files are **not** touched by this cycle.

No other file. `wheelhouse/` is untouched and remains untracked, per the ET-030 policy already governing it. No `desktop_app/**`, `tests/**`, `evidence/**`, `adr/**`, `pyproject.toml`, `wheelhouse/**`, `spec/governance/release-readiness-checklist.md`, or any pre-existing sealed `tasks/*` file is touched.

## 6. Definition of Done

1. Repository baseline independently re-acquired and reported.
2. IR-101's Finding 1 independently reproduced from primary sources (GOV-021's own text, Catalog Revision History), not assumed.
3. The exact misstatement quoted verbatim; the corrected precedent stated with citations to the Catalog's Revision History rows `1.18.0`, `1.20.0`, `1.21.0`, `1.22.0`, `1.23.0`.
4. RB-10, REQ-12214, RB-4, RB-9, RB-11 all confirmed unchanged and recorded identically to their GOV-021/IR-101 state.
5. Catalog/Matrix touched only if §2 step 5's fresh re-check finds the erroneous phrasing live in either file; otherwise left untouched.
6. `git diff --check`, `git diff --cached --check`, `pip check`, and full `pytest` regression all re-run fresh, with no new failure.
7. Session-level review (IR-102) performed, explicitly disclosing same-session, non-independent status, and confirming: no blocker-state change; no Requirement-state change; no publication; file boundary respected.
8. If and only if all of the above hold, exactly one local commit is created containing only the authorized files that were actually written, subject `docs(gov-022): correct GOV-021's RB-10 narrowing-precedent misstatement`. No push, tag, amend, rebase, reset, or staging of `wheelhouse/`.
9. GOV-022's own Final Status is `Complete — organization-independent review pending`. This Work Order does not self-close, does not discharge or narrow RB-10, does not change REQ-12214's status, and does not declare v0.3.0 release-ready.

## Traceability

GOV-022 (this Work Order); trigger: **IR-101** (organization-independent, Approved with Observation, Finding 1 §13/§19/§22, commit `018cbe7e43aa8cf25d771d8cb6c4009d707c8ce4`); GOV-021 (unmodified by this cycle, commit `fba1a43b871c4cdfad9a3c01624f97ca9de25e84`) — the record whose §5 Decision 3 / §8 prose contains the misstatement this cycle corrects; GOV-018 (unmodified) — precedent for this cycle's documentation-only correction pattern, and the source of one of the three narrowing instances being cited; GOV-019, GOV-020 (unmodified) — sources of the other two narrowing instances; IR-100 (unmodified); DOC-004 (`spec/04-requirements-catalog.md`, currently `v1.23.0`, edited only if §2 step 5 authorizes it); `spec/governance/traceability-matrix.md` (edited only if §2 step 5 authorizes it); RB-10 (**Standing**, unchanged); REQ-12214 (**implemented (engineering-complete), release-unverified**, unchanged); RB-4, RB-9, RB-11 (**Standing**, unchanged); v0.3.0 (**not release-ready**, unchanged); a future organization-independent review of this GOV-022 cycle (**explicitly deferred to a new, organization-independent session; not started, not scoped, not derived here**).
