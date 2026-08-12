# ET-085 — Controlled Windows Pytest Basetemp / ACL Revalidation of the ET-083 Stop Condition (Work Order)

| Field | Value |
|---|---|
| Date | 2026-08-12 |
| Authorized source baseline | `C = 9eecda3896528c8c878d922cbc66b6cad4a2c8e8` |
| Scope | Controlled diagnostic validation only |

## Objective

Revalidate the ET-083 Windows pytest temporary-directory stop condition without changing product, test, packaging, pytest configuration, ownership, or ACL state. Hold candidate `C` fixed as a quarantined diagnostic baseline only, and distinguish product-test evidence from temporary-directory cleanup evidence.

## Authorized actions

1. Freshly reconstruct repository, Git, prior ET/IR, and Python/pytest facts.
2. Create a detached, repository-external worktree at `C` for test execution only.
3. Use two unique repository-external `--basetemp` locations: Path A under `C:\tmp`, and Path B under the active user's standard Windows temporary directory.
4. Before each run, record directory existence, owner/ACL facts, and create/write/read/delete probe results.
5. Run the complete root pytest suite, with `-p no:cacheprovider` and no test-selection filters, once for each path.
6. Record test outcomes and cleanup outcomes separately; inspect only the exact temporary paths created by this work order and clean only those paths.
7. Add this Work Order and its Execution Record as append-only governance evidence.

## Explicit exclusions

This work order does not authorize product, test, fixture, pytest-configuration, packaging, version, build, ZIP, checksum, security-scan, release-note, release-declaration, RR-005, blocker, requirement, tag, push, publication, or release-authorization changes. It does not authorize `icacls` grants, ownership changes, `takeown`, inherited-permission rewrites, or any other ACL remediation.

## Evidence rules

- Candidate `C` is a diagnostic source baseline, not an accepted release candidate.
- The ET-084 quarantined ZIP remains quarantined and is not used or modified.
- A pytest assertion/test result must not be conflated with a cleanup or access observation.
- IR-137 remains append-only historical review evidence. ET-085 may classify fresh observations but cannot rewrite IR-137.
- Any result requires a subsequent organization-independent review before an ET-083 retry decision.

## Completion criteria

The Execution Record must state the Git baseline; source used; Windows, Python, pytest, user, and ACL facts; exact commands; collection/pass/fail/skip/warning counts; assertion/collection/test/cleanup/PermissionError findings; post-run temporary-directory state; manual-cleanup result; reproducibility classification; ET-083 implication; and the exact recommended next work order.

## Traceability

ET-084; IR-141; ET-082-R1; IR-140; ET-080; IR-137; ET-077; IR-131; RR-004; RB-4; RB-9; RB-10; RB-11; REQ-12214.
