# IR-163 Organization-Independent Review of ET-106 Pre-Observation Git-Baseline Corrective Sub-Cycle

| Field | Result |
|---|---|
| Date | 2026-08-15 |
| Reviewed scope | ET-106 Work Order, Execution Record, ET-105 Attempt-4 amendment, ET-105 Work Order/Execution Record, and the two ET-105 helpers present in this working tree |
| Review method | Fresh repository reconstruction, read-only document/source inspection, SHA-256/BOM verification, and Windows PowerShell 5.1 parse-only validation |
| Formal verdict | **Rejected** |
| Reason for verdict | The ET-106 reviewed object is entirely untracked and therefore cannot be reconstructed from a Git object. |
| Attempt 5 | Not authorized; not executed by this review. |

## 1. Organization-independence gate

The reviewer answers **No** to each applicable gate: participation in the ET-106 Work Order; corrective implementation; ET-106 Execution Record; ET-105 Attempt-4 forensic/remediation design; the current correction of either ET-105 helper; and any shared session/transcript continuity for those activities. The review proceeds as an organization-independent repository-governance review. It does not attest legal or corporate separation beyond that scope.

## 2. Fresh repository baseline

Fresh inspection found repository root `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill`, branch `main`, HEAD `5b9f1d13c0e6bf8bda288a6a090d623c22c29ce4`, parent `69660907dcc9fd964cad32f8991e5f9006cc4d0a`, and subject `docs(ir-162): correct et-103 reviewed-object binding`. `origin/main` is `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; the checked-out branch is behind `0` and ahead `136`. No tag contains HEAD and the sole worktree is this repository on `main`.

There are no staged or tracked-unstaged changes, and `git diff --check` passes. There are 37 pre-existing untracked entries, including `tasks/ET-105*`, `tasks/ET-106*`, and `evidence/et-105/`. No safe attribution can turn those untracked entries into tracked review evidence; however, they are not tracked drift and therefore did not trigger the Work Order's tracked-drift stop condition.

## 3. Reviewed-object binding and governance authority

The reviewed ET-106 Work Order and Execution Record, the ET-105 amendment and records, both helpers, and the available static-safety reviews are all absent from `HEAD` (`git ls-files` returns no `tasks/ET-105*`, `tasks/ET-106*`, or `evidence/et-105/*` files). Accordingly, a reviewer supplied only current `HEAD` cannot reconstruct ET-106's authority, implementation, stated execution, source hashes, or regression claims.

This conflicts with the immediately preceding corrective precedent, IR-162, which records that Git-bound source and evidence are necessary for a supplied reviewer to reconstruct the formal scope and evidence without current untracked files. ET-106's stated narrow authority is otherwise appropriate: it limits work to the pre-observation Git baseline runner, static validation, and a separate diagnostic; it excludes observation, Python Install Manager, Candidate A, Tcl/Tk, network activity, configuration mutation, evidence creation, staging, commit, push, tag, and release. It also requires organization-independent review before any separately authorized Attempt 5.

## 4. Local source integrity inspection

The untracked local files match the hashes recorded in the ET-106 Execution Record:

| Object | SHA-256 | Encoding |
|---|---|---|
| `evidence/et-105/run-native-context-b-local-configuration-observation.ps1` | `CF5BD66A1780FB58EBEA362D9805993FB8B7D0D53F6AC534BBBBAB6B86593A41` | UTF-8 with BOM (`EF-BB-BF`) |
| `evidence/et-105/run-native-context-b-pre-observation-diagnostic.ps1` | `7EF5C51DCFADBFED4F86E3A872CEFCF12A1DAB67F09E4047A90A3FD4B68965F4` | UTF-8 with BOM (`EF-BB-BF`) |

Both files parse with zero errors under Windows PowerShell Desktop 5.1.26100.9168. This is a parse-only validation, not a diagnostic or ET-105 observation execution.

## 5. Helper review findings

### Main helper

The locally inspected main helper deterministically resolves `git.exe` by enumerating `Application` candidates, selecting the first command-resolution result, requiring a non-empty scalar string without CR/LF/quotes, canonicalizing it, and checking that the resolved leaf exists. Its Git runner permits only a fixed exact-vector baseline allowlist. It sets `ProcessStartInfo.FileName`, exact joined fixed arguments, and an explicit canonical `WorkingDirectory`; uses `UseShellExecute = false`; redirects stdout/stderr; decodes both as UTF-8; starts both `ReadToEndAsync` reads before waiting; and retains exit code plus stdout, stderr, and exception telemetry. A nonzero result is thrown with the complete serialized child record.

The bootstrap use of the fixed expected root is bounded: it verifies/canonicalizes that directory only to establish the child context, then independently obtains `git rev-parse --show-toplevel` and canonical-compares the result. That is not an unreasonable circular trust. The helper's later observation scope remains the pre-existing local-only allowlist; this review found no Candidate A, Python Manager invocation, Tcl/Tk, network-remediation, release, or governance-expansion behavior in the reviewed correction.

### Diagnostic helper

The local diagnostic has the same fixed Git-command vector, scalar executable handling, explicit working directory, redirected UTF-8 concurrent stream capture, exit-code retention, and exception capture. Its failure-path regression starts the already allowlisted `git rev-parse --show-toplevel` from `%SystemRoot%`, checks for a nonzero exit, and requires `filePath`, `arguments`, `workingDirectory`, `exitCode`, `stdout`, `stderr`, `exceptionType`, and `exceptionMessage`. Its success path invokes the fixed vector from the expected canonical repository directory and compares the canonical root.

The diagnostic source contains only console JSON output and read-only identity/path/Git/log-hash/collision inspection. It creates no evidence directory, does not invoke an ET-105 observation, and contains no network, Manager, Python, Candidate A, Tcl/Tk, or system-modification operation. The existing ET-106 Execution Record reports a successful Human Context B diagnostic and a real exit-128 failure regression, but no machine-readable raw diagnostic transcript is present among the reviewed untracked files. That limits independent replay of the stated run result; it does not contradict the source-level failure-path control.

## 6. Root-cause-language assessment

| Classification | Assessment |
|---|---|
| Proven | Attempt 4's helper source lacked explicit child `WorkingDirectory` and complete child-failure telemetry. |
| Strongly supported | Explicit canonical `WorkingDirectory` and full telemetry are appropriate corrective robustness/observability controls; the local diagnostic source supplies success and failure regression logic. |
| Plausible | The omitted working directory may have contributed to Attempt 4. |
| Unsupported | That omission caused Attempt 4; any network/proxy/DNS cause; Candidate A qualification/failure consequence; or a Tcl/Tk conclusion. |

The ET-105 amendment and ET-106 record preserve this distinction. They do not treat `Attempt 4 = WorkingDirectory defect` as proven.

## 7. Scope and regression assessment

The local code and documents preserve ET-105 observation semantics: no ET-105 observation was run in this review, and the ET-106 correction does not add observation commands or authorize evidence creation. No outbound network request, Python Install Manager action, Candidate A/offline-index work, Tcl/Tk action, configuration modification, push, tag, release, or Attempt 5 occurred.

Success- and failure-path controls are present in the local diagnostic source, and the Execution Record claims they completed in the required human context. Because ET-106 and the claimed regression evidence are not Git-bound, the controls cannot be independently reconstructed to the project's stated Git-evidence standard.

## 8. Findings and decision

**Finding 1 (blocking):** ET-106's Work Order, Execution Record, both helper sources, and associated reviews are untracked. The current Git object contains none of them.

**Finding 2 (observation):** The static-safety review files still state earlier byte lengths and SHA-256 values, rather than the final hashes recorded by the ET-106 Execution Record. This does not alter the verified current helper hashes, but it weakens artifact consistency.

**Formal verdict: Rejected.** The rejection is solely a governance/evidence-binding failure, not a finding that the inspected corrective code is unsafe or out of scope. A compliant future review requires a separately authorized Git-binding/closure step that captures the exact ET-106 reviewed object and any relied-on regression evidence, followed by a fresh organization-independent review of that bound object. This IR is intentionally not committed: committing this review alone would repeat the predecessor-binding gap instead of resolving it.

## 9. Attempt 5 boundary

This review neither executes nor authorizes Human Context B Attempt 5. The repository is **not yet in a condition to return to the ChatGPT Reviewer to consider separate Attempt-5 authorization**, because the required ET-106 organization-independent review did not receive an Approved verdict. Even after a future approved review, it would not mean ET-105 is completed, Candidate A or Tcl/Tk is qualified, any blocker is discharged, or a release is ready or authorized.
