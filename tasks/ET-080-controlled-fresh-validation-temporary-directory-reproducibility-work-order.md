# ET-080 — Controlled Fresh-Validation / Temporary-Directory Reproducibility (Work Order)

| Field | Value |
|---|---|
| Status | Authorized and executed |
| Date | 2026-08-11 |
| Authorization | ChatGPT Governance Approval — IR-136 / ET-079 |
| Objective | Reproduce and classify RR-004's external pytest temporary-directory cleanup observation without changing the product, tests, access controls, or release state. |
| Baseline | `main` at `5b4b3f6ade39b734ddf04182209258076c3bcf35`; `main` is ahead of `origin/main` by 94 and behind by 0; `wheelhouse/` was the sole pre-existing untracked content. |

## Scope

- Create a new repository-external controlled `--basetemp` for each attempt.
- Perform a create/read/write/remove probe before pytest.
- Run the unfiltered root pytest suite and `pip check`.
- Verify cleanup and repeat with a second new directory.
- Record the actual result and classify environment failures separately from collection or assertion failures.

## Boundaries

This Work Order does not authorize production remediation, test modification, ACL modification, version changes, release notes or declarations, blocker discharge, REQ-12214 promotion, push, tag, GitHub Release, publication, or release authorization. A product assertion failure would be recorded and not remediated in this cycle.

## Acceptance Criteria

1. Each selected base is newly created, outside the repository, and passes a read/write/remove probe.
2. Each unfiltered pytest attempt has its actual exit result and failure boundary recorded.
3. `pip check` is recorded.
4. All controlled temporary directories are verified absent after the cycle, without an ACL change.
5. The result makes no Release Blocker, REQ-12214, or release-state claim.

## Traceability

IR-136; ET-079; RR-004; IR-134; ET-077; IR-131; `spec/governance/release-readiness-checklist.md` Sections D/E; `pyproject.toml`.
