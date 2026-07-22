# ET-028 S2 - Research Schema Boundary Record

| Field | Value |
|---|---|
| Stage | S2 |
| Status | Completed 2026-07-22 |
| Scope | Add the authorized aggregation_provenance structure to the Research Record schema |
| Evidence baseline | Working tree; implementation remains uncommitted |

## Result

The Research schema now requires a closed aggregation_provenance object with exactly five fields: aggregation_mode, content_modified, duplicates_removed, conflicts_resolved, and trust_decision_made. The schema requires reference_graph_only and literal false for all four non-action flags. No external or dynamic references, network retrieval, or other contract changes were introduced.

S2 was paired with S3 because the existing Builder must emit the newly required object for the normal Research path to remain valid. ResearchValidator semantic findings for tampered provenance remain S4 scope.
