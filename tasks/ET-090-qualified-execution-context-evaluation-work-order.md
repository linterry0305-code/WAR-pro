# ET-090 Qualified Execution-Context Evaluation for Python 3.14 / Pytest Temporary-Directory Compatibility

| Field | Value |
|---|---|
| Date | 2026-08-12 |
| Predecessor | ET-089; IR-146 |
| Scope | Non-destructive execution-context qualification only |
| Candidate under evaluation | A pre-existing authorized context that can complete the governed pytest lifecycle |

## Objective

Determine whether an available Windows execution context is qualified to run Python 3.14.2 / pytest 9.1.1 full regression for release-validation evidence, given the known restricted-context temporary-directory failure.

## Authorized evaluation

1. Reconstruct repository and Git state.
2. Capture Windows identity, process context, Python/pytest versions, `TEMP`/`TMP`, and temp-root provenance.
3. Run a fresh ordinary temp create/read/list/delete probe.
4. Run the exact governed full regression command in a fresh process and fresh temp state.
5. Repeat only if the context remains safe and the first run completes enough to establish repeatability.
6. Preserve exact stdout/stderr, exit code, timing, pytest counts, session-finish status, and post-run temp state.

## Qualification criteria

A context is qualified only if it demonstrates Windows/Python/pytest parity, no hidden test selection, complete regression summary, zero setup/session-finish `PermissionError` / `WinError 5`, successful temp lifecycle, clean session finish, repeatability, and independently auditable raw evidence.

## Prohibited actions and stop conditions

Do not use `icacls`, `takeown`, ownership or DACL changes, inheritance rewrites, privilege escalation, pytest/Python patching or version changes, product/test/configuration changes, dependency changes, release work, tag/push/publication, or cleanup of inaccessible evidence paths. Stop and report if the context is unavailable, if qualification requires infrastructure authorization, or if any prohibited mutation would be needed.

## Required outputs

- Append-only Execution Record.
- `evidence/et-090/` raw environment, preflight, stdout, stderr, metadata, and post-run evidence.
- Final decision: qualified, qualified with limitations, unqualified, or external qualification required.
- Organization-independent review request before any release-preparation retry.

## Traceability

ET-089; IR-146; ET-088; IR-145; ET-087; IR-144; ET-086; ET-085; IR-142; IR-137; RR-004; ADR-0012 D12; RCR-007; REQ-12214; RB-4; RB-9; RB-10; RB-11.
