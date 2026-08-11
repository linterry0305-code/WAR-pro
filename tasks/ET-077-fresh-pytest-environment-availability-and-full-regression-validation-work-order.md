# ET-077 — Fresh Pytest Environment Availability and Full Regression Validation (Work Order)

| Field | Value |
|---|---|
| Status | Authorized |
| Date | 2026-08-11 |
| Objective | Re-establish fresh full-regression evidence using a controlled pytest temporary directory. |
| Baseline | `main` at `9138c96883235c9a6d01ee7f63f4a27b6a4d1477`; `origin/main` 87 commits behind; tags `v0.1.0`, `v0.2.0`; `wheelhouse/` is pre-existing untracked content. |

## Scope

- Reconstruct the Repository/Git/worktree baseline.
- Diagnose the prior pytest temporary-directory access failure.
- Create, probe, use, and clean a controlled pytest `--basetemp` directory.
- Run full pytest and `pip check`; retain command, exit-code, summary, and cleanup evidence.

## Boundaries

This is fresh regression-evidence work only. It does not change RB-4, RB-9, RB-10, RB-11, REQ-12214, version metadata, release notes, artifacts, tags, remotes, publication, or the RR-003 Gate Decision. If a genuine product/test assertion defect is found, record it and stop; do not remediate it here. No ACL change is authorized.

## Acceptance Criteria

1. The selected temporary path is explicit, controlled, outside the Repository source tree, and verified for creation, read/write access, and cleanup.
2. Full pytest runs with `--basetemp=<selected path>` and has its actual exit code and summary recorded.
3. `pip check` is re-run and recorded.
4. Any failure is classified as environment/setup, collection, assertion, test error, timeout, permission, or another reproducible cause.
5. All temporary content created by this cycle is removed; no ACL is modified.

## Traceability

RR-003 §2(D/E), §6; IR-127 §9; IR-129 §6; `spec/governance/release-readiness-checklist.md` Sections D/E.
