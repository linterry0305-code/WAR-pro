# GOV-008 - Windows Desktop MVP Architecture Decision and Requirements Registration (Work Order)

| Field | Value |
|---|---|
| Status | Executed — see GOV-008 execution record |
| Date | 2026-07-28 |
| Scope | Register the v0.3.0 Windows Desktop MVP architecture decision and its requirement/traceability baseline. Governance only; no implementation. |
| Baseline inspected | `HEAD = e8e906ec94ffb15f0606f0400c67a2b3685e8c35` (tag `v0.2.0`); `origin/main` at the same commit; working tree contains only `?? wheelhouse/` at start |
| Prior input | Desktop App Architecture and Entry-point Discovery (session-provided; Final Decision "Ready with Observations") |

## Note on Document ID assignment

This Work Order was requested under the title "GOV-004". A pre-flight check found that `GOV-004` already exists as a filed Repository document (`tasks/GOV-004-governance-evidence-chain-reconciliation.md`, an unrelated Knowledge Repository governance-chain reconciliation). A further check found that `GOV-005`, `GOV-006`, and `GOV-007` are also already claimed — cited (without a standalone file, the same "cited but not filed" pattern GOV-004 itself documents for `IR-040`/`IR-042`/`IR-042-A`) in `spec/04-requirements-catalog.md`, `spec/governance/traceability-matrix.md`, `adr/ADR-0003-...md`, `adr/ADR-0004-...md`, `adr/ADR-0005-...md`, and `adr/ADR-0006-...md` in connection with earlier Architecture Milestone A2 / Gate 3 review-package governance. The first unclaimed `GOV-0XX` identifier is **`GOV-008`**, which this Work Order and its execution record use instead. No historical `GOV-004..007` reference was rewritten, reused, or reinterpreted.

## Purpose

1. Formally decide the v0.3.0 Desktop MVP architecture (GUI toolkit, engine-stack reuse, input mode, packaging format, signing posture) per the user's explicit Decisions 1-4.
2. Register the resulting requirement baseline (REQ-12201..12222) in `spec/04-requirements-catalog.md` and `spec/governance/traceability-matrix.md`.
3. Explicitly and durably record the boundary between the V1 stack (in scope) and the `war_pro/` Governed stack (out of scope for v0.3.0).
4. Produce an independent review of this registration.

## Authorized file scope

| File | Action |
|---|---|
| `adr/ADR-0012-windows-desktop-mvp-architecture.md` | Create |
| `adr/ADR-INDEX.md` | Update — add ADR-0012 row and revision-history entry |
| `tasks/RCR-007-windows-desktop-mvp-authorization.md` | Create |
| `spec/04-requirements-catalog.md` | Update — add REQ-12201..12222 row, version 1.9.0 → 1.10.0, Constraints bullet, revision-history entry |
| `spec/governance/traceability-matrix.md` | Update — add GOV-008 section and REQ-12201..12222 matrix row |
| `tasks/GOV-008-windows-desktop-mvp-architecture-decision-and-requirements-registration-work-order.md` | Create (this file) |
| `tasks/GOV-008-windows-desktop-mvp-architecture-decision-and-requirements-registration-execution-record.md` | Create |
| `tasks/IR-048-gov-008-windows-desktop-mvp-architecture-decision-review.md` | Create |

No other file is authorized for creation or modification by this Work Order.

## Explicit prohibitions (restated from the governing instruction)

No Tkinter/PyInstaller installation; no GUI code; no `desktop_app/`; no `main.py`; no `.spec` file; no binary; no Runtime/engine modification; no `pyproject.toml` dependency change; no entry into or expansion of `wheelhouse/`; no push; no tag; no Release; no second Work Order created by this record.

## Traceability

Desktop App Architecture and Entry-point Discovery (session-provided); ADR-0012; RCR-007; DOC-004 v1.10.0; GOV-001 (Traceability Matrix); GOV-003; GOV-004 (distinguished, not reused).
