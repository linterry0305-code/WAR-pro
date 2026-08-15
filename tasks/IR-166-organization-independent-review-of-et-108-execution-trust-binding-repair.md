# IR-166 Organization-Independent Review of ET-108 Execution Trust Binding Repair

| Field | Value |
| --- | --- |
| Date | 2026-08-15 |
| Reviewed object | `7813d503adc11b907d784843b6f359b3524e0ed8` |
| Reviewed-object parent | `28b8788a69f761e37ca12443a1ddc068d881a497` |
| Commit subject | `docs(et-108): bind execution helpers and committed drift` |
| Review method | Fresh Git-object reconstruction; source-level control-flow review; Windows PowerShell parse-only validation; disposable Git-repository regression. No ET-105 observation or diagnostic helper execution. |
| Formal verdict | **Rejected** |
| Attempt 5 | Not authorized or executed by this review. |

## 1. Independence gate

The reviewer answers **No** to participation in the ET-108 trust-model design, either helper modification, manifest design or generation, ET-108 regression, ET-108 governance-artifact writing, IR-165 F-1 remediation implementation, and any shared session or transcript continuity for those activities. This is an organization-independent repository-governance review within that stated scope.

## 2. Fresh repository baseline

At review start, repository root was `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill`, branch was `main`, and `HEAD` was `7813d503adc11b907d784843b6f359b3524e0ed8`; parent was `28b8788a69f761e37ca12443a1ddc068d881a497`. `HEAD` subject was `docs(et-108): bind execution helpers and committed drift`. `origin/main` was `e8e906ec94ffb15f0606f0400c67a2b3685e8c35`; local `main` was ahead 141 and behind 0. There were no staged or tracked-unstaged changes, and `git diff --check` passed. No tag contains `HEAD`; one `main` worktree is present.

Pre-existing untracked historical material was neither used as review evidence nor staged. It is not tracked drift. `git fsck --no-reflogs --connectivity-only` reported no corruption, though it reported pre-existing dangling objects outside the reviewed commit tree.

## 3. ET-108 object, exact file set, and immutable reconstruction

The reviewed commit exists, has the recorded parent, and is on `main` ancestry. It changes exactly these four paths:

1. `evidence/et-105/execution-binding-manifest.json`
2. `evidence/et-105/run-native-context-b-local-configuration-observation.ps1`
3. `evidence/et-105/run-native-context-b-pre-observation-diagnostic.ps1`
4. `tasks/ET-108-execution-trust-binding-and-committed-drift-control.md`

All reviewed content was reconstructed from `7813d503...`, not untracked working-tree material. The tree blobs, independently recomputed from the current clean files, are:

| Object | Blob |
| --- | --- |
| Main helper | `fb88d3f0c6be99c8c6bb51b4023920ea0464e9e3` |
| Diagnostic helper | `85a75c9ebe6050926c34d00a6b801455fd84e3f4` |
| Binding manifest | `af4f0d003bf9106fdef1d2770f191a47c0bb3603` |

The manifest is valid JSON with schema `ET-108-execution-binding/v1`. It fixes the two helper paths and the sole allowed successor path, `tasks/IR-166-organization-independent-review-of-et-108-execution-trust-binding-repair.md`.

## 4. IR-165 F-1 reconstruction

IR-165 is immutable object `28b8788a69f761e37ca12443a1ddc068d881a497` and records a **Rejected** verdict. Its F-1 established that ET-107's ancestor-only test proved only an old reviewed helper pair: it did not bind the executing files at current `HEAD`, and it never inspected committed changes after the reviewed object. A clean index and working tree therefore could not distinguish a reviewed governance successor from a clean, unauthorized helper or product commit.

ET-108 directly addresses the first part of F-1 by hashing both currently executed working-tree helper files and comparing each to the corresponding `ExecutionCommit:path` blob. It also attempts committed-drift control. It does not revise IR-165's history or verdict.

## 5. Trust-chain analysis

For a supplied full SHA-1 `ExecutionCommit`, both helpers: (1) resolve it as a commit; (2) require it to be an ancestor of current `HEAD`; (3) load the manifest from that commit's tree; (4) validate fixed schema, paths, and successor path; (5) resolve helper blobs from that tree; (6) hash the two current working-tree helper files; (7) require exact blob equality; (8) constrain a `git diff --name-only ExecutionCommit..HEAD` path set; and (9) reject staged or unstaged tracked drift.

Steps 3--6 correctly derive the manifest and expected blobs from an immutable Git tree, rather than the mutable working tree. They therefore detect a missing or invalid manifest, current main-helper mutation, current diagnostic-helper mutation, and an anchor whose helper blobs differ from the current executing sources. The helper path strings are fixed constants and the files are resolved under the fixed canonical repository root; no symlink substitution was identified within this Git-path/hash design. Binding the diagnostic helper is a conservative, relevant control: although Attempt 5 would use the main helper, the diagnostic helper is part of the execution-control pair and could otherwise drift unnoticed.

## 6. Blocking finding F-1: no authoritative ExecutionCommit binding

**Finding F-1 (Blocking):** `-ExecutionCommit` is validated only as a full commit ID, an ancestor of `HEAD`, and a tree containing a syntactically valid manifest. Neither helper nor the immutable manifest fixes `7813d503...` as the one formally authorized execution anchor, nor is there another immutable authority object that names it. The ET-108 record calls the value “independently reviewed,” but this is an operator instruction, not a runtime-verifiable authorization relation.

