# GOV-019 - ET-065 Governance Reconciliation and Requirements Closure (Work Order)

## 1. Identifier and status

| Field | Value |
|---|---|
| Status | **Authorized** — this session's own detailed execution instruction (naming the requirement-state constraints, the authorized/prohibited files, and the Definition of Done) is the authorization source, not a Repository-resident artifact, matching GOV-014's/GOV-016's/GOV-018's own precedent (Status: Authorized directly, once the governing instruction supplies the detailed scope). |
| Date | 2026-08-04 |
| Identifier | **GOV-019** — `ls tasks \| grep -i GOV-019` returned no hit before this file was created; unclaimed. Highest prior GOV is GOV-018; highest prior IR is IR-086 (already committed, `8f3935f14d9aaf64c947b3b0008f1eda15f7af5d`). |
| Governing process | `spec/governance/requirement-change-process.md` (GOV-003) |
| Trigger | **IR-086** (organization-independent review of ET-065, Approved, no Defect and no blocking Condition, commit `8f3935f14d9aaf64c947b3b0008f1eda15f7af5d`) — IR-086 §16 and the ET-065 Work Order §5 both explicitly reserved RB-8's discharge and REQ-12217's Catalog/Matrix advancement to "a future GOV reconciliation cycle" |
| Precedent | GOV-009 → GOV-018, each a post-ET (or post-IR) governance reconciliation; this is the same structural pattern last used by GOV-016 (post-ET-063) and GOV-018 (RB-10 wording-only correction) |
| Baseline at authoring | Root `C:/Users/林豐穎/Desktop/選股測試/wuzhi-invest-skill`; branch `main`; HEAD `8f3935f14d9aaf64c947b3b0008f1eda15f7af5d` (IR-086, already committed in a prior session turn); parent `d3df094c023733eb9541823dd02a0742f6a3b55d` (ET-065); ahead 42 / behind 0 vs `origin/main`; untracked: `wheelhouse/` only |
| Type | **Governance Reconciliation, not Runtime Development.** No new capability, no production code, no test change |

Unlike GOV-016, this cycle does **not** need to commit its own trigger review — IR-086 was already committed (independently, in a prior turn of this session, as its own single-file commit `8f3935f1`) before this Work Order was authored. No pre-authoring commit judgment call is required here.

## 2. Objective

Bring the Requirements Catalog (DOC-004) and the Traceability Matrix (GOV-008 section) into agreement with HEAD after ET-065; formally register **ET-065 Closed**, citing IR-085 (session-level) and IR-086 (organization-independent, Approved, no Defect and no blocking Condition); advance REQ-12217 exactly as far as IR-086's own findings support and no further; record whether **RB-8** may be discharged, with the reasoning disclosed as a judgment call; narrow RB-10's remaining constituent Requirements accordingly; leave every other Release Blocker exactly as previously recorded; make no release-readiness claim. **Nothing else.**

## 3. Authorization boundary

Confined to exactly: `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md` (GOV-008 section only), this Work Order, its Execution Record. **Forbidden**: `desktop_app/**`, `tests/**`, `desktop_app.spec`, `evidence/**`, `decision/**`, `committee/**`, `reports/**`, `war_pro/**`, `adr/**`, `tasks/RCR-*`, `pyproject.toml`, `wheelhouse/**`, any Security/SBOM/Release Candidate/checksum/signing/version-bump/push/tag/GitHub Release artifact, and every pre-existing committed ET/IR/GOV document (ET-065 Work Order/Execution Record, IR-085, IR-086, GOV-018 Work Order/Execution Record — all sealed, must not be edited).

## 4. Requirement-state constraints

