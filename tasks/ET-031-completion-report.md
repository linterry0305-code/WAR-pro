# ET-031 Completion Report — Dependency Security Evidence Strategy

## Status

Closed — IR-026 approved.

## Completed summary

- Defined future vulnerability-evidence governance without running a scan or sending dependency data to a third party.
- Preserved the distinction between hash-pinned installation integrity and current vulnerability evidence.
- Defined permitted scan modes, online disclosure authorization, evidence retention, and narrow scan-completion conditions.

## Added files

- `tasks/ET-031-dependency-security-evidence-strategy.md`
- `tasks/ET-031-completion-report.md`
- `tasks/IR-026-et-031-dependency-security-evidence-strategy-review.md`

## Modified files

- `spec/governance/traceability-matrix.md` — documentation-only ET-031 / IR-026 entry.

## Evidence and validation

| Check | Result |
|---|---|
| Dependency baseline | `requirements-et026.txt`, ADR-0008, ET-026 S1/S2, ET-029, and ET-030 inspected; exact pins/hashes and local untracked wheelhouse policy remain authoritative. |
| Existing policy | ET-026 has historical OSV/GitHub Advisory queries; no current recurring-scan, disclosure-authorization, or retention policy existed. |
| External activity | No scanner installed; no dataset acquired; no service queried; no dependency data disclosed. |
| Full regression | `.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider` — 238 passed in 0.76s. |
| Dependency integrity | `.venv\Scripts\python.exe -m pip check` — No broken requirements found. |
| Whitespace | `git diff --check` — passed. |
| Scope | Documentation and traceability only; no runtime, dependency, wheelhouse, CI, remote, `.gitignore`, schema, test, or code change. |

## Architecture impact

None. ADR-0008 remains authority for the closure. No ADR/RCR is needed because no architecture, requirement, dependency, interface, or implementation changes.

## Backward compatibility

Maintained. Installation behavior, dependency versions, wheelhouse policy, and product contracts are unchanged.

## Risk and open issues

- No current vulnerability scan has been performed.
- No outdated-dependency check is authorized or defined.
- Online scan needs explicit per-run disclosure authorization.
- Offline scan needs an already approved, already available scanner and dataset; acquiring either needs a separate implementation work order.
- No remote/upstream exists, so publication status is not verifiable.
