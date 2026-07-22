# ET-028 S3 - ResearchBuilder Provenance Transfer Record

| Field | Value |
|---|---|
| Stage | S3 |
| Status | Completed 2026-07-22 |
| Scope | Transfer approved Aggregation provenance into Research Record |
| Evidence baseline | Working tree; implementation remains uncommitted |

## Result

ResearchBuilder now copies the five approved Aggregation provenance facts into a separate aggregation_provenance object. It does not map or overwrite Research-local provenance fields. The transfer uses deep copies and rejects missing fields, non-reference_graph_only mode, and any non-False non-action flag, including when an injected upstream validator incorrectly reports the source record as valid.

Focused tests cover transfer shape, alias protection, fail-closed behavior, and separation from Research-local flags. S4 remains responsible for validator-side semantic findings on tampered Research Records.
