# ET-078 — Release Sequencing Reconstruction (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/ET-078-release-sequencing-reconstruction-work-order.md` |
| Date | 2026-08-11 |
| Result | **Sequencing reconstructed; successor recommended, not executed** |
| Baseline | `main` `2e30f576a7a0fa91ae84ca11c286a4af2664be4b`; no tracked drift; `wheelhouse/` only untracked |

## 1. Current Evidence Position

IR-131 independently reproduced ET-077's root-level, unfiltered pytest invocation: 572 collected; **565 passed, 7 skipped, 2 warnings**, exit code 0. `pip check` also passed. Its external `--basetemp` affected only pytest temporary-file placement and was independently found to be legitimate environment isolation. This closes RR-003's then-unmet fresh-regression/environment condition only. It changes no Release Blocker, Requirement, RR-003 historical decision, artifact identity, publication fact, or authorization.

## 2. RR-003 Reasons Reconstructed at the Current Baseline

| RR-003 area | Current sequencing reading |
|---|---|
| A — Governance | Still not ready: RB-4, RB-9, RB-10, and RB-11 remain Standing. |
| D — Testing | ET-077 / IR-131 has removed RR-003's fresh-suite limitation. |
| E — Environment | ET-077 / IR-131 has removed RR-003's temporary-directory usability limitation; `pip check` remains passing. |
| F — Repository | Still not ready: `pyproject.toml` is version 0.2.0; v0.3.0 Release Notes/Declaration remain absent. The ET-073/ET-074 citation gap remains a disclosed non-blocking observation. |
| G — Release Package | Still not ready: no release-commit-bound v0.3.0 package, Release Notes, or Release Declaration exists. |
| H — Release Authorization | Still not ready: no `Approved for Release`, release commit, v0.3.0 tag, push/publication authority, or post-publication verification exists. |
| ADR-0012 D12 | Still not ready: checksum is not published and no published release-facing unsigned/no-auto-update statement exists. |

The fresh evidence changes the factual inputs a future readiness record must assess; it does not retrospectively alter RR-003's historical **Not Ready** decision.

## 3. Blocker and Dependency Reconstruction

| Item | Current controlling state | Sequencing consequence |
|---|---|---|
| REQ-12214 | `implemented (engineering-complete), release-unverified`; publication condition unmet (GOV-021) | Engineering checksum evidence is available, but publication cannot be inferred. |
| RB-4 | Standing; published-checksum condition unmet | A D12/RB-9 prerequisite remains open. |
| RB-10 | Standing; REQ-12214 is its sole remaining constituent | Cannot be discharged by regression evidence. |
| RB-11 | Standing; no push/tag/GitHub Release/publication authorization | Section H prerequisite remains open. |
| RB-9 | Standing; aggregate Release Gate | It evaluates the above items; it is not a prerequisite for their publication fact. |

The dependency direction remains **RB-4 / RB-10 / RB-11 → a positive RB-9 Gate Decision**. A readiness review may evaluate those unmet inputs and legitimately return Not Ready without publication. A positive authorization/publication sequence cannot be validly recommended before the gate has authoritative support.

## 4. Controlling Mechanism and Successor

`spec/governance/release-readiness-checklist.md` is the controlling mechanism. It requires a fresh candidate-specific A–H assessment, retained evidence, and a Gate Decision. It says `Not Ready` applies whenever an applicable item is incomplete or blocked, and prohibits release commit, tag, push, and publication from that candidate.

No current contradiction, misstatement, or newly satisfiable blocker criterion requires a GOV disposition first. The ET-073/ET-074 Catalog/Matrix citation matter is repeatedly disclosed as informational/non-blocking; it must be rechecked and disclosed, but does not justify a recursive GOV merely to precede gate assessment.

**Recommended successor: RR-004 — v0.3.0 Release Readiness Re-evaluation.** It should be a new, evaluation-only snapshot, not an edit to RR-003 and not a publication-authorization instrument. It must re-acquire its own baseline, assess A–H/D12 including ET-077/IR-131, preserve all current blocker/requirement states, and record the actual Gate Decision without pre-judgment. `RR-004*` was unclaimed at this reconstruction; it is not created here.

## 5. Explicit Non-Actions

No blocker disposition changed. No REQ-12214 state changed. RR-003 was not modified. No GOV-028 or RR-004 document was created. No release commitment, tag, push, GitHub Release, publication, artifact action, checksum publication, or release authorization occurred.

## Traceability

ET-077 Work Order and Execution Record; IR-131; RR-003; IR-129; ET-076 Execution Record; IR-127; GOV-021; `spec/governance/release-readiness-checklist.md`; `pyproject.toml`; ADR-0012 D12; RCR-007; `spec/04-requirements-catalog.md`; `spec/governance/traceability-matrix.md`.
