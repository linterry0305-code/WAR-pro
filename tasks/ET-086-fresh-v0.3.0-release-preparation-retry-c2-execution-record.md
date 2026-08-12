# ET-086 — Fresh v0.3.0 Release-Preparation Retry with New Candidate C2 (Execution Record)

| Field | Value |
|---|---|
| Work Order | `tasks/ET-086-fresh-v0.3.0-release-preparation-retry-c2-work-order.md` |
| Date | 2026-08-12 |
| Status | **Stopped — regression environment stop condition triggered; organization-independent review pending** |

## 1. Authorization and preflight

IR-142 (`aa66db3fac0a5b336a8b96c4fca980ea8b6029c7`) approved ET-085 with observation and recommended a separately authorized fresh C2 retry. ET-083 remains **Aborted — release-preparation objective incomplete**. Historical C (`9eecda3896528c8c878d922cbc66b6cad4a2c8e8`) and the ET-083 ZIP remain quarantined historical/diagnostic evidence and are not inputs to this execution.

Before C2, the repository was on `main` at `aa66db3`, with `origin/main` at `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`, 107 ahead / 0 behind, one worktree, local and remote tags `v0.1.0` and `v0.2.0` only, no tracked drift, and clean working-tree/cached `git diff --check`. `wheelhouse/` was the sole pre-existing, intentionally visible, untracked local dependency artifact and was not changed or staged.

The Work Order was created before substantive execution, its ID was confirmed non-colliding, and it was committed as C2:

| Item | Value |
|---|---|
| C2 SHA | `32375d8c2019523c90621f8af3ff6f685e3d5ef7` |
| Parent | `aa66db3fac0a5b336a8b96c4fca980ea8b6029c7` |
| Subject | `docs(et-086): authorize fresh c2 preparation` |
| Tree | `8f00f3eb5a9a57207a1bf80409e45ee5c5a837ef` |
| Changed files | This Work Order only |
| Version state | `pyproject.toml` version `0.3.0` |

C2 is not an empty commit: it adds the authoritative fresh-retry scope, sequence, boundaries, and stop conditions. It neither amends nor reclassifies C and contains no artifact hash, E2 SHA, tag, publication, or post-publication fact.

Immediately after C2, the branch remained `main`, tags remained unchanged, `origin/main` remained unchanged, and there was no staged or unstaged tracked drift. The only status entry was `?? wheelhouse/`. The C2 worktree is therefore the exact clean build source.

## 2. Historical and governance boundaries

Fresh reads covered ET-082 / IR-139, ET-082-R1 / IR-140, ET-084 / IR-141, ET-085 / IR-142, IR-137, RR-004, RCR-007, ADR-0012 D12, the Requirements Catalog, Traceability Matrix, and Release Readiness Checklist. RB-4, RB-9, RB-10, and RB-11 remain Standing; REQ-12214 remains `implemented (engineering-complete), release-unverified`; RR-005 must not be created.

The current candidate may generate local/publication-ready checksum evidence only. It cannot treat local evidence as a published checksum, discharge a blocker, promote a requirement, establish readiness, authorize a tag/push/publication, or resolve the published-checksum ↔ readiness/authorization/publication circularity.

## 3. Execution log

### 3.1 Fresh regression validation — STOP CONDITION

Before pytest, the unique repository-external base `C:\\tmp\\et086-c2-32375d8-regression` did not exist. It was created, passed a create/write/read/delete probe (`et086-access-ok`), and was supplied through the exact root-level command:

```text
.venv\\Scripts\\python.exe -m pytest -q -p no:cacheprovider --basetemp C:\\tmp\\et086-c2-32375d8-regression
```

The run reached 100% test-progress display, but did not produce a normal terminal pytest summary. At session finish, pytest 9.1.1 raised:

```text
PermissionError: [WinError 5] Access is denied: 'C:\\tmp\\et086-c2-32375d8-regression'
```

The traceback identifies `_pytest.tmpdir.pytest_sessionfinish()` calling `cleanup_dead_symlinks(basetemp)`, which then failed at `pathlib.Path.iterdir()` / `os.scandir()`. The process exited `1`. The resulting base could not be enumerated by PowerShell because access was denied. No assertion-failure, collection-failure, test-error, or normal passed/skipped/warning totals are supportably available from this terminated run; they must not be inferred from progress markers.

This is a new ET-086 `PermissionError` / `WinError 5` stop condition. Per the Work Order, no ACL or ownership change, cleanup workaround, rerun, product/test remediation, build, packaging validation, security scan, checksum generation, Release Notes, Release Declaration, E2, tag, push, RR-005, blocker disposition, requirement promotion, publication, or release authorization was performed after the failure. The inaccessible named base is left untouched; no destructive or permission-changing action is authorized.

## 4. Final disposition

ET-086 cannot establish a fresh clean regression gate, create a fresh artifact, or complete release-preparation evidence. C2 remains a valid immutable Work-Order/source identity but has no successful build/artifact chain. ET-083 remains **Aborted — release-preparation objective incomplete**; C and the ET-083 ZIP remain quarantined historical evidence; no status is retroactively changed.

RB-4, RB-9, RB-10, and RB-11 remain Standing. REQ-12214 remains `implemented (engineering-complete), release-unverified`. RR-005 is not created. The published-checksum governance issue remains unresolved and was not reached by this execution.

The sole recommended next action is a **new, separately authorized organization-independent review of this ET-086 stopped execution**. It must decide the status and any future environment-investigation authorization; this executor neither authorizes nor creates that next Work Order.