| # | Constraint |
|---|---|
| R-1 | REQ-12217 SHALL be advanced from **"not implemented"** to an **"implemented (documentation-complete), release-unverified"** framing — matching exactly what ET-065/IR-085/IR-086 support: `docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md` exists, discloses the binary is unsigned and that Windows SmartScreen may warn on first run, and makes no signed/reputation claim, matching REQ-12217's own text verbatim (RCR-007 line 45). REQ-12217's own literal text requires this content to live in the future v0.3.0 Release Notes/Declaration, which does not exist — this advancement is therefore capped at "documentation-complete, release-unverified," not unqualified "implemented." No checksum, security review, SBOM, signing, or Release Gate satisfaction may be claimed by this record. |
| R-2 | REQ-12214 and REQ-12216 SHALL remain exactly as previously recorded ("not implemented"). No requirement other than REQ-12217 is touched. |
| R-3 | ET-065 SHALL be recorded as **Closed**, citing IR-085 (session-level supporting review) and **IR-086** (organization-independent review, Approved, no Defect and no blocking Condition, commit `8f3935f14d9aaf64c947b3b0008f1eda15f7af5d`). |
| R-4 | **RB-8** ("Unsigned-binary / SmartScreen user disclosure") SHALL be recorded **Discharged**, citing the same ET-065/IR-085/IR-086 evidence — this is the third individual Release Blocker discharge this Repository has recorded (after RB-1/RB-5, GOV-016). This is a disclosed judgment call (§5 below), not a mechanical carry-forward. |
| R-5 | **RB-10**'s remaining constituent Requirements SHALL be narrowed from **REQ-12214, REQ-12216, and REQ-12217** to **REQ-12214 and REQ-12216** — REQ-12217 no longer belongs in that list once advanced per R-1. **RB-10 itself SHALL remain Standing**: two constituents remain not implemented. |
| R-6 | Every other Release Blocker (RB-1, RB-5 Discharged by GOV-016; RB-2, RB-3, RB-4, RB-6, RB-7, RB-9, RB-11, RB-12) SHALL remain **exactly** as previously recorded. No release-readiness claim is made. `v0.3.0` remains explicitly **not release-ready**, and the Status cell's `Release blocking: Yes` flag is retained unchanged. |
| R-7 | No Requirement ID is added, withdrawn, renumbered, or reworded. RCR-007's and the Catalog's Normative Requirements table are read-only. |
| R-8 | No large-scale rewriting of historical content. Edits are confined to: one appended Catalog Constraints passage, one appended Catalog Revision History row, one appended Matrix GOV-008 prose sentence, and the Status cell of the single REQ-12201..12222 Matrix row. |
| R-9 | ET-065, IR-085, IR-086, ADR-0012, RCR-007, and every pre-existing ET/IR/GOV document remain byte-identical to this Work Order's own baseline HEAD. |

## 5. RB-8 Discharge — Judgment Call, disclosed rather than resolved unilaterally

**The question.** IR-058 §23 originally defined RB-8 as "Unsigned-binary / SmartScreen user disclosure," **Standing — no document exists**. Every subsequent cycle through GOV-018 repeated "RB-8 ... stand[s]" without revisiting that literal criterion, because no document existed until ET-065.

**Why this cycle discharges RB-8.** RB-8's own defining text names a single, literal condition: does a disclosure document exist? ET-065 authored `docs/war-pro-v0.3.0-unsigned-binary-and-smartscreen-disclosure.md`; IR-085 (session-level) and IR-086 (organization-independent, Approved, no Defect, no blocking Condition) both independently confirmed the document faithfully satisfies REQ-12217's content requirements, does not overstate binary safety, does not encourage bypassing protection, fabricates no checksum/URL/publisher/signing claim, does not wrongly claim RB-8 itself is discharged, and contains no release-readiness overclaim. Read literally, exactly as GOV-016 read RB-1's and RB-5's own text literally satisfied by real subprocess-launch evidence, RB-8's own text is now satisfied by a real, accurate, twice-independently-reviewed document.

