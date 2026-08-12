# ET-089 — Controlled Test-Runner Environment/Workflow Mitigation Evaluation

| Field | Value |
|---|---|
| Date | 2026-08-12 |
| Authorized baseline | `main` at `c1fd5bb58cbdfd46eb630784fd024465e57fa284` |
| Predecessor | ET-088; IR-145 |
| Scope | Non-destructive pytest execution-environment/workflow evaluation only |

## Objective

Evaluate repository-external, non-mutating ways to obtain a trustworthy full pytest result despite the Python 3.14 / pytest 9.1.1 Windows restricted-DACL interaction documented by ET-088 and independently reviewed by IR-145.

## Authorized candidates

- Baseline: normal repository invocation without `--basetemp`.
- Candidate A: explicit repository-external `--basetemp`.
- Candidate B: repository-external `TEMP`/`TMP` root without explicit `--basetemp`.
- Candidate C: an execution identity/context with access to Python-created `0o700` directories, only if already available without changing the environment. No such context was available in this session.

## Prohibited actions

No `icacls`, `takeown`, ownership/DACL/inheritance/security-descriptor mutation; no pytest/Python patch or version change; no site-packages modification; no product, test, pytest configuration, packaging, dependency, or release change; no ACL bypass, antivirus change, build, checksum, tag, push, publication, or release authorization.

## Evidence rules and stop conditions

Retain exact commands, environment values, paths, stdout/stderr, exit codes, pytest counts, session-finish errors, and post-run path state. A progress bar or partial pass count is not a valid regression result when pytest exits during setup or session finish. Stop after the candidates are materially determined or if a prohibited action would be required.

## Completion requirement

Produce an append-only Execution Record and raw-evidence index. The result must distinguish product/test outcomes from execution-environment failures and state whether a release-preparation retry is eligible.

## Traceability

ET-088; IR-145; ET-087; IR-144; ET-086; ET-085; IR-142; IR-137; RR-004; ADR-0012 D12; RCR-007; REQ-12214; RB-4; RB-9; RB-10; RB-11.
