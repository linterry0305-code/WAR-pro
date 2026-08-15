# ET-107 Immutable Reviewed-Object Binding Repair

| Field | Value |
|---|---|
| Date | 2026-08-15 |
| Trigger | IR-164 observation: literal `HEAD` equality in the main ET-105 helper is stale after the ET-106-R1 reviewed-object and IR-164 review commits. |
| Scope | Correct the helper baseline-binding semantics and its console-only diagnostic only. |
| Authority boundary | This record authorizes no ET-105 observation, Manager/Python/Candidate A/Tcl/Tk action, network activity, configuration mutation, evidence creation, push, tag, release, or Attempt 5. |
| Disposition | Ready for a new organization-independent review after this exact corrective object is locally committed. |

## Cause and corrected target

The old main-helper gate required `HEAD == 5b9f1d13c0e6bf8bda288a6a090d623c22c29ce4`. That was the parent of the ET-106-R1 reviewed object, so the required ET-106-R1 commit and the subsequent IR-164 review commit necessarily made the gate fail. This is sequencing drift, not a new ET-105 technical observation.

Literal current-HEAD pinning is self-invalidating whenever the governed workflow requires a corrective commit and a review commit after the pin. ET-107 instead binds to immutable reviewed object `b44b6f66d31692ec1cb59f580f7a3686ae36006f`: current `HEAD` must contain it as an ancestor, and the object must resolve the exact reviewed helper blobs `b7bddbbfa04470213a0db88a332bc0a9900aa260` (main) and `dc4c4b8e12e05b46d4d74bb38ad2e2ac1a932e9a` (diagnostic).

## Security properties

Both helpers retain fail-closed exact-root comparison, `main` branch validation, fixed Git command vectors, explicit working directories, tracked staged/unstaged drift checks, and `git diff --check`. The new ancestor and blob checks fail closed when the reviewed object is absent, rewritten, or resolves different helper content. An unrelated later commit cannot bypass these checks: any tracked change is rejected, and a committed helper change requires its own reviewed binding rather than satisfying the immutable ET-106-R1 identity check.

The diagnostic performs only the baseline and its existing safe failure regression. It creates no evidence, executes no ET-105 observation, invokes no Manager/Python/Candidate A/Tcl/Tk, and issues no outbound network request.

## Validation required for closure

Validate Windows PowerShell 5.1 parse and UTF-8 BOM for both helpers; successful immutable-binding diagnostic regression; failure regressions for absent reviewed-object ancestry, branch mismatch, reviewed-helper blob mismatch, and tracked drift; unchanged Git executable/UTF-8 child-runner behavior; and no ET-105 observation or `context-b-*` evidence creation. Record the new helper byte counts, SHA-256 hashes, Git blobs, exact commit file set, and post-commit integrity in the independent review.

Human Context B Attempt 5 remains unauthorized. This corrective record does not qualify Candidate A or Tcl/Tk, discharge any blocker, or authorize release activity.