**What this discharge is not.** It is not a claim that REQ-12217 is unqualifiedly implemented: REQ-12217's own text requires the disclosure to live in the v0.3.0 Release Notes/Declaration, a document that does not yet exist — that is exactly why R-1 caps REQ-12217 at "documentation-complete, release-unverified" rather than "implemented." It is not a release-readiness claim: RB-4 (checksum), RB-6 (offline security review), RB-7 (SBOM), RB-9 (Release Gate), RB-11 (push/tag/Release authorization), and RB-12 (engineering work) all remain fully standing, and RB-10 remains Standing on its two remaining constituents. It does not authorize code signing, checksum publication, or any release action.

**Why RB-10 is only narrowed, not discharged, by the same evidence.** RB-10 is a compound blocker requiring all of REQ-12214, REQ-12216, and REQ-12217 to be implemented. REQ-12217's advancement removes one of three constituents; REQ-12214 and REQ-12216 are untouched by ET-065 and remain not implemented. RB-10 therefore remains Standing, exactly as GOV-018's own narrowing precedent (four constituents to three) was itself non-discharging.

**Disclosed, not resolved unilaterally**: this is this cycle's own reasoned judgment, flagged here and in the Execution Record, so a future organization-independent review of this GOV-019 cycle can weigh and, if it disagrees, correct it — exactly the review posture GOV-016's RB-1/RB-5 discharge invited and IR-080 subsequently exercised.

## 6. Validation commands

```
git status --short
git diff --check
git diff --name-status
git diff --name-only -- desktop_app tests desktop_app.spec adr pyproject.toml war_pro evidence decision committee reports tasks
.venv\Scripts\python.exe -m pip check
.venv\Scripts\python.exe -m pytest -q
```

## 7. Definition of Done

1. Catalog and Matrix corrected exactly per §4, within §3's file boundary.
2. `desktop_app/`, `tests/`, `adr/`, `pyproject.toml`, `desktop_app.spec`, `war_pro/`, `evidence/`, `decision/`, `committee/`, `reports/`, and every pre-existing `tasks/*` file blob-identical to HEAD after this work.
3. Execution Record discloses its authorization source and the RB-8 judgment call explicitly, and does not claim this Work Order self-authorized.
4. Full regression, freshly executed this cycle (not quoted from any prior record), shows no new failure.
5. This Work Order and its Execution Record are left **unstaged** — no `git add`, `commit`, `push`, or `tag` is performed by this cycle, per this cycle's own governing instruction's default no-commit posture.
6. GOV-019's own Final Status is `Complete — organization-independent review pending`. This Work Order does not self-close, and does not declare v0.3.0 release-ready.

## Traceability

GOV-019 (this Work Order); trigger: **IR-086** (organization-independent, Approved, no Defect and no blocking Condition, commit `8f3935f14d9aaf64c947b3b0008f1eda15f7af5d`); ET-065 (**Closed** by this reconciliation, commit `d3df094c023733eb9541823dd02a0742f6a3b55d`); IR-085 (session-level supporting review, unmodified); ADR-0012 (Accepted, unmodified) D5; RCR-007 (Approved, unmodified) REQ-12217; GOV-018 (unmodified) — the starting point this cycle reconciles forward from; DOC-004 **v1.20.0 → v1.21.0**; `spec/governance/traceability-matrix.md` (GOV-008); REQ-12217 (**advanced** to implemented (documentation-complete), release-unverified); RB-8 (**Discharged** by this reconciliation, judgment call disclosed §5); RB-10 (**narrowed to REQ-12214/REQ-12216, remains Standing**); RB-1, RB-5 (Discharged by GOV-016, unchanged); RB-2, RB-3, RB-4, RB-6, RB-7, RB-9, RB-11, RB-12 (**unchanged, standing**); Security/SBOM, Release Candidate, checksum publication, code signing (**not started, not authorized, out of scope**); a future organization-independent review of this GOV-019 cycle (**recommended, not performed here**).
