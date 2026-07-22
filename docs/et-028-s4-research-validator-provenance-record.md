# ET-028 S4 - ResearchValidator Provenance Record

| Field | Value |
|---|---|
| Stage | S4 |
| Status | Completed 2026-07-22 |
| Scope | Verify ResearchValidator behavior for transferred Aggregation provenance |
| Evidence baseline | Working tree; implementation remains uncommitted |

## Result

The formal ResearchValidator path accepts a valid transferred provenance object and rejects a missing object, missing required member, wrong aggregation mode, or non-False non-action flag through stable schema findings. Each tampered record is rehashed before validation, proving the rejection is independent of canonical hash mismatch. Findings remain sorted and deterministic. Existing ET-020 evidence semantics, REQ-11903 checks, canonical hash behavior, and public report shape remain intact.

No duplicate Python structural validator was added: the five field constraints are already the Research schema's responsibility. S5 remains responsible for the broader focused compatibility test set and final regression evidence.
