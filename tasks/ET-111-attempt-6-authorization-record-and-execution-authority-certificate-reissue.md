# ET-111 Execution Authority Restoration

| Field | Value |
| --- | --- |
| Date | 2026-08-17 |
| Form | New sequential execution-task identifier (`ET-111`), not an `-R1`; see §1. |
| Governance anchor | `d87b5ab27c996a3a0cdd88caa625317fc22706fe` (`IR-169`) |
| Superseded certificate | `evidence/et-105/execution-authority-certificate-et-110.json` |
| Commit authority | The explicit external governance authorization for exactly one execution-authority restoration cycle and exactly one local restoration commit. |
| Disposition | **EXECUTION AUTHORITY RESTORED — INDEPENDENT REVIEW REQUIRED** |

## 1. Form and authority derivation

`ET-109-R1` is an `-R1` precedent and it includes a certificate replacement. Its form was appropriate because it corrected ET-109's implementation and regression fidelity while preserving that trust model. This cycle is instead an authority restoration after ET-110's certificate was exhausted by its sole permitted successor, IR-169. It is not a correction to ET-110's content. The next unclaimed execution-task identifier is therefore `ET-111`; this is a precedent-grounded numbering determination, not a claim that the identifier is beyond later independent review.

The superseded certificate names only `tasks/IR-169-organization-independent-review-of-et-110-observation-phase-process-runner-thread-safety-correction.md` as an addition-only successor and sets `maxSuccessorCommits` to `1`. Fresh Git reconstruction shows that IR-169 is the only first-parent successor after the ET-110 execution anchor and is the current parent of this restoration cycle. Its quota is exhausted.

The exhausted certificate does not authorize this commit. The replacement certificate does not authorize the commit that contains it. This commit is authorized only by the explicit external governance authorization stated above. The new certificate governs future successors only.

## 2. Minimal restoration structure

The ET-109/ET-109-R1 design derives the execution anchor as the immediate first-parent successor of a fixed governance anchor and as the single introduction of a per-cycle certificate path. Therefore a real restoration requires advancing both helpers' fixed governance anchor, certificate path, and exact review-successor path; merely adding a certificate would leave the runtime bound to the exhausted ET-110 chain.

The old certificate is deleted because a certificate path is single-use under the dual derivation rule, and retaining the exhausted object would leave a second unread authority-shaped object. The new certificate binds the post-commit helper blobs and permits exactly one future addition: `tasks/IR-170-organization-independent-review-of-et-111-execution-authority-restoration.md`. It permits no other successor, modification, deletion, mode, or merge.

## 3. Attempt 6 provenance and boundary

The user stated that ChatGPT Reviewer explicitly authorized one Attempt 6 before it was run. No ChatGPT transcript artifact, hash, or repository-bound cryptographic proof was supplied or verified. This is an uncorroborated user assertion about prior authorization; it does not grant authority to this record, this commit, or any subsequent ET-105 action.

No Attempt 6 evidence is bound by this cycle. In particular, the five raw files beneath `evidence/et-105/context-b-20260815-125528-959/` remain untracked and must be considered only in a future, separately authorized reconciliation cycle after a new organization-independent review.

This cycle does not execute or authorize Attempt 7, Candidate A, the ET-105 main helper as an execution entry point, Python Install Manager, any `www.python.org` direct network test, or Tcl/Tk. It makes no root-cause, requirement-implemented, blocker-discharged, release-ready, or release-authorized claim. No push, tag, or release occurs.

## 4. Committed scope

| Status | Path |
| --- | --- |
| M | `evidence/et-105/run-native-context-b-local-configuration-observation.ps1` |
| M | `evidence/et-105/run-native-context-b-pre-observation-diagnostic.ps1` |
| D | `evidence/et-105/execution-authority-certificate-et-110.json` |
| A | `evidence/et-105/execution-authority-certificate-et-111.json` |
| A | `tasks/ET-111-attempt-6-authorization-record-and-execution-authority-certificate-reissue.md` |

No other path is included. The authority restoration is complete only as a local Git state and requires a new organization-independent review before any further governance action.
