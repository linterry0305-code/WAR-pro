# ET-109 Derived Execution Authority and Full Commit-Range Audit

| Field | Value |
|---|---|
| Date | 2026-08-15 |
| Trigger | IR-166 **Rejected**; blocking findings F-1 (no authoritative `ExecutionCommit` binding) and F-2 (committed-drift control checks final tree only) |
| Reviewed IR-166 object | `d35878baa09c582b67618772abde5ea5cada50d5` |
| Superseded ET-108 object | `7813d503adc11b907d784843b6f359b3524e0ed8` |
| Scope | Replace the operator-supplied execution anchor with a runtime-derived immutable anchor, and replace the final-tree drift check with a per-commit history audit. |
| Authority boundary | This record authorizes source inspection, static verification, disposable-repository regression, and the console-only diagnostic only. It authorizes no ET-105 observation, network activity, Python Install Manager, Candidate A, offline-index, Tcl/Tk, configuration change, `context-b-*` evidence creation, push, tag, release, or Attempt 5. |
| Status | Ready for a new organization-independent review after this exact object is locally committed. |

## 1. Why ET-109 and not ET-108-R1

Repository precedent distinguishes two corrective forms. `ET-106-R1` was used when the correction introduced no new technical design and only bound already-reviewed material and corrected stale metadata; its own §1 states this explicitly. When IR-165 rejected ET-107 for a substantive design defect, the corrective cycle took the next sequential identifier, `ET-108`. IR-166 rejects ET-108 for two substantive design defects requiring a new authority model and a new audit algorithm, so the same precedent applies and the next sequential execution-task identifier is used. `tasks/` contains no `ET-109`, no `ET-108-R1`, and no `IR-167`, so neither identifier collides.

## 2. IR-166 F-1 reconstructed

ET-108 accepted `-ExecutionCommit` as a mandatory 40-hex parameter and validated only that it resolved to a commit, was an ancestor of `HEAD`, and carried a syntactically valid manifest. Nothing in the helper or in any immutable object identified *which* commit was the one authorized execution anchor.

This was verified against the live repository read-only rather than argued. Current `HEAD` `d35878ba...` carries the identical binding manifest blob `af4f0d003bf9106fdef1d2770f191a47c0bb3603` and the identical helper blobs `fb88d3f0c6be99c8c6bb51b4023920ea0464e9e3` and `85a75c9ebe6050926c34d00a6b801455fd84e3f4` as the intended anchor `7813d503...`. Supplying `d35878ba...` as `-ExecutionCommit` therefore satisfies every ET-108 gate — `merge-base --is-ancestor` of a commit against itself exits 0, the manifest resolves, both blob comparisons succeed — and yields an empty successor range. A commit that was never the reviewed execution object is accepted as the execution anchor. The gap is fail-open, exactly as IR-166 recorded.

## 3. IR-166 F-2 reconstructed

ET-108's committed-drift control was `git diff --name-only ExecutionCommit..HEAD`, a two-endpoint tree comparison. In a disposable repository, an anchor commit followed by an unauthorized modification and then by a commit restoring the exact original bytes produced identical anchor and HEAD trees (`16187dff65ca813bea16ad1c446037a38c10ab59`), an empty path set, and a PASS. Per-commit raw `diff-tree` over the same range exposed both `M war_pro/product.py` transitions. The claimed "complete `ExecutionCommit..HEAD` path set" control did not exist.

## 4. Trust requirements

- **A. Unique execution anchor authority.** The runtime must determine the sole legitimate execution anchor from immutable Git structure, fail-closed, without an operator-supplied value and without a self-referential literal.
- **B. Current executing helper identity.** The main and diagnostic helpers actually on disk must equal the exact blobs authorized by that anchor.
- **C. Complete committed-history control.** Every commit from the anchor to `HEAD` must be audited individually. Any unauthorized commit must fail closed even if a later commit reverts it.
- **D. Legitimate governance progression.** The required organization-independent review commit must be able to exist without invalidating the gate.
- **E. Working-tree integrity.** Staged tracked drift, unstaged tracked drift, and `git diff --check` failures must still be rejected.

## 5. Anti-circularity analysis

A helper cannot contain its own commit identity, and a certificate that declares the helper blob cannot itself be pinned by blob inside that helper — either direction closes a cycle. ET-107 failed on the same class of defect by pinning a literal `HEAD`, which the required review successor immediately invalidated.

