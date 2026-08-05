# ET-068 — Release Artifact and Checksum Publication Strategy (Work Order)

| Field | Value |
|---|---|
| Status | Authorized |
| Work type | Governance / Release Artifact and Checksum Publication Strategy |
| Scope | Documentation and evidence-policy definition only |
| Repository baseline | HEAD `25f632e2ec31bd10ff4e2da86ee7ba54b30ce289` |
| Review package | IR-094 |
| Precedent basis | ET-031, ET-035, ET-067 (documentation-only governance-strategy ETs, structural twins); ADR-0012 D4/D5/D12; RCR-007 REQ-12214; IR-058 §23 (RB-4/RB-9/RB-10 origin); GOV-020 §8/§10 (RB-10 narrowing); `evidence/et-066/provenance.json` and `sha256.json` (JSON evidence-contract precedent for artifact/build provenance); `tasks/RC-001`, `RA-001`, `RP-001`, `FR-001` (v0.2.0-era release-chain structural precedent — no v0.3.0 equivalent exists yet); `spec/governance/release-readiness-checklist.md` (Sections G, H) |

## 1. Objective and Boundary

Define a reusable, precedent-grounded **Release Artifact and Checksum Publication Strategy** governing how the v0.3.0 Windows Desktop MVP's canonical downloadable release artifact and its SHA-256 checksum(s) are identified, frozen, hashed, named, verified, retained as evidence, and prepared for future publication — closing the gap ADR-0012 D12 explicitly left open ("this ADR requires that gate to exist; it does not itself define its exact checklist wording... left to the v0.3.0 Release Candidate work").

This ET does **not**: run PyInstaller; build, create, or modify any binary, `.exe`, `.zip`, or installer; compute a real release checksum; create a git tag; create or publish a GitHub Release; modify any product, test, or configuration file; modify `desktop_app.spec`; modify `spec/04-requirements-catalog.md` or `spec/governance/traceability-matrix.md`; change REQ-12214's Requirement text; add a new Requirement ID or Release Blocker; declare REQ-12214 implemented; declare RB-4, RB-9, or RB-10 discharged; declare v0.3.0 release-ready or published; or push, tag, or rewrite history.

## 2. Governing Precedent (re-verified this session, not assumed)

