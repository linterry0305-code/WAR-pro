# IR-171 Organization-Independent Review of ET-112 Successor-Path Continuity Repair

| Field | Value |
| --- | --- |
| Date | 2026-08-17 |
| Reviewed object | `3ca694e1166872896fd90577ab1df9aa2e5546d8` |
| Reviewed-object parent | `31f83bf62c7ecbb5219e02f351888a7b49933d32` (`IR-170`) |
| Commit subject | `docs(et-112): repair successor-path continuity` |
| Formal verdict | **Rejected** |

## 1. Independence gate

This review was started as a new session. The reviewer did not author, edit, or execute ET-112, either changed helper, either ET-112 certificate, its regression script, or commit `3ca694e`; and has no authoring or execution-session transcript continuity with them. User-supplied conversation material and commit identifiers were treated only as locating hints. Findings below were freshly derived from the formal repository's Git objects and current Git state.

## 2. Fresh baseline and reviewed-object integrity

At review start, the repository root was `C:\Users\林豐穎\Desktop\選股測試\wuzhi-invest-skill`, branch `main`, and `HEAD` `3ca694e1166872896fd90577ab1df9aa2e5546d8`, with sole parent `31f83bf62c7ecbb5219e02f351888a7b49933d32` and the stated subject. `main` was ahead of `origin/main` by 151 and behind by 0; no fetch occurred. One `main` worktree exists. No tag points at or contains `HEAD`.

There were no staged or tracked-unstaged changes, and `git diff --check` was clean. Existing untracked material, including `evidence/et-105/context-b-20260815-125528-959/`, was not used or staged. `git fsck --full --no-reflogs` reported pre-existing dangling objects but no missing or corrupt reachable object.

The reviewed commit has exactly these six transitions:

| Status | Path |
| --- | --- |
| A | `evidence/et-105/et-112-successor-policy-regression.ps1` |
| D | `evidence/et-105/execution-authority-certificate-et-111.json` |
| A | `evidence/et-105/execution-authority-certificate-et-112.json` |
| M | `evidence/et-105/run-native-context-b-local-configuration-observation.ps1` |
| M | `evidence/et-105/run-native-context-b-pre-observation-diagnostic.ps1` |
| A | `tasks/ET-112-successor-path-continuity-repair.md` |

All additions are mode `100644`; the two helper modifications retain mode `100644`. The five Attempt 6 raw-evidence paths are absent from the reviewed tree and remain untracked.

## 3. Authority, identifiers, and bindings

The parent-tree ET-111 certificate allows one added regular file only: this review path's predecessor, `tasks/IR-170-organization-independent-review-of-et-111-execution-authority-restoration.md`. IR-170 is exactly that sole successor, so the ET-111 certificate could not authorize ET-112. ET-112 accurately says its own commit is asserted to be externally governed and that its newly introduced certificate governs only future successors; this review cannot independently corroborate the asserted external authorization.

At ET-112's parent, ET-112, IR-171, and IR-172 records were unoccupied. The ET/IR sequential forms and requested OI-review naming match reachable repository precedent. In the reviewed tree, ET-112 is newly occupied and IR-171/IR-172 remain unoccupied. The replacement certificate is introduced only in `3ca694e`; it names IR-170 as immutable anchor, and binds the candidate-tree helper blobs exactly: main `be0983f9333b36be416cc4a84b61cdb8f17c8211`, diagnostic `6f415799a887d08e0d8c349e91fd15f0d89888f3`. ET-111's old certificate is deleted in the same transition, leaving no ambiguous current certificate path.

## 4. Ordinal and range-audit review

The certificate and both helpers agree on three ordered templates: #1 this exact IR-171 path; #2 the reconciliation record plus five exact raw-evidence paths (six paths total); #3 the exact IR-172 path. The helpers derive the anchor both from first-parent ancestry and certificate-path introduction, require agreement, bind current helper bytes to the anchor object, audit each commit's parent, raw tree transition, exact path count/set, addition status, and `100644` mode, and reject merges, extra or missing paths, renames, deletions, replacements, repeated paths, non-linear/reachable-range divergence, and final-tree-only auditing. This prevents the listed ordering, revert-laundering, anchor-substitution, helper-substitution, and commit-range bypasses at the Git-transition layer.

## 5. Blocking canonical-verdict-gate defect

The ordinal-2 gate is not fail-closed with respect to the review's actual verdict. It reads the committed IR-171 object (not the working tree), but accepts any object containing exactly one occurrence anywhere of either accepted comment string. It does not require that the marker be in a dedicated, uniquely structured formal-verdict field or validate that the document's declared verdict has the same value.

Therefore a reviewer could commit a document whose formal verdict is Rejected or STOP yet include one accepted marker as a quotation, example, negated statement, or unrelated prose. The exact-match regex excludes case, whitespace, and partial-match variants, and duplicates fail; those are useful controls, but they do not bind the one accepted match to the document's source-of-truth verdict. Such an object would deterministically pass the helper's ordinal-1 check and authorize successor #2 contrary to the human review outcome. This is a material authorization defect, not a documentation-only observation.

The static regression script checks only certificate envelope shape, three ordinals, path counts `1/6/1`, duplicate template paths, and the configured verdict string. It does not exercise committed-object adversarial cases, rejected/STOP content containing an accepted marker, quoted/example/negated marker content, malformed or multi-marker objects, wrong-order commits, or the live helpers. Running it is also blocked in this environment by Windows PowerShell ConstrainedLanguage's cross-language-mode dot-source restriction; no runtime PASS is claimed. The existing diagnostic helper has the same observed runtime limitation. This limitation further prevents treating unexecuted runtime enforcement as verified, although the Git-object defect alone requires rejection.

## 6. Verdict and boundary

**Rejected.** ET-112's low-level ordinal path and commit-range controls are substantially present, but its canonical-verdict mechanism can authorize reconciliation after a semantically rejected review. This file intentionally contains no accepted successor-policy marker. Consequently successor #2 does not pass from the committed IR-171 object and ET-105 Attempt 6 evidence reconciliation is not ready or authorized.

No remediation, reconciliation, Candidate A, Attempt 7, direct `www.python.org` test, Tcl/Tk activity, push, tag, release, closure, blocker discharge, requirement-implementation claim, or release authorization occurred.