The cycle is broken by hardcoding only values that are already immutable when the helper source is finalized:

1. the **governance anchor** `d35878baa09c582b67618772abde5ea5cada50d5`, the IR-166 review commit, which exists before this cycle begins;
2. the fixed **certificate path**, main helper path, diagnostic helper path, allowed successor path, and successor bound, all of which are plain constants.

The execution anchor itself is never hardcoded. It is *derived* as the immediate first-parent successor of the governance anchor. Because the helper never names its own commit, finalizing the helper does not change any hardcoded value, and committing the review successor does not invalidate the pin.

## 6. Trust chain

```
repository identity          expected canonical root, independently re-derived via `git rev-parse --show-toplevel`
  -> branch main             `git branch --show-current`
  -> governance anchor       hardcoded d35878ba..., required to resolve as a commit and be an ancestor of HEAD
  -> execution anchor        derived twice and required to agree:
                             (D1) first entry of `rev-list --first-parent --ancestry-path --reverse <G>..HEAD`
                             (D2) first entry of `rev-list --first-parent --reverse HEAD -- <certificatePath>`
                             plus: anchor has exactly one parent, and that parent is G
  -> authority certificate   read from <anchor>:<certificatePath>, schema and every policy field cross-checked
                             against the helper's own constants
  -> authorized helper blobs certificate blobs == `<anchor>:<helperPath>` blobs
  -> current executing files `git hash-object --path=<p> <p>` == those blobs
  -> audited successors      every commit in <anchor>..HEAD audited individually
  -> current HEAD            range must terminate exactly at HEAD
```

Every arrow is a Git-verifiable relation. No arrow depends on an operator-supplied value.

## 7. Authority designs considered

- **Design 1 — Git-bound execution authorization manifest.** Rejected as specified. It is what ET-108 implemented, and its locator was the operator. A manifest is only authoritative if the runtime can locate the object holding it without being told; ET-108 could not.
- **Design 2 — review commit as the authority object.** Rejected as the primary authority. Making the OI review commit carry the authorization requires the runtime to pin that commit, and the *next* review cycle produces a new review commit, reintroducing the ET-107 self-invalidation. The review commit is used here only as an immutable *locator origin*, never as the object that authorizes helper content.
- **Design 3 — execution certificate / authorization record.** Selected, with the locator problem solved by derivation rather than by input. A standalone machine-readable record at a fixed path inside the anchor commit binds the helper blobs and the successor policy. It follows repository precedent, which already materializes machine-readable bound records under `evidence/`.
- **Design 4 — content-derived anchor only** (anchor = last commit touching the main helper path, no certificate). Rejected: an attacker who commits a helper change would *become* the anchor and the successor range would be empty, which is fail-open in exactly the way F-1 describes.

The selected model is Design 3 plus a dual, non-circular derivation of the certificate's location, which is what makes Design 3 sound.

## 8. Allowed successor policy

Derived from repository precedent rather than from a wildcard. Recent history is strictly linear with no merge commits, and each organization-independent review is committed as exactly one commit adding exactly one new file under `tasks/`: `d35878b` (IR-166), `28b8788` (IR-165), `f0c077f` (IR-164) and `5b9f1d1` (IR-162) each add exactly one path. The certificate therefore declares:

| Field | Value |
|---|---|
| `allowedSuccessorPaths` | exactly `tasks/IR-167-organization-independent-review-of-et-109-derived-execution-authority-and-full-commit-range-audit.md` |
| `maxSuccessorCommits` | `1` |
| `allowedSuccessorStatus` | `A` (addition only) |
| `allowedSuccessorMode` | `100644` |
| `mergeCommitsAllowed` | `false` |

Each allowed path may be consumed at most once across the range. A glob such as `tasks/IR-*.md` is deliberately **not** used: the governance model does not authorize an arbitrary future review identifier, and a glob would re-open the drift surface. Commit subject is deliberately excluded from the gate — it is author-controlled free text and is not a runtime-verifiable authorization signal — but it is recorded in the baseline evidence. Any committed path transition that is not explicitly authorized fails closed.

## 9. Full commit-range audit algorithm

