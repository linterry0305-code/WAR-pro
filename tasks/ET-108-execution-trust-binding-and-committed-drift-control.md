# ET-108 Execution Trust Binding and Committed-Drift Control

| Field | Value |
|---|---|
| Date | 2026-08-15 |
| Trigger | IR-165 finding F-1 |
| Scope | Bind the exact executing ET-105 helper pair to an externally supplied immutable Git commit and reject committed execution-relevant drift. |
| Authority boundary | This record authorizes source inspection, static verification, and the console-only diagnostic only. It authorizes no ET-105 observation, network activity, Manager/Python/Candidate A/Tcl/Tk action, configuration change, evidence creation, push, tag, release, or Attempt 5. |
| Status | Ready for a new organization-independent review after this exact object is locally committed. |

## Trust model

The execution operator must supply a full, independently reviewed commit ID as `-ExecutionCommit`. That ID is the external trust anchor; it is not inferred from mutable `HEAD` or the working tree. Each helper requires that commit to exist, be an ancestor of `HEAD`, and contain the fixed ET-108 binding manifest. It resolves the main and diagnostic helper blobs from that immutable tree and compares them with `git hash-object --no-filters` over the currently executed working-tree files.

The trust decision therefore fails closed for an absent/non-ancestor anchor, a changed main helper, a changed diagnostic helper, or an invalid/missing manifest. A clean committed product or execution-relevant change is also rejected: the complete `ExecutionCommit..HEAD` path set may contain only the predeclared future OI review record `tasks/IR-166-organization-independent-review-of-et-108-execution-trust-binding-repair.md`. This narrow successor preserves the required review closure without accepting generic later commits.

The named successor is only a tree/path allowance. It is not a claim that its author is independent or that its contents approve execution; those remain a new organization-independent reviewer's responsibility.

## Alternatives considered

- Helper self-hash/self-blob checks were rejected: updating the helper changes its identity and creates a self-reference cycle.
- The ET-107 ancestor-only check was rejected: it proved old ET-106-R1 blobs but not the executing helper or later committed drift.
- Literal `HEAD` equality was rejected: a required review successor makes it self-invalidating.
- A mutable working-tree manifest was rejected: it would not be immutable.
- A Git-object manifest plus explicit external execution anchor was selected. The manifest is read from the supplied immutable commit, and the two executing files are checked against that same commit's blobs.

## Required regression matrix

The console-only diagnostic must prove the exact-anchor success path and fail closed for wrong branch, absent/non-ancestor anchor, altered main helper, altered diagnostic helper, a product/execution-path successor, staged or tracked-unstaged drift, and an invalid manifest. A synthetic disposable Git repository may be used for committed-drift cases. It must also prove that a direct, path-only IR-166 successor is accepted. No regression may invoke observation commands or create ET-105 evidence.

## Attempt boundary

Human Context B Attempt 5 remains unauthorized and unexecuted. This record neither completes ET-105 nor qualifies Candidate A or Tcl/Tk, discharges a blocker, or authorizes release activity.
