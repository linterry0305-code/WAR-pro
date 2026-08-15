# ET-106-R1 Reviewed-Object Binding and Evidence-Consistency Corrective Closure

| Field | Value |
|---|---|
| Date | 2026-08-15 |
| Trigger | IR-163 Rejected finding 1 (untracked reviewed object) and finding 2 (stale static-safety metadata) |
| Form | ET-106-R1 corrective closure record; it corrects ET-106 evidence binding and documentation consistency only |
| Authority boundary | This record authorizes no ET-105 observation, Manager/Python/Candidate A/Tcl/Tk action, network activity, configuration mutation, push, tag, release, or Attempt 5. |
| Disposition | Ready for a new organization-independent review of the Git-bound object; not an approval of ET-106 or Attempt 5. |

## 1. Why this is ET-106-R1

IR-163 preserves a rejected organization-independent decision because the reviewed material was not reconstructable from a Git object. The substantive ET-106 scope, the two helpers, and the original IR-163 decision are retained without rewriting their chronology or verdict. The smallest corrective form is therefore an `ET-106-R1` closure: it binds the exact relied-on materials and corrects the stale review metadata. It is not ET-107, because it creates no new technical investigation or observation; it is not a GOV cycle, because it makes no requirement, release-blocker, or policy disposition.

## 2. Reviewed Object Set before binding

Every object below was untracked immediately before this closure. SHA-256 and byte size were freshly measured before staging. No broad `tasks/ET-105*` or `evidence/et-105/**` glob is used; unrelated historical untracked entries remain excluded.

| Path | Role / inclusion reason | Bytes | SHA-256 |
|---|---|---:|---|
| `tasks/ET-105-python-install-manager-payload-acquisition-failure-reconstruction-and-local-network-configuration-observability-work-order.md` | Original ET-105 authority and observation boundary relied on by ET-106 and IR-163 | 5,964 | `5629E2F8154384D993D5423F20AB1417F318A8CC6237F326BBA7AD8A035ECDFA` |
| `tasks/ET-105-python-install-manager-payload-acquisition-failure-reconstruction-and-local-network-configuration-observability-execution-record.md` | Attempt history and preserved qualification boundary | 5,549 | `EC360439569DE249B93E9075BB53170C087A7E08B23864ABD020DD99859D3D39` |
| `tasks/ET-105-attempt-4-git-baseline-remediation-amendment.md` | Attempt-4 classification and remediation causal-language boundary | 1,373 | `2B8DEC12C30D92063D8F14E60318BAB8186C45A29E12F21880040310935991ED` |
| `tasks/ET-106-et-105-pre-observation-git-baseline-corrective-sub-cycle-work-order.md` | ET-106's narrow corrective authority and explicit exclusions | 1,857 | `C3749FFF4315E6F04BC37E48FDE3ABE9407E58FA4B04FD1140367FB563479F64` |
| `tasks/ET-106-et-105-pre-observation-git-baseline-corrective-sub-cycle-execution-record.md` | ET-106 result, helper identity, and regression claims | 2,382 | `CA22ACB942863E11D696FB013C996E022A1DA8F755AA34BBE39370B0E42B1A1A` |
| `evidence/et-105/run-native-context-b-local-configuration-observation.ps1` | Main ET-105 helper under the corrected Git-baseline path | 24,954 | `CF5BD66A1780FB58EBEA362D9805993FB8B7D0D53F6AC534BBBBAB6B86593A41` |
| `evidence/et-105/run-native-context-b-pre-observation-diagnostic.ps1` | Console-only success/failure regression diagnostic | 22,778 | `7EF5C51DCFADBFED4F86E3A872CEFCF12A1DAB67F09E4047A90A3FD4B68965F4` |
| `evidence/et-105/run-native-context-b-local-configuration-observation-static-safety-review.md` | Main-helper static-safety review, corrected below | 6,553 | `3B872F0295469DF0731D88385DB9F805D50D4BB7B2BEBB23C760A8049D00ED8B` |
| `evidence/et-105/run-native-context-b-pre-observation-diagnostic-static-safety-review.md` | Diagnostic static-safety review, corrected below | 5,323 | `61C0C470024B6FECB02C33B35865E1CFD40AE26FC585388F203AD0649D215BE4` |
| `tasks/IR-163-organization-independent-review-of-et-106-pre-observation-git-baseline-corrective-sub-cycle.md` | Immutable historical Rejected decision and required sequencing | 9,560 | `B154DA6841994EA232E858FC499829A2411516D681A6533962B1A18B43820C29` |

## 3. Static-safety evidence correction

The two static-safety reviews cited predecessor helper metadata: main helper `23,528` bytes / `121FFC...A75C5`, and diagnostic `20,228` bytes / `EA2860...87132`. Those values did not identify the final helpers already recorded by ET-106. The reviews now explicitly retain the predecessor values as superseded history and bind the final values: main `24,954` bytes / `CF5BD66A1780FB58EBEA362D9805993FB8B7D0D53F6AC534BBBBAB6B86593A41`; diagnostic `22,778` bytes / `7EF5C51DCFADBFED4F86E3A872CEFCF12A1DAB67F09E4047A90A3FD4B68965F4`. The ET-106 Execution Record now includes both byte sizes as well as those hashes and BOM claims.

## 4. Fresh technical reverification

Both helpers were freshly parsed by Windows PowerShell Desktop 5.1 with zero parse errors. Both begin `EF-BB-BF` (UTF-8 BOM). The main-helper source was inspected against ET-106's bounded controls: scalar Git executable handling; explicit canonical `WorkingDirectory`; fixed Git vector; redirected UTF-8 stdout/stderr with asynchronous reads; explicit exit-code retention; and structured failure telemetry. No ET-105 observation was executed in this closure.

The diagnostic was executed as its separately scoped console-only regression. It completed successfully as a non-administrator on Windows PowerShell Desktop 5.1.26100.9168. Its success path selected scalar `C:\Program Files\Git\cmd\git.exe`, canonical-compared the forward-slash Git root to the expected root, and retained the explicit working directory. Its safe failure regression ran the existing allowlisted `git rev-parse --show-toplevel` from `C:\WINDOWS`, returned exit `128`, and retained file path, arguments, working directory, stdout, stderr, exception type, and exception message. The diagnostic reported `outboundNetworkRequestsIntentionallyIssued = false`, `evidenceDirectoryCreated = false`, and `et105ObservationCommandsExecuted = false`; it did not invoke Manager/Python/Candidate A/Tcl/Tk or create `context-b-*` evidence.

## 5. Binding and review sequence

The staged set for this closure consists exactly of the ten pre-existing reviewed objects in §2 plus this closure record. `git diff --check` and staged-diff review must pass before the local commit. The resulting commit, not the mutable worktree, is the reviewed object for a fresh organization-independent reviewer.

IR-163 remains **Rejected** and is included unchanged; this closure does not relabel it Approved or treat it as a retroactive approval. A future reviewer must independently verify the resulting commit-object file list and blobs, then issue a separate decision. Until that occurs, ET-106 is not Approved, ET-105 is not completed, Attempt 5 is not authorized, Candidate A and Tcl/Tk are not qualified, no blocker is discharged, and no release is ready or authorized.
