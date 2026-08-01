# IR-067 - ET-060 Desktop MVP Scope Derivation and Repository Reconstruction Review

| Field | Value |
|---|---|
| Status | **Approved with Observation** |
| Date | 2026-07-30 |
| Review independence | **Session-level review only.** Produced in the same working session, by the same agent, that authored and executed ET-060's Work Order and Execution Record. Every claim below was re-checked against the Repository and the re-executed test run, but this is **not** organizational independence — an organization-independent review (a future IR-068 or later) would be required before any successor ET-061 Work Order could cite ET-060 as independently closed, following the exact precedent IR-063/IR-059/IR-055/IR-065 all disclosed for their own sessions. |

## 1. Scope confinement

`git diff --name-only -- desktop_app tests adr spec/04-requirements-catalog.md spec/governance/traceability-matrix.md pyproject.toml` re-run: **empty**. Only three new files exist under `tasks/`: this review, ET-060's Work Order, and ET-060's Execution Record. No `ET-061` artifact exists. **Pass.**

## 2. Baseline accuracy

ET-060's Execution Record's A-1 table (HEAD `e6f9325`, parent `498131c`, branch `main`, `?? wheelhouse/` only, tags `v0.1.0`/`v0.2.0` not at HEAD, ahead 19/behind 0) independently re-checked against a fresh `git status`/`git log`/`git tag` read. **Match.**

## 3. Governance-chain and GRG accuracy

Independently re-traced: Catalog v1.14.0 and Matrix GOV-008 section both cite ET-059 Closed / GOV-012 Closed / IR-066 organization-independent — matching ET-060's A-2 table. Full regression re-run a second time this session: **498 passed, 1 skipped, 2 warnings**, matching both ET-060's own A-3 claim and IR-066's/GOV-012's/ET-059's prior figures. **GRG: PASS, re-confirmed independently of ET-060's own record, not merely re-read from it.**

## 4. Architecture Boundary restatement accuracy

ADR-0012 re-read directly (not accepted from ET-060's A-4 summary): D1 through D12, the Phase K sequence, and the Non-goals section all match ET-060's restatement with no material omission or overstatement found.

## 5. Desktop Runtime completion-state accuracy — independently re-derived

The specific, falsifiable claim in ET-060's A-5 — that `ExportService` is instantiated in `shell/composition.py` but called from no production path in `shell/run_controller.py` or `shell/main_window.py` — was independently re-checked by a fresh grep for `ExportService`/`export_service`/`preview`/`Preview` across `desktop_app/shell/` and `desktop_app/application/`. Result: `ExportService` appears only in an import, a dataclass field, and the one composition-root construction call; zero invocation call sites exist elsewhere. **Confirmed independently, not accepted on the Execution Record's prose alone.**

## 6. Requirements/Traceability classification accuracy

REQ-12201..12222's classification into Implemented-at-source-level / Partially-advanced / Preserved-prohibition / Not-implemented (ET-060 A-6) independently re-read against the current Catalog text. **No promotion beyond the Catalog's own committed wording found; no demotion found.** Matrix GOV-008 section (A-7) independently re-checked for the same commit/test/review citations. **Consistent.**

## 7. Scope-derivation soundness

The recommended next Engineering Scope — Report Preview and Export — is independently sound: it is the first Phase K step with no source-level implementation (A-5), it is exactly the requirement set (REQ-12209/12210/12211/12212) the Catalog itself already discloses as not-implemented or partially-advanced (A-6), and it does not conflict with, extend, or narrow ADR-0012's Architecture Boundary. ET-060's Execution Record's own disclosure — that this recommendation does **not** diverge from IR-066's/GOV-012's prior forward-looking expectation — was independently checked against IR-066 §10 and GOV-012 §9 and found accurate: neither prior document named a specific successor scope beyond "ET-060 planning is ready," so there is no prior expectation to diverge from, and this session's derivation is the first to name a concrete successor scope.

## 8. Boundary-compliance check

No `desktop_app/`, `tests/`, `adr/`, `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, or `pyproject.toml` change exists. No `ET-061` artifact exists. No code was written. **ET-060 stayed within its own Work Order's Authorization Boundary in full.**

## 9. Findings

No Defect. No Condition.

**Observations:**

| ID | Observation |
|---|---|
| O-1 | Independence limitation — session-level; an organization-independent review is required before ET-060's scope proposal can be cited as independently validated by a future ET-061 Work Order |
| O-2 | The Suggested Successor ET (ET-061) is a scope proposal only; its own baseline must be re-verified at the time it is actually authored, since the Repository will have advanced (this is disclosed by ET-060's own Execution Record §8, not a new gap found here) |

## 10. Decision

```
Approved with Observation
```

## 11. Status statements

| Item | Status |
|---|---|
| ET-060 | Complete — independent review pending (this review does not close it; only an organization-independent review can) |
| GOV-012 | Closed (unchanged by this review) |
| ET-059 | Closed (unchanged by this review) |
| Desktop Runtime | Unchanged — confirmed by empty diff |
| ET-061 | Not authorized, not created — a scope proposal exists in ET-060's Execution Record only |
| Push / Tag / Release | Not applicable to this planning-only ET |

## Traceability

IR-067 (this review, **session-level**); ET-060 Work Order and Execution Record, both treated as objects under review; trigger: IR-066 §10; GOV-012 (Closed, IR-066); ET-059 (Closed, `64e95472`, IR-063, IR-064); ADR-0012 (Accepted); DOC-004 **v1.14.0** (unmodified); `spec/governance/traceability-matrix.md` (GOV-001, unmodified); ET-045 — the precedent planning-only-ET pattern ET-060 follows; ET-061 (**not authorized, not scoped beyond ET-060's own proposal, not created**).
