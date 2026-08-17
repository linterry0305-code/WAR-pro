# ET-112 Successor-Path Continuity Repair

| Field | Value |
| --- | --- |
| Date | 2026-08-17 |
| Form | Next unused sequential execution-task identifier after ET-111 |
| Governance anchor | `31f83bf62c7ecbb5219e02f351888a7b49933d32` (IR-170) |
| Commit authority | Explicit external governance authorization in this Work Session for exactly one local continuity-repair commit |
| Disposition | **SUCCESSOR-PATH CONTINUITY REPAIRED — INDEPENDENT REVIEW REQUIRED** |

## Authority and dead-end correction

IR-170 consumed the sole successor allowed by ET-111's certificate. That certificate was correctly limited, but it pre-authorized no path for ET-105 Attempt 6 evidence reconciliation or its independent review. Consequently the governance chain reached a structural dead end after every OI review.

This commit is authorized only by the external governance authorization stated above. The exhausted ET-111 certificate does not authorize it, and the ET-112 certificate introduced here governs only future successors; it does not authorize this commit.

## Ordered future policy

The replacement certificate and both shipped helpers bind three zero-based-unambiguous, one-based ordinals. Every successor must be a single-parent first-parent continuation from this repair commit; merges, unlisted commits, non-additions, modes other than `100644`, duplicate paths, missing paths, renames, deletes, substitutions, and final-tree-only checks are rejected.

1. Ordinal 1: only `IR-171`, the OI review of this repair.
2. Ordinal 2: only the ET-105 reconciliation record plus the five pre-existing Attempt 6 raw-evidence files.
3. Ordinal 3: only `IR-172`, the OI review of that reconciliation.

Before ordinal 2 is accepted, the helper reads ordinal 1 from its committed Git object and requires exactly one canonical marker: `<!-- successor-policy-verdict: Approved -->` or `<!-- successor-policy-verdict: Approved with Observation -->`. Any missing, duplicate, malformed, or other verdict fails closed. This is a repository-object gate only; it does not replace the independent reviewer’s judgment.

## Evidence boundary

The five Attempt 6 raw-evidence files remain untracked in this commit. Their identities were read only for the exact ordinal-2 path set. No hash is claimed to prove their history before the future reconciliation commit.

No ET-105 observation, network activity, Manager, Candidate A, Attempt 7, `www.python.org`, or Tcl/Tk action occurred. This record does not claim a causal root cause, a discharged blocker, ET-105 closure, implemented requirements, release readiness, or release authorization.

## Committed scope

The commit changes only the two policy-bound helpers, replaces the exhausted ET-111 certificate with the ET-112 certificate, adds this record, and adds the deterministic regression harness. No untracked evidence is staged.
