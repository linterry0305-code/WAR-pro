# GOV-013 — ET-061 and ET-061-R1 Closure Evidence

| Field | Value |
|---|---|
| Purpose | The commit-bound evidence record cited by GOV-013's Closure Registration of ET-061 and ET-061-R1. Contains no new finding — every claim below is a citation to already-committed, already-independently-reviewed evidence, re-derived and independently confirmed by IR-072. |
| Date | 2026-08-01 |
| Cites | IR-072, ET-061-R1 Execution Record, ET-061 Execution Record's Correction Addendum |

## 1. Closure basis for ET-061

| Requirement | Evidence |
|---|---|
| Two-tier review completed | IR-068 (`tasks/IR-068-et-061-desktop-report-preview-and-export-workflow-review.md`, session-level, tracked, committed in `61c7c46`) and IR-070 (`tasks/IR-070-organization-independent-review-of-et-061-desktop-report-preview-and-export-workflow.md`, organization-independent, **Conditionally Approved**) |
| Conditions opened | IR-070 §13: **C-1** (REQ-12212 evidence mis-mapping must be corrected by an appended, non-retroactive governance record) and **C-2** (F-1 and F-2 must be remediated under an authorized Work Order or explicitly accepted with rationale) |
| Conditions discharged | **IR-072** §7 ("C-1: Discharged"), §8 ("C-2: Discharged") — an organization-independent review, commit `acd57e69734a73e1a205b2e747cf0ed2cb3e2a6a`, which independently re-derived and re-executed every claim rather than accepting IR-071's or the Execution Records' prose |
| Correction instrument | The **Correction Addendum** appended to `tasks/ET-061-desktop-report-preview-and-export-workflow-execution-record.md` (lines 102–184, `+85/−0`, added by commit `5f2c4c43eec99f18f4c0fda40515f2146909d17d`) — rejects the original REQ-12212 claim, remaps to REQ-12222/ADR-0012 D11 (preserved, not advanced), restates REQ-12212 as not implemented, leaves the original claim in place and superseded rather than retroactively edited |
| Remediation instrument | ET-061-R1 Execution Record (`tasks/ET-061-R1-desktop-report-export-state-remediation-and-requirements-evidence-correction-execution-record.md`) §4/§6 — F-1 (dialog/publish ordering) and F-2 (stale export state) both remediated in `desktop_app/shell/run_controller.py` and `desktop_app/shell/main_window.py`, commit `5f2c4c43eec99f18f4c0fda40515f2146909d17d` |
| Test evidence | 552 passed, 1 skipped, 2 warnings (up from 527 at ET-061), +25 by addition only; mutation-verified (14 of 25 new cases fail against ET-061's unmodified code) — independently re-executed by IR-072 in an isolated `git worktree`, not accepted from either Execution Record |

**Closure verdict for ET-061: both blocking conditions from its own organization-independent review are discharged by a subsequent organization-independent review. ET-061 is Closed by this record, citing IR-070 and IR-072.**

## 2. Closure basis for ET-061-R1

| Requirement | Evidence |
|---|---|
| Work Order acceptance criteria | ET-061-R1 Execution Record §16, A-1 through A-10, all **Met** — independently re-confirmed against the actual diff and re-executed tests by IR-072 §4–§5, not accepted from the Execution Record's own self-assessment |
| Authorization scope respected | ET-061-R1 Work Order §13 Commit Scope: exactly seven files authorized; `git show 5f2c4c4 --stat` confirms exactly those seven changed, independently re-verified by IR-072 §3 |
| Session-level review | IR-071 (`tasks/IR-071-et-061-r1-desktop-export-state-remediation-session-level-review.md`), self-disclosed **not** organizationally independent, explicitly deferred ratification of the `ViewState` invariant departure and final C-1/C-2 confirmation to an organization-independent reviewer |
| Organization-independent review | **IR-072**, commit `acd57e69734a73e1a205b2e747cf0ed2cb3e2a6a`, **Approved with Observation** — ratified the invariant departure (IR-072 §4: IR-070's literal invariant is incompatible with the Work Order's own requirement I-5; the orthogonal-groups formulation INV-1..INV-4 is correct) and confirmed C-1/C-2 discharged (§7, §8) |

**Closure verdict for ET-061-R1: its own governing Work Order's acceptance criteria are met, its authorization scope was respected, and the organization-independent review its own Execution Record and IR-071 explicitly required has now occurred. ET-061-R1 is Closed by this record, citing IR-071 and IR-072.**

## 3. What this record does not do

- Does not re-derive any fact independently of IR-072 — this is a citation record, not a new review.
- Does not modify IR-068, IR-069, IR-070, IR-071, IR-072, the ET-061 Execution Record (including its Correction Addendum), or the ET-061-R1 Execution Record. All remain byte-identical.
- Does not promote any requirement beyond what IR-072 and the underlying Execution Records already evidenced.
- Does not authorize ET-062 or any new ET Work Order.

## Traceability

ET-061 (Closed by this record) → ET-061-R1 (Closed by this record) → IR-072 (organization-independent, `acd57e69`) is the formal closure chain this record registers. IR-070 (organization-independent, opened C-1/C-2) and IR-071 (session-level, deferred C-1/C-2 confirmation) are the intermediate links. GOV-013 Execution Record (this record's parent instrument) applies this evidence to the Requirements Catalog (DOC-004 v1.15.0) and Traceability Matrix.
