# IR-043 - ET-048 Knowledge Repository Runtime Implementation Review

| Field | Value |
|---|---|
| Date | 2026-07-26 |
| Decision | Not Approved |
| Review scope | ET-048 Runtime implementation, focused tests, execution record, KREP Contract/Schema, ADR-0009..0011, and GOV-001 traceability |
| Authorization effect | ET-048 remains open and is not eligible for Regression / Release Readiness. |

## Evidence reviewed

- `war_pro/knowledge/repository.py`
- `tests/test_knowledge_repository_runtime.py`
- `tasks/ET-048-knowledge-repository-runtime-execution-record.md`
- KREP Contract 1.2.0; manifest, receipt, invalid-request receipt, and response schemas
- ADR-0009, ADR-0010, ADR-0011; `spec/governance/traceability-matrix.md`

## Findings

### Blocking: hybrid receipt ID violates its schema

The hybrid receipt schema requires `receipt_id` to match
`^krep-receipt-[a-z0-9][a-z0-9-]{2,127}$`.  Runtime helper
`_receipt_id("hybrid", ...)` instead returns `krep-hybrid-receipt-...`.
Consequently successful responses and representable non-invalid-request
failures cannot validate against `knowledge_repository_receipt` 1.0 or the
response schema that references it.  This breaks the Contract/Schema baseline
and is a release-blocking implementation defect.

### Blocking: runtime output is not contract-validated by its focused tests

The focused module has four tests, not the ten asserted by the execution
record/traceability.  It exercises a successful resolution, missing effective
period, invalid request privacy, and digest mismatch, but validates none of
the returned runtime responses or receipts against the response/receipt JSON
Schemas.  The above invalid receipt ID therefore passes the focused suite.

The required coverage is also absent for zero match, multiple match,
ineligible lifecycle, traversal/symlink or repository-root escape, invalid
timestamp/fingerprint-unavailable, and receipt `runtime_observed_at` mapping.

### Blocking: reported regression result is not reproducible in this review

The execution record states `10 passed` focused and `242 passed` full
regression.  In this review, the runtime-focused command cannot complete:
all four tests error during pytest temporary-directory setup with
`PermissionError` on `C:\\tmp\\pytest-of-??蝛.  The full suite likewise reports
the pre-existing 238 passing tests but the four runtime tests error, so it is
not a 242-passing result.  The failure is environmental rather than a runtime
assertion failure, but the claimed verification cannot be accepted until it is
reproduced in a writable test environment.

### Governance observation: release baseline aligns

At review time `HEAD`, `main`, `origin/main`, and `v0.1.0^{}` all resolve to
`434cf37c06c7f8652a28f9cda9fa30b99646c365`.  No history has been changed by
this review.

## Non-blocking positive observations

- The implementation uses a package-fixed manifest root and contains no
  caller path, network client, or fallback selection mechanism.
- Artifact reference equality, ordinary-file checks, and symlink-chain checks
  are implemented before loading artifacts.
- Selector comparisons are exact, period checks are inclusive, lifecycle
  eligibility is explicit, and selection is fail-closed when candidate count
  is not exactly one.
- `KnowledgeValidationPipeline` is reused rather than replaced with a second
  validation rule set.
- Invalid-request receipts omit raw request material, selector, and caller
  timestamp; their fingerprint path follows the specified JCS/SHA-256 branch.

## Verification performed

| Check | Result |
|---|---|
| `git diff --check` | Pass |
| `pip check` | Pass |
| Focused runtime tests | Not reproducible: 4 setup errors caused by inaccessible pytest temp directory |
| Full regression | Not accepted: 238 passed plus the same 4 runtime-test setup errors |
| Runtime/schema conformance | Fail: hybrid receipt ID prefix conflicts with schema |
| Traceability / execution-record consistency | Fail: claims 10 focused and 242 full tests; review finds 4 focused tests and no clean 242 result |

## Required corrective work

1. Correct hybrid receipt ID generation so every success and representable
   failure satisfies the receipt schema.
2. Add schema-validation assertions for all runtime terminal responses and
   receipts.
3. Add focused coverage for the missing Contract-critical cases listed above.
4. Re-run focused and full regression in a writable, reproducible pytest
   temporary-directory configuration; record the actual results.
After those corrections, submit an independent IR-043 re-review.  This review
does not modify Runtime, tests, Contract, Schema, ADRs, dependencies, tags, or
publication state.


