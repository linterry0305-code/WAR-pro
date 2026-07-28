# GOV-008 - Windows Desktop MVP Architecture Decision and Requirements Registration (Execution Record)

| Field | Value |
|---|---|
| Status | Complete |
| Date | 2026-07-28 |
| Work order | `tasks/GOV-008-windows-desktop-mvp-architecture-decision-and-requirements-registration-work-order.md` |
| Independent review | `tasks/IR-048-gov-008-windows-desktop-mvp-architecture-decision-review.md` — **Approved with Observation** |

## Files created

| File | Purpose |
|---|---|
| `adr/ADR-0012-windows-desktop-mvp-architecture.md` | Architecture Decision: V1 stack, Tkinter, Raw-Records-only mandatory pipeline, PyInstaller onedir, no signing, binary-asset governance requirement |
| `tasks/RCR-007-windows-desktop-mvp-authorization.md` | Authorizes registering REQ-12201..12222 |
| `tasks/GOV-008-windows-desktop-mvp-architecture-decision-and-requirements-registration-work-order.md` | This Work Order's own record |
| `tasks/IR-048-gov-008-windows-desktop-mvp-architecture-decision-review.md` | Independent review |
| `tasks/GOV-008-windows-desktop-mvp-architecture-decision-and-requirements-registration-execution-record.md` | This file |

## Files updated

| File | Change |
|---|---|
| `spec/04-requirements-catalog.md` | Version `1.9.0` → `1.10.0`; added `REQ-12201..12222` row; added a Constraints bullet; added a revision-history entry |
| `spec/governance/traceability-matrix.md` | Added `## GOV-008 - ...` section with a `REQ-12201..12222` matrix row |
| `adr/ADR-INDEX.md` | Added `ADR-0012` row; added a revision-history entry (version `2.5.0`) |

No other file was created, modified, or deleted.

## Document ID correction

The Work Order was requested under the title "GOV-004." `GOV-004` is already a filed, unrelated document (`tasks/GOV-004-governance-evidence-chain-reconciliation.md`), and `GOV-005`/`GOV-006`/`GOV-007` are already cited elsewhere in the Repository (Architecture Milestone A2 / Gate 3 governance, `spec/04-requirements-catalog.md:26`, `spec/governance/traceability-matrix.md:29`, four ADR files) even though none has a standalone file. `GOV-008` is the first unclaimed identifier in this family and is used throughout this record and its companions instead. No existing `GOV-004..007` reference was altered.

## V1 / Governed Stack boundary (recorded per governing instruction)

**In scope for v0.3.0 (V1 stack, `evidence/`, `decision/`, `committee/`, `reports/`):** the sole runtime engine base for the Desktop MVP, per ADR-0012 D1 and REQ-12202.

**Out of scope for v0.3.0 (`war_pro/`):** `war_pro/knowledge` (Knowledge Repository — its data directory is confirmed absent from this checkout), `war_pro/research`, `war_pro/data/acquisition.py` (the Repository's sole network-calling module, explicitly excluded by REQ-12203), `war_pro/presentation`, `war_pro/platform`. No mixed import is authorized except by a future, separately-authorized ADR. No record in this registration claims v0.3.0 integrates the v0.2.0 Knowledge Repository (REQ-12218).

## Validation results

| Check | Result |
|---|---|
| Cross-reference existence (all new files reference only Repository-resident documents: `GOV-004`, `RCR-004`, `ADR-0003`..`ADR-0006`, `ADR-0008`..`ADR-0011`, `ADR-INDEX.md`, `DOC-004`, `GOV-001`) | Pass — every cited path was independently re-opened and confirmed to exist |
| Requirements uniqueness | Pass — `REQ-12201..12222` appears as exactly one catalog row and exactly one traceability-matrix row; `grep` across `spec/` found no duplicate or conflicting range |
| Traceability completeness | Pass — the new `GOV-001` (traceability matrix) section links `REQ-12201..12222` to `RCR-007`, `ADR-0012`, and `IR-048`; the Requirements Catalog links the same range to `RCR-007`/`ADR-0012` |
| Markdown link/path consistency | Pass — no broken relative link or misspelled document ID found in the new/updated files |
| `git diff --check` | Pass, no whitespace errors |
| Full regression (`pytest`) | Pass — 249 passed, 2 pre-existing deprecation warnings unrelated to this change |
| `pip check` | Pass — "No broken requirements found." |

## Non-changes

No Runtime, Contract, Schema, test, or `pyproject.toml` change was made. No `desktop_app/`, `main.py`, `.spec` file, or binary was created. Tkinter and PyInstaller were not installed. No existing engine (`evidence/`, `decision/`, `committee/`, `reports/`, `war_pro/`) was modified. `wheelhouse/` was not entered, listed, read, or modified — confirmed present as `?? wheelhouse/` in `git status --porcelain=v1` before and after this Work Order. No commit, push, tag, or GitHub Release action was performed.

## Commit Status

**Not committed.** This governing instruction did not include a commit phase or commit-message specification (unlike, for example, WO-RL-008's explicit Phase 13 "Commit Creation"), so no `git add`/`git commit` was performed. All eight files above remain as uncommitted working-tree changes (`git status --porcelain=v1` shows them as modified/untracked). Committing them requires a separate, explicit instruction.

## Traceability

GOV-008 (this record); ADR-0012 (Accepted); RCR-007 (Approved); IR-048 (Approved with Observation); DOC-004 v1.10.0; GOV-001 (Traceability Matrix); Desktop App Architecture and Entry-point Discovery (session-provided).
