# ET-105 Python Install Manager Payload-Acquisition Failure Reconstruction and Local Network Configuration Observability Investigation — Work Order

| Field | Value |
|---|---|
| Date | 2026-08-13 |
| Predecessor | ET-103, Git-bound by `69660907dcc9fd964cad32f8991e5f9006cc4d0a` and corrective-reviewed by IR-162 at `5b9f1d13c0e6bf8bda288a6a090d623c22c29ce4` |
| Status | Authorized for execution; execution has not occurred |
| Required execution context | Native, human-executed, normal (non-Administrator) Windows PowerShell 5.1 Context B |
| Review | Organization-Independent Review required after execution evidence is reconciled |

## 1. Objective

Reconstruct the ET-103 payload-acquisition failure and capture current, local-only Context B WinHTTP/proxy/DNS-client/BITS/Python Install Manager configuration evidence. This Work Order shall issue no intentional outbound network request and shall not execute Python Install Manager, materialize a runtime, or modify configuration.

The question is deliberately limited: what does Git-bound ET-103 evidence establish; what explanatory clues do current local Context B configuration observations provide; and which root-cause conclusions remain unsupported?

## 2. Historical baseline and invariants

The historical source of truth is the Git-bound ET-103 Work Order, Execution Record, authoritative `context-b-20260813-093401-364` evidence, retained Manager log, and IR-162. It establishes:

- BITS `WinError 12002`, then WinHTTP `WinError 12007` hostname/address resolution failure;
- Candidate A **Failed**; ET-103 **Stopped / Not Qualified**; Tcl/Tk **Not executed**;
- successful local release-manifest parsing and package selection before ZIP acquisition failed;
- no target runtime, Registry, PATH, or protected historical-tree mutation.

No current observation may revise those facts. Current configuration may be described only as consistent with, inconsistent with, an explanatory candidate for, or insufficient evidence about the historical event. Correlation is not causation.

## 3. Preconditions

Capture repository root, branch, HEAD, parent, subject, `origin/main` relation, tags/worktrees as available, `git status --short`, tracked staged/unstaged diffs, untracked state, and `git diff --check`. Stop before observations if the root is not `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill`, branch is not `main`, HEAD is not `5b9f1d13c0e6bf8bda288a6a090d623c22c29ce4`, tracked drift exists, or `git diff --check` fails.

Verify the retained Manager log SHA-256 is `432106581BF63116C6535995FB89045865C99BAA944BA6E13F21D9789A56243E`. Stop if it differs or the source evidence cannot be read.

## 4. Allowed observations

Only the supplied Context B helper's command allowlist is permitted:

| Area | Permitted local-only observation |
|---|---|
| WinHTTP | `netsh winhttp show proxy` |
| Proxy | process proxy-related environment variables; read-only user Internet Settings representation |
| DNS client | `ipconfig /all`, `ipconfig /displaydns`, adapter/resolver configuration, hosts-file metadata/content |
| BITS | local service state/configuration via `sc query bits` and read-only service metadata |
| Manager | local Appx package identity and readable Manager configuration-file metadata/content; no Manager executable invocation |

The helper records every command, timestamp, exit code, stdout, and stderr. A denied or unavailable local read is evidence of insufficient observability, not permission to change the system.

## 5. Absolute exclusions

Do not issue DNS, HTTP, TLS, TCP, BITS, WinHTTP, or other outbound network activity. This specifically excludes `Resolve-DnsName`, `nslookup`, `ping`, `Test-NetConnection`, `Invoke-WebRequest`, `curl`, `wget`, Python network code, and any endpoint probe.

Do not run `pymanager`, `py`, `python`, `--download`, `install`, `--source`, or `--target`; download or materialize any payload; create or mutate BITS jobs; modify proxy, DNS, hosts, Registry, PATH, certificates, firewall, or elevation state; import/use Tcl/Tk; delete/reset/clean/remediate; stage, commit, push, tag, or release.

ET-104 remains excluded: it retains the conditional Tcl/Tk-successor meaning defined by ET-103 and this Work Order neither qualifies nor allocates it.

## 6. Evidence and classifications

Create append-only evidence only beneath `evidence/et-105/<UTC-run-id>/`. Retain context identity, PowerShell version, non-admin status, repository baseline including resolved Git executable provenance, separately scoped precondition/baseline command records and ET-105 observation-process allowlist, local observations, historical-log hash binding, and `outboundNetworkRequestsIntentionallyIssued = false`.

The highest permitted classifications are `LOCAL_CONFIGURATION_EVIDENCE_COMPLETE`, `LOCAL_CONFIGURATION_GATE_FAILED`, `BASELINE_GATE_FAILED`, `IDENTITY_GATE_FAILED`, or `OBSERVABILITY_EVIDENCE_INSUFFICIENT`. `LOCAL_CONFIGURATION_EVIDENCE_COMPLETE` requires every required observation to return exit code zero; a required observation failure produces `OBSERVABILITY_EVIDENCE_INSUFFICIENT` with failed-observation names and success/count fields. The helper must not declare any DNS/proxy root cause, Windows/Python Manager/Python.org defect, Candidate A qualification or permanent failure, or Tcl/Tk result.

## 7. Stop conditions and follow-up boundary

Stop without remediation if any baseline, identity, non-admin, retained-log, allowlist, or append-only-evidence gate fails; if any proposed command cannot be proven local-only; or if an observation would require a network request or system write.

After execution, reconcile evidence and obtain Organization-Independent Review. Only a subsequent separately authorized Work Order and review may consider an offline-index mechanism investigation or any renewed materialization decision. Tcl/Tk remains blocked until a separately authorized isolated runtime has successfully materialized.