Consequently, an actor who can make a later commit containing the same helper blobs and a valid manifest can supply that later commit as the anchor. Its manifest supplies its own successor policy, and the range from that substituted anchor to `HEAD` can be empty. The current source/blob comparison still passes. Ancestor status alone is not authorization, so the design remains exposed to the anchor-substitution attack identified in the review request. This is a fail-open trust-authority gap, not an observation.

## 7. Blocking finding F-2: committed-drift control checks final tree only

**Finding F-2 (Blocking):** The actual command is `git diff --name-only ExecutionCommit..HEAD`. It compares the anchor and final `HEAD` trees; it is not a per-commit or full-range path audit. An unauthorized tracked modification followed by a later reversion leaves no final tree difference, producing an empty path set and a passing baseline. The two helper hashes also pass after their contents are restored.

This bypass directly violates ET-108's claimed “complete `ExecutionCommit..HEAD` path set” control. It means the implementation cannot prove that no unauthorized committed execution state existed in the intervening history. The reviewed task's requested requirement to assess complete commit range, rather than only final tree, is therefore unmet.

## 8. Successor and path behavior

A direct commit changing only the exact IR-166 path is accepted by the implemented final-tree path check. A product path, either helper path, another task path, or an allowed IR-166 path plus a second path is rejected while it remains present in final `HEAD`. This is a narrow allowlist but has the following limits:

- Multiple commits that alter only the IR-166 path are accepted; author identity and review independence are not runtime-verifiable.
- A deletion or mode-only change of the allowlisted IR-166 path is accepted because the check compares names only.
- Rename handling is safe only when Git reports a non-allowlisted source or destination; the implementation makes no explicit rename, mode, or merge-parent inspection.
- Changes made and restored within the range bypass the control entirely, including a helper change followed by reversion.

Thus legitimate governance closure is accepted, but unauthorized committed drift is not uniformly fail-closed.

## 9. IR-166 ID and sequencing

At the ET-108 review baseline, committed tracked review IDs include `IR-165` and no `IR-166` path or commit exists. Repository sequence and the ET-108 manifest therefore establish that `IR-166` is the next available tracked review ID and the predeclared path is exact. This review uses that path.

That fact resolves the immediate ID-collision question. It does not cure F-1: predeclaring the review path does not authorize a runtime-supplied anchor. Nor does it cure F-2: a path allowlist cannot establish the integrity of intermediate commits when only the final tree is inspected.

## 10. Regression matrix

A disposable Git repository was created and deleted outside the formal repository. The test reproduced the implemented `diff --name-only anchor..HEAD` decision only; it did not invoke either helper, observation, network access, Manager, Python, Candidate A, Tcl/Tk, or create ET-105 evidence.

| Case | Expected by ET-108 | Actual implemented result |
| --- | --- | --- |
| Direct exact IR-166 successor | PASS | PASS |
| Product file committed after anchor | FAIL | FAIL |
| Main-helper analogue committed after anchor | FAIL | FAIL |
| Diagnostic-helper analogue committed after anchor | FAIL | FAIL |
| Extra task file | FAIL | FAIL |
| Allowed IR-166 path plus another file | FAIL | FAIL |
| Unauthorized file committed then reverted | FAIL | **PASS (bypass)** |
| Missing/non-ancestor anchor | FAIL | Static source proof: Git runner converts nonzero ancestry result to baseline failure |
| Current main or diagnostic helper blob mismatch | FAIL | Static source proof: exact blob comparison throws baseline failure |
| Invalid manifest | FAIL | Static source proof: schema/path/successor validation throws baseline failure |
| Staged or tracked-unstaged drift | FAIL | Static source proof: explicit `git diff --cached` and `git diff` gates throw baseline failure |

The current current-tree blob checks are exact and fail closed for an in-place helper mutation. They do not address F-2 after the mutation is committed and later reverted. `git diff --check` is invoked for working-tree whitespace defects; untracked historical evidence is not rejected by this contract and was correctly treated separately from tracked-drift authorization.

## 11. Runner integrity and diagnostic safety

Both helpers parse with zero errors under the available PowerShell parser and both begin with a UTF-8 BOM. Source review confirms deterministic `git.exe` application resolution, scalar-path validation, fixed command allowlists, explicit working directories, `UseShellExecute = $false`, redirected concurrent standard-output/error task reads, UTF-8 decoding, exit-code capture, and detailed failure telemetry. No regression in these prior controls was found.

The diagnostic helper was not executed. Its static envelope and command list show no outbound network action, no Manager execution, no ET-105 observation command, no system-setting change, no Candidate A/Tcl/Tk action, and no creation of `context-b-*` evidence. Its prospective evidence-path stage performs only a collision check and reports `evidenceDirectoryCreated = $false`.

## 12. Scope preservation and decision

ET-108 changes are limited to the binding manifest, baseline gates in the two helpers, and the ET-108 record. The commit does not change ET-105 observation semantics, Manager behavior, network probes, Candidate A, offline-index, Tcl/Tk, or release behavior.

**Formal verdict: Rejected.** There are no findings against current helper blob binding, the immutable manifest source, runner integrity, or limited scope. However, F-1 leaves the runtime anchor unauthorized, and F-2 permits unauthorized committed changes to be hidden by reversion. Each is independently Blocking because it can allow an execution state whose authorization cannot be established. The stated objective of execution trust binding and committed-drift control is therefore not achieved.

Human Context B Attempt 5 remains unauthorized and unexecuted. The repository is **not ready to return to the ChatGPT Reviewer for Attempt 5 consideration** until a corrective design binds the authorized anchor to an immutable authority and audits every commit (including merge-parent, rename, delete, and mode-change semantics) in the successor range, then receives a new independent review. This decision does not claim ET-105 completion, Candidate A or Tcl/Tk qualification, blocker discharge, release readiness, or release authorization.
