# ET-048-R1 - Runtime Remediation Record

| Field | Value |
|---|---|
| Date | 2026-07-26 |
| Scope | Correct the IR-043 Runtime/Schema conformance blockers only |
| Decision | Complete; submitted to IR-043-R1 |

## Corrective changes

1. Changed Hybrid Receipt ID generation from `krep-hybrid-receipt-...` to `krep-receipt-...`, matching `knowledge_repository_receipt` 1.0.
2. Changed invalid-request receipt IDs to `krep-invalid-request-receipt-...`, matching `knowledge_repository_invalid_request_receipt` 1.0.
3. Expanded Runtime tests from four to eleven. Each terminal response is validated against `knowledge_repository_response` 1.1 and its applicable receipt schema.
4. Corrected the ET-048 execution evidence to report the actual focused and full-suite counts.

## Verification

- Focused Runtime tests: 11 passed.
- Full regression: 249 passed.
- `pip check`: Pass.
- `git diff --check`: Pass.
- Tests ran in the existing `.venv` on CPython 3.14.2 with an explicit writable pytest base temporary directory.

## Non-changes

No Contract, Schema, ADR, API, dependency, parser, validation-pipeline design, commit, push, tag, or publication change was made.