- **ADR-0012** (Accepted, 2026-07-28): D4 fixes packaging as PyInstaller `--onedir`, distributed as `WAR-Pro-v0.3.0-windows-x64.zip` containing `WAR Pro.exe`. D5 requires "a SHA-256 checksum of the release zip/executable" be published, alongside unsigned-binary disclosure, SmartScreen disclosure, a Windows 11 smoke test, and an offline security/dependency scan. D12 states v0.3.0 is expected to be the first WAR Pro release with an attached GitHub Release binary asset, requires a binary-asset Release Gate to exist before any v0.3.0 tag/Release, and explicitly defers that gate's exact checklist wording to "the v0.3.0 Release Candidate work" — the gap this Strategy narrows.
- **RCR-007** (Approved, 2026-07-28): registers REQ-12214 verbatim — "The v0.3.0 release binary/zip SHALL be accompanied by a published SHA-256 checksum." Non-goals explicitly disclaim any binary, commit, push, tag, or release action.
- **IR-058** §23 (2026-07-30): originates RB-4 ("SHA-256 checksum of the release binary" — Standing, no binary), RB-9 ("Release gate discharge (the ADR-0012 binary-asset Release Gate)" — Standing), and RB-10 ("REQ-12214..REQ-12217 not implemented" — Standing) as a table of Desktop v0.3.0 release blockers, none blocking any prior GOV closure.
- **GOV-020** (2026-08-05, latest governance cycle, this Repository's current HEAD): §8 narrows RB-10 to its sole remaining constituent, REQ-12214, after REQ-12215/12216/12217 each separately advanced across GOV-018/GOV-019/GOV-020. §10's RB table confirms RB-4 and RB-9 remain **Standing / untouched** and RB-10 remains **Standing — narrowed to REQ-12214 only**. §12 confirms the current authoritative regression baseline: **557 passed, 7 skipped, 2 warnings**. Line 195 states explicitly: "This cycle does not claim v0.3.0 is release-ready... REQ-12214 remains not implemented." Line 217 lists "Security scan of the compiled binary's own bytes, Release Candidate, checksum publication, code signing" as "not started, not authorized, out of scope."
- **IR-093** (organization-independent review of GOV-020, Approved with Observation, commit `fdd74869a475c8949d208c34fb09440c3551d2ae`, this Repository's current HEAD subject): independently reproduces the 557/7/2 baseline; confirms GOV-020's narrowing of RB-10 is mechanically correct; does not touch REQ-12214.
- **ET-067 / IR-089 / IR-090** (Security Asset Lifecycle Strategy, Closed at organization-independent tier): the direct structural and procedural twin of this ET — a documentation-only, no-scan, no-build governance-strategy ET, with a fixed enumerated content list authored in its Execution Record's `§4 "The Strategy"`, reviewed first session-level (IR-089) then organization-independently (IR-090) in a later, separate session. This ET follows the same two-stage review pattern: this session produces the Strategy and a session-level review (IR-094) only; organization-independent review remains a future, separate action.
- **`evidence/et-066/provenance.json`** and **`evidence/et-066/sha256.json`**: this Repository's existing JSON evidence-contract precedent for binding an evidence set to `head_sha`, `origin_main`, `ahead_behind_origin_main`, `working_tree_status_short`, `python_version`, `pyinstaller_version`, and a `desktop_app_spec_sha256` field, plus a companion file recording SHA-256 digests of every evidence file produced. This Strategy's Provenance and Evidence Retention rules (§4.8–§4.9, §4.15) generalize this exact existing contract shape to a future release-artifact provenance record, rather than inventing a new one.
- **`tasks/RC-001`, `RA-001`, `RP-001`, `FR-001`** (v0.2.0-era): confirmed, by direct listing, to be exclusively about the v0.2.0 Knowledge Repository release; no v0.3.0-specific RC/RA/RP/FR document exists yet. Used here purely as structural/naming precedent for the future RC → RA → RP → FR chain a v0.3.0 release will eventually require, gated at each stage by its own independent review.
- **`spec/governance/release-readiness-checklist.md`**: the sole formal Release Gate for every WAR Pro version. Section G ("Release Package") requires the release candidate to "identify its version, target commit, and required artifacts"; Section H ("Release Authorization") requires an explicit, recorded "Approved for Release" decision, with push/publication authority "explicitly granted before remote actions occur," before any tag, push, or publication.
- **`spec/governance/requirement-change-process.md`** (informally cited as "GOV-003" in prose, distinct from the file-based v0.2.0-era `tasks/GOV-003-...md`): "Raise an ADR if the change affects Architecture or a layer dependency; otherwise record the decision in the relevant specification revision." This Strategy defines evidence, naming, and process rules only — no architecture or layer-dependency change — confirming a documentation-only ET, not a new ADR, is the correct vehicle.
- **`desktop_app.spec`** (read in full this session): confirms `EXE(..., exclude_binaries=True, name="WAR Pro", ...)` followed by `COLLECT(..., name="WAR Pro")` — onedir semantics, output folder and executable both named `WAR Pro`. Its own header comment states: "the resulting artifact is local verification evidence only, not a committed or released artifact" — this Strategy does not change that boundary.

## 3. Stop-Condition Pre-Check (performed before authorization)

- **Duplicate-strategy check**: `grep -rliE "release artifact.{0,20}checksum|checksum.{0,20}publication strategy" tasks/ adr/ spec/` returns no pre-existing match. **No duplicate exists — not triggered.**
- **Architecture/Requirements/ADR-impact check**: this Strategy defines artifact-identity, freeze-point, naming, and evidence-retention rules only; it changes no GUI framework, packaging mode, or dependency closure, and REQ-12214's Requirement text (RCR-007) is not altered. **Not triggered.**
- **Working-tree check**: `git status --short` shows only the pre-existing `?? wheelhouse/`. No unrelated dirt. **Not triggered.**

## 4. Document ID Selection

`ls tasks/ | grep -oE "^ET-[0-9]+" | sort -u | tail -1` → `ET-067`. `ls tasks/ | grep -oE "^IR-[0-9]+" | sort -u | tail -1` → `IR-093`. Both re-derived fresh this session from the actual repository listing, not assumed. The next legal, unused identifiers are **ET-068** and **IR-094**. Neither collides with any tracked or untracked file in the working tree.

## 5. The Strategy Must Define (fixed scope, not to be narrowed after drafting)

1. Terminology
2. Canonical artifact identity
3. ZIP/EXE relationship
4. Checksum target
5. SHA-256 algorithm
6. Deterministic checksum format
7. Artifact freeze point
8. Build-to-checksum provenance
9. Commit binding
10. `desktop_app.spec` binding
11. Python/PyInstaller binding
12. Artifact filename and version binding
13. Checksum-file naming
14. Checksum verification procedure
15. Evidence retention
16. Publication preparation
17. No-push/no-tag boundary
18. Release-readiness boundary (including the non-equivalence of REQ-12214 engineering completion, RB-4 discharge, RB-10 discharge, RB-9 discharge, and v0.3.0 publication authorization)
19. Stop Conditions
20. Future compatibility and versioning

The full text of each is authored in the Execution Record (§4 "The Strategy"), which becomes this Repository's citable Release Artifact and Checksum Publication Strategy document, in the same role ET-035's and ET-067's own body text serve for their respective governance domains. The Execution Record additionally records six named Strategy Decisions (Canonical Release Artifact, Checksum Coverage, Artifact Identity and Freeze Point, Publication Form, Work Decomposition, Release Gate Relationship) as an explicit decision summary preceding the twenty-item body, so that no release-policy question is left for a future engineering agent to decide ad hoc.

## 6. Authorized File Boundary

Only these three new files may be created:

- `tasks/ET-068-release-artifact-and-checksum-publication-strategy-work-order.md` (this file)
- `tasks/ET-068-release-artifact-and-checksum-publication-strategy-execution-record.md`
- `tasks/IR-094-et-068-release-artifact-and-checksum-publication-strategy-review.md`

No other file may be created or modified. In particular: `desktop_app/**`, `tests/**`, `war_pro/**`, `config/**`, `schemas/**`, `adr/**`, every pre-existing `tasks/*.md` file, `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, `pyproject.toml`, `desktop_app.spec`, `evidence/**`, `wheelhouse/**`, and `.venv/**` are all out of bounds.

## 7. Acceptance Criteria

1. Duplicate-strategy Stop Condition checked and not triggered (§3).
2. Architecture/Requirements/ADR-impact Stop Condition checked and not triggered (§3).
3. Document IDs correctly derived from the actual repository state, not assumed (§4).
4. All twenty required elements (§5) are defined in the Execution Record, each grounded in cited Repository precedent, not invented from preference.
5. All six Strategy Decisions are explicitly resolved, with no release-policy question left for a future engineering agent to decide ad hoc.
6. No Requirements Catalog or Traceability Matrix change.
7. No new Requirement ID or Release Blocker.
8. No claim that REQ-12214 is implemented, or that RB-4, RB-9, or RB-10 is discharged.
9. No build, ZIP, EXE, checksum, tag, or publication action performed.
10. Full regression (`pytest -q`), `pip check`, and `git diff --check` re-run and clean, with any deviation from the pre-existing baseline explained.
11. Authorized File Boundary (§6) respected exactly.
12. Session-level Review (IR-094) produced, explicitly disclosing it is not organization-independent.

## 8. Stop Conditions (for this ET's own execution)

- An identical or materially overlapping Release Artifact and Checksum Publication Strategy document is found to already exist (checked §3 — not found).
- Drafting the Strategy is found to require an Architecture, Requirements Catalog, Traceability Matrix, or ADR change (checked §3 — not required; if this determination changes mid-drafting, halt and report why).
- Any Authorized File Boundary violation.
- Any regression beyond the pre-existing baseline that this Execution Record cannot explain.
- Any drift toward actually building, zipping, hashing, tagging, or publishing a real artifact — this ET is documentation-only.

## 9. Completion Language Restrictions

Permitted: "Release Artifact and Checksum Publication Strategy defined," "governance scope established," "engineering work remains pending." Prohibited, regardless of how complete the Strategy is: "REQ-12214 implemented," "checksum generated," "artifact built," "RB-4 discharged," "RB-9 discharged," "RB-10 discharged," "v0.3.0 release-ready," "v0.3.0 published."

## 10. Commit Policy

Unlike ET-067 (which deferred its commit decision to a later Completion Report), this ET's own governing instruction explicitly authorizes a local commit — containing only this ET's three Authorized-File-Boundary paths — **if and only if** Acceptance Criteria §7 items 1–12 are all met, including a clean Fresh Validation re-run. If any criterion is not met, the Execution Record and IR-094 are still produced, but no commit is made. No push, tag, or GitHub Release action is authorized under any outcome.