1. Compute `git rev-list --first-parent --reverse <anchor>..HEAD` and `git rev-list <anchor>..HEAD`. Require identical membership; any difference means history exists outside the first-parent chain and fails closed.
2. Require the range to terminate exactly at `HEAD`, and require an empty range to imply `anchor == HEAD`.
3. For each commit in order: require `git rev-list --no-walk --parents` to report exactly one parent, and require that parent to be the previous audited commit (the anchor for the first).
4. For each commit: require `git diff-tree -r --no-renames --no-commit-id <commit>` to emit exactly one raw line, with source mode `000000`, destination mode `100644`, status `A`, and a path in the allowed set not already consumed.
5. After the loop, require the successor count not to exceed the certificate's bound.

Step 4 is what repairs F-2: a modification, a deletion, a mode change, and either half of a rename are all non-`A` or non-single-line transitions, so an unauthorized commit fails at the commit that introduced it, regardless of whether a later commit restores the bytes. `--no-renames` is required so that a rename is decomposed into a deletion and an addition and both endpoint paths are checked. Merge commits are rejected twice over, by the set comparison in step 1 and the parent-count check in step 3. Root commits are rejected by the same parent-count check.

Because the audited commits are discovered at runtime, the fixed exact-vector Git allowlist is extended in three stages — fixed baseline, anchor-dependent, then per-commit — and every derived identifier is validated against `^[0-9a-f]{40}$` before it is placed in an argument vector. The exact-vector allowlist discipline is preserved; no vector is constructed from unvalidated input.

## 10. Changes in this cycle

| Path | Change |
|---|---|
| `evidence/et-105/execution-authority-certificate.json` | Added. `ET-109-execution-authority/v1` authority record. |
| `evidence/et-105/execution-binding-manifest.json` | Deleted. The ET-108 object IR-166 found non-authoritative; retaining it would leave a second, unread authority-shaped object at a fixed path. |
| `evidence/et-105/run-native-context-b-local-configuration-observation.ps1` | `-ExecutionCommit` parameter removed; derived-anchor, certificate, blob-binding and full history-audit gates added; baseline evidence extended. |
| `evidence/et-105/run-native-context-b-pre-observation-diagnostic.ps1` | Same baseline gate changes; remains console-only. |
| `evidence/et-105/et-109-execution-authority-and-history-audit-regression.ps1` | Added. Deterministic disposable-repository regression harness. |
| `evidence/et-105/et-109-execution-authority-and-history-audit-regression.md` | Added. Regression record, 26 cases, all agreeing. |
| `tasks/ET-109-derived-execution-authority-and-full-commit-range-audit.md` | Added. This record. |

Nothing in ET-105 observation semantics, Python Install Manager behaviour, network probes, Candidate A, offline-index, Tcl/Tk, or release behaviour is changed. The observation allowlist and the retained Manager-log hash gate are untouched.

## 11. Validation performed

Both helpers and the harness parse with zero errors under Windows PowerShell Desktop 5.1.26100.9168 and begin with a UTF-8 BOM. The regression harness reports 26 of 26 cases agreeing with expectation, including the mandatory revert-attack case and the anchor-substitution case; results and the full matrix are recorded in `evidence/et-105/et-109-execution-authority-and-history-audit-regression.md`.

A defect found and fixed during validation is recorded here because it affected gate correctness: PowerShell unwraps a single-element array returned from a function, which degraded the line-splitting helper to a `System.String` and made `[0]` return a character. Both helpers and the harness now return arrays with the unary comma operator. The regression suite failed loudly on this before the fix, which is the intended fail-closed behaviour.

The real-repository success path of the diagnostic cannot be exercised before this object is committed, because the execution anchor is by construction the commit that introduces the certificate. Confirming it is therefore a post-commit step and an explicit item for the new organization-independent reviewer.

## 12. Residual limitation

An actor able to rewrite the commit immediately following the governance anchor *and* replace the helper within that rewritten commit defeats any purely in-repository verifier, because the verifier is itself the replaced file. This design removes the runtime anchor-substitution surface and makes every committed transition auditable; it is not a substitute for an out-of-band root of trust such as commit signing. This is stated as an open residual, not claimed closed.

## 13. Attempt boundary

Human Context B Attempt 5 remains **unauthorized and unexecuted**. This record does not complete ET-105, does not qualify Candidate A or Tcl/Tk, does not discharge any blocker, and does not authorize release activity. It authorizes no organization-independent review of itself; that review must be performed separately by a reviewer that did not participate in this cycle.
