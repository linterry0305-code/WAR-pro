# IR-048 - GOV-008 Windows Desktop MVP Architecture Decision Review

| Field | Value |
|---|---|
| Status | Approved with Observation |
| Date | 2026-07-28 |
| Scope | Independent review of GOV-008 / ADR-0012 / RCR-007 and the REQ-12201..12222 registration |
| Reviewer role | Independent Reviewer (distinct from the GOV-008 authoring role) |

## What this review checks

Whether ADR-0012/RCR-007 (a) match the user's explicit Decisions 1-4 exactly, (b) do not expand v0.3.0 scope beyond what the user approved, (c) do not claim `war_pro/` (Knowledge Repository in particular) is integrated, (d) register requirements that are individually testable, (e) state a clear no-network boundary, (f) provide sufficient binary-asset governance for an unsigned release, and (g) do not perform or claim any implementation.

## Decision-conformance check

| User decision | ADR-0012 / RCR-007 text | Match? |
|---|---|---|
| Decision 1 — Raw Records JSON only, full four-stage pipeline mandatory, no partial/skip path | D2; REQ-12205, REQ-12206 | Match |
| Decision 2 — Tkinter only; PySide6/PyQt/wxPython/Kivy/Electron/web/WebView excluded | D3; REQ-12201; Alternatives table | Match |
| Decision 3 — No code signing in v0.3.0; unsigned disclosure, SmartScreen warning, checksum, Windows 11 smoke test, offline scan | D5; REQ-12214, REQ-12215, REQ-12216, REQ-12217 | Match |
| Decision 4 — PyInstaller `--onedir`, not `--onefile`; `WAR-Pro-v0.3.0-windows-x64.zip` candidate format; binary asset governance gate required | D4, D12; REQ-12212 | Match |
| V1/Governed-stack boundary — V1 only; `war_pro/knowledge`, `research`, `data/acquisition.py`, `presentation`, `platform` excluded except by future separate ADR | D1, D6; REQ-12202, REQ-12203, REQ-12218 | Match |

No scope expansion found: neither ADR-0012 nor RCR-007 adds a capability, screen, or data source beyond the user's MVP Scope list. Both documents explicitly disclaim GUI code, packaging-tool installation, and binary creation as out of scope for this registration.

## No false integration claim check

ADR-0012's Consequences section and RCR-007's Non-goals section both state, in near-identical language, that this registration "does not claim v0.3.0 integrates the v0.2.0 Knowledge Repository." REQ-12218 makes this a testable requirement ("no v0.3.0 record SHALL claim integration with the v0.2.0 Knowledge Repository"), not only a narrative statement. **Pass.**

## Requirement testability check

Each of REQ-12201..12222 was read individually. All 22 are phrased as a single SHALL/SHALL NOT statement with a concrete, checkable condition (an import that must not occur, a network call that must not occur, a file-write location, a confirmation dialog, a checksum artifact, a smoke-test outcome, a thread-blocking behavior). None is a vague aspiration. Two are process/evidence requirements rather than code-behavior requirements (REQ-12215 Windows 11 smoke test, REQ-12216 offline security review) — these are testable as "was this activity performed and its record retained," which is consistent with how this Repository already tests process requirements elsewhere (e.g., REQ-12109 release-safe compatibility evidence). **Pass.**

## No-network boundary check

REQ-12203 (no import/execution of `war_pro.data.acquisition`) and REQ-12204 (no outbound network call in any owned code path) are two independent, overlapping requirements — REQ-12203 blocks the one known network-calling module by name; REQ-12204 is broader and would also catch a hypothetical future network call introduced anywhere else in Desktop MVP code. This two-layer phrasing is stronger than relying on either alone. **Pass**, with an **Observation**: neither requirement yet specifies *how* absence of network calls will be verified at implementation time (e.g., a static-analysis check, an import-graph assertion, or a runtime socket-monitoring test). This is appropriately left to the implementation Work Order (the Discovery record's Phase K item 5, "Validation and Error Presentation," or a dedicated test-gate item), not to this registration — but the eventual implementation Work Order should not treat "no network call" as self-evidently satisfied without a concrete verification method.

## Binary-asset governance sufficiency check

ADR-0012 D12 requires a new Release Gate section to exist before any v0.3.0 tag/Release, citing the confirmed v0.1.0/v0.2.0 zero-asset precedent, but explicitly defers the exact checklist wording to the future Release Candidate work. This is **sufficient for a registration-stage document** — it commits the project to closing this gap before publication without prematurely freezing checklist wording this far ahead of implementation. **Approved with Observation**: the Release Candidate work order, when it arrives, must not skip defining that checklist on the assumption ADR-0012 already did so — ADR-0012 only requires that it be defined, not what it says.

## Non-implementation check

`git status --porcelain=v1` (independently re-run) shows only the eight authorized governance files as modified/untracked, plus the pre-existing `?? wheelhouse/`. No `desktop_app/`, no `main.py`, no `.spec` file, no GUI code, and no `pyproject.toml` change exist anywhere in the working tree. `git diff --check` passes with no whitespace errors. The full regression suite (249 tests) passes unchanged, and `pip check` reports no broken requirements — consistent with a Markdown-only governance change touching no executable code.

## GOV-004/GOV-005..007 identifier boundary check

Independently re-verified: `tasks/GOV-004-governance-evidence-chain-reconciliation.md` exists and is unrelated to this work; `GOV-005`, `GOV-006`, `GOV-007` are cited (without standalone files) in `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, and four ADR files for earlier Architecture Milestone A2 / Gate 3 governance. `GOV-008` is confirmed as the first unclaimed identifier in this family. **Pass** — this is a correct, disclosed identifier assignment, not a silent renumbering.

## Findings

**Blocking Findings:** None.

**Non-blocking Observations:**
1. No-network verification method for REQ-12203/12204 is left open to implementation-time definition (see above) — not a defect in this registration, but a reminder for the next Work Order.
2. Binary-asset Release Gate checklist wording remains to be authored later (ADR-0012 D12 requires its existence, not its content) — flagged so it is not mistaken for already complete.

## Decision

```
Approved with Observation
```

## Traceability

GOV-008; ADR-0012 (Accepted); RCR-007 (Approved); DOC-004 v1.10.0; GOV-001 (Traceability Matrix); Desktop App Architecture and Entry-point Discovery (session-provided).
