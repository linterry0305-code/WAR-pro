# ET-067 — Security Asset Lifecycle Strategy (Work Order)

| Field | Value |
|---|---|
| Status | Authorized |
| Work type | Governance / Security Asset Lifecycle Strategy |
| Scope | Documentation and evidence-policy definition only |
| Repository baseline | HEAD `9d6dd9cf71b63bd033131ce73e207433bddf6de1` |
| Review package | IR-089 |
| Precedent basis | ET-031, ET-035 (documentation-only governance-strategy ETs); ET-033/ET-034 (acquisition/revalidation procedure); ET-037 (the gap this ET closes); ET-066/IR-088 (the incident that exposed the gap) |

## 1. Objective and Boundary

Define a reusable, repeatable, tool-and-database-version-independent **Security Asset Lifecycle Strategy** governing how an offline security-scanning toolchain (currently: Grype, Syft, and a Grype vulnerability database) is acquired, verified, stored, reused, refreshed, replaced, and retired in this Repository.

This ET does **not**: execute a security scan; download, install, update, or replace any tool or database; modify `desktop_app/`, `tests/`, `adr/`, `pyproject.toml`, `wheelhouse/`, `.venv/`, or any external asset store; modify `spec/04-requirements-catalog.md` or `spec/governance/traceability-matrix.md`; add a new Requirement ID; add a new Release Blocker; discharge REQ-12216, RB-6, RB-7, or RB-10; or declare v0.3.0 release-ready.

## 2. Governing Precedent (re-verified this session, not assumed)

