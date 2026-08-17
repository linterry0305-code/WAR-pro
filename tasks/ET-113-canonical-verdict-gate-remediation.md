# ET-113 Canonical Verdict Gate Remediation

| Field | Value |
| --- | --- |
| Date | 2026-08-17 |
| Form | Next unused sequential execution-task identifier after ET-112 |
| Governance anchor | `684c47614731dd5d3e6c210de10af7370b3abe76` (IR-171 Rejected) |
| Commit authority | Explicit external governance authorization in this Work Session for exactly one local remediation commit |
| Disposition | **CANONICAL VERDICT GATE REMEDIATED — INDEPENDENT REVIEW REQUIRED** |

## Authority and scope

IR-171 rejected ET-112 because its successor gate searched the whole committed review object for an accepted marker. This externally authorized remediation replaces that fail-open policy only. It is not authorized by the exhausted ET-112 chain; the ET-113 certificate introduced here governs only future successors and does not authorize this commit.

## Canonical verdict source

The sole source of truth is a four-line, byte-zero header in the committed ordinal-1 review object:

```text
<!-- successor-policy-canonical-verdict/v1
document-type: organization-independent-review
verdict: <Approved|Approved with Observation|Rejected|STOP>
-->
```

Both helpers retrieve the review with `git show <committed-successor>:<review-path>` and parse only this header. The line order, case, whitespace, allowed values, and closing line are exact. Missing, duplicate, malformed, quoted, negated, code-block, blockquote, or free-text fields fail closed; text after the header, including accepted-looking markers, does not change the result.

## Ordered future policy

The ET-113 certificate pre-authorizes one single-parent, first-parent linear chain only:

1. IR-172: the organization-independent review of this remediation, as one added regular file.
2. ET-105 Attempt 6 reconciliation record plus exactly the five existing raw-evidence files, only if the committed IR-172 canonical verdict is `Approved` or `Approved with Observation`.
3. IR-173: the organization-independent review of that reconciliation, as one added regular file.

Both helpers bind to the certificate and helper blobs in the ET-113 anchor object and audit every transition for exact path set, `A` status, `100644` mode, ordered single-parent ancestry, and no merge, substitution, rename/delete, revert laundering, or final-tree-only bypass.

## Boundary

No Attempt 6 raw evidence is added by this commit. No observation, network, Manager, Candidate A, Attempt 7, `www.python.org`, or Tcl/Tk action occurred. This remediation does not reconcile or close ET-105 and does not make any release claim.