- **ET-031** ("Dependency Security Evidence Strategy," Closed — IR-026): established that this Repository uses a documentation-only ET, self-declared Work type "Governance," to define scan-scope, permitted modes, authorization boundary, evidence retention, and completion language — with no code, architecture, or requirement change.
- **ET-035** ("Dependency Freshness Governance Strategy," Closed — IR-030): the direct structural twin of this ET, for a different evidence domain (package-version freshness rather than tool/DB lifecycle). Confirms the same pattern is reusable for a second, distinct governance need.
- **ET-033** (Closed — IR-028) / **ET-034** (Closed — IR-029): establish the actual acquisition and revalidation procedure (Product-Owner authorization, official-publisher checksum verification, hash re-verification before reuse, offline-mode environment variables) that this Strategy generalizes into reusable rules.
- **ET-037** (Closed — IR-032): explicitly flagged, in its own text, that "the database can become stale; future refreshes require the then-applicable authorization and governance process" — and no subsequent document ever defined that process. This ET closes that named, open gap.
- **ET-066 / IR-088** (this session, prior turns — Stopped, not Closed): the first attempt to reuse the ET-033 assets after a meaningful time gap. It surfaced, in practice, the exact ambiguity this Strategy resolves: whether a scanning tool's own internal freshness opinion (`grype db status` → `valid:false`) is Repository policy or merely tool policy, and what a Repository-level Reuse/Refresh rule should be.
- **GOV-003** (`spec/governance/requirement-change-process.md`): "Raise an ADR if the change affects Architecture or a layer dependency; otherwise record the decision in the relevant specification revision." This Strategy touches neither the product's architecture nor a layer dependency — confirming an ADR is not the correct vehicle, and a documentation-only ET is.
- **ADR-0012 / RCR-007**: the origin of REQ-12216 (the offline-scan obligation this Strategy's future use ultimately serves) and of the seven-package packaging-time closure this Strategy's Reuse/Refresh rules were first tested against (via ET-062/ET-066). Neither is amended or cited as requiring amendment by this ET.

## 3. Stop-Condition Pre-Check (performed before authorization)

- **Duplicate-strategy check**: `grep -rlniE "security asset lifecycle" tasks/ adr/ spec/` returns no pre-existing match other than this session's own prior read-only analysis (not a repository file). **No duplicate exists — not triggered.**
- **Architecture/Requirements/ADR-impact check**: this Strategy defines process/evidence rules only; it prescribes no GUI framework, packaging mode, dependency-closure, or interface change, and requires no new Requirement ID or Release Blocker. **Not triggered.**
- **Working-tree check**: `git status --short` shows only the pre-existing `?? wheelhouse/` and this session's own prior, uncommitted ET-066/IR-088 files. **No unrelated dirt — not triggered.**

## 4. Document ID Selection

`ls tasks/ | grep -oE "^ET-[0-9]+" | sort -u` shows the highest existing ET identifier is `ET-066` (this session's own prior, uncommitted Work Order/Execution Record). `ls tasks/ | grep -oE "^IR-[0-9]+"` shows the highest existing IR identifier is `IR-088` (this session's own prior, uncommitted review). The next legal, unused identifiers are **ET-067** and **IR-089**. Neither collides with any committed or uncommitted file in the working tree.

## 5. The Strategy Must Define (fixed scope, not to be narrowed after drafting)

1. Asset Acquisition
2. Asset Verification
3. Asset Integrity Verification
4. Asset Storage
5. Asset Reuse
6. Reuse Authorization
7. Refresh Trigger
8. Refresh Authorization
9. Refresh Execution
10. Replacement
11. Retirement
12. Evidence Requirements
13. Hash Verification Rules
14. Offline Requirements
15. Tool-version Independence
16. DB-version Independence
17. Completion Language
18. Stop Conditions
19. Future Compatibility
20. Relationship with REQ-12216, RB-6, RB-7, RB-10

The full text of each is authored in the Execution Record (§ "The Strategy"), which becomes this Repository's citable Security Asset Lifecycle Strategy document, in the same role ET-035's own body text serves for freshness policy.

## 6. Authorized File Boundary

Only these three new files may be created:

- `tasks/ET-067-security-asset-lifecycle-strategy-work-order.md` (this file)
- `tasks/ET-067-security-asset-lifecycle-strategy-execution-record.md`
- `tasks/IR-089-et-067-security-asset-lifecycle-strategy-review.md`

No other file may be created or modified. In particular: `desktop_app/**`, `tests/**`, `adr/**`, `schemas/**`, `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, `pyproject.toml`, every pre-existing ET/GOV/IR/ADR/RCR file, `docs/**`, `war_pro/**`, `config/**`, `desktop_app.spec`, `wheelhouse/**`, `.venv/**`, `evidence/**` (this ET produces no scan evidence, matching ET-031/035's own precedent of producing none), and the external Grype/Syft/DB asset store are all out of bounds.

## 7. Acceptance Criteria

1. Duplicate-strategy Stop Condition checked and not triggered (§3).
2. Architecture/Requirements/ADR-impact Stop Condition checked and not triggered (§3).
3. Document IDs correctly derived from the actual repository state, not assumed (§4).
4. All twenty required elements (§5) are defined in the Execution Record, each grounded in cited Repository precedent, not invented from preference.
5. No Requirements Catalog or Traceability Matrix change.
6. No new Requirement ID or Release Blocker.
7. No claim that REQ-12216, RB-6, RB-7, or RB-10 is implemented, advanced, or discharged.
8. Full regression (`pytest -q`), `pip check`, and `git diff --check` re-run and clean, with any deviation from the pre-existing baseline explained.
9. Authorized File Boundary (§6) respected exactly.
10. Session-level Review (IR-089) produced, explicitly disclosing it is not organization-independent.
11. No commit made as part of this ET's own execution (commit remains a separate, later decision).

## 8. Stop Conditions (for this ET's own execution)

- An identical or materially overlapping Security Asset Lifecycle Strategy document is found to already exist (checked §3 — not found).
- Drafting the Strategy is found to require an Architecture, Requirements Catalog, Traceability Matrix, or ADR change (checked §3 — not required; if this determination changes mid-drafting, halt and report why, per the Mission's own instruction).
- Any Authorized File Boundary violation.
- Any regression beyond the pre-existing baseline that this Execution Record cannot explain.

## 9. Completion Language Restrictions

Permitted: "Security Asset Lifecycle Strategy defined," "reusable governance process established," "ET-037's flagged gap closed at the policy level." Prohibited, regardless of how complete the Strategy is: "REQ-12216 implemented," "RB-6/RB-7/RB-10 discharged," "v0.3.0 release-ready," "security review completed," "SBOM produced," "scan completed" — this ET performs no scan and produces no scan evidence.

## 10. Commit Policy

No commit is made by this ET's own execution. A commit recommendation is offered only in the Completion Report, for the requester's own decision.
