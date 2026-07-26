# ET-047 - Knowledge Repository Contract / Schema Execution Record

| Field | Value |
|---|---|
| Status | Complete — ready for independent IR-042 review |
| Date | 2026-07-24 |
| Scope | Contract/schema design only |
| Authority | ET-047; REQ-12101..12109; ADR-0009 Accepted |
| Follow-on | ET-048 remains unauthorized pending IR-042 and a separate Work Order |

## Deliverables

- `docs/knowledge-repository-contract.md`
- `schemas/knowledge/knowledge_repository_manifest.schema.json`
- `schemas/knowledge/knowledge_repository_request.schema.json`
- `schemas/knowledge/knowledge_repository_receipt.schema.json`
- `schemas/knowledge/knowledge_repository_response.schema.json`

The manifest records only membership/binding identity, version and digest. The request has exact selector inputs and caller timestamp. The response has one terminal outcome and always carries a receipt. The hybrid receipt separates repository evidence from immutable upstream references.

## Synthetic schema examples

Valid request: `{ "selector": { "knowledge_id": "knw-value-001", "topic": "value", "source_id": "ksrc-book-001", "effective_on": "2026-07-24" }, "validation_timestamp": "2026-07-24T12:00:00Z", "contract_version": "war-pro/knowledge/repository-request/1.0" }`.

Invalid request: the same object without `knowledge_id`; the request schema rejects it.

Valid failure receipt: `{ "receipt_id": "krep-receipt-failure-001", "receipt_version": "1.0.0", "outcome": "failure", "result_code": "KREP_NO_MATCH", "selector": { "knowledge_id": "knw-value-001" }, "validation_timestamp": "2026-07-24T12:00:00Z", "findings": [{ "code": "KREP_NO_MATCH", "ordinal": 1, "field": "selector" }], "contract_version": "war-pro/knowledge/repository-receipt/1.0" }`.

Invalid failure receipt: the same receipt with `selected_pair`; the receipt schema rejects it. A success receipt instead requires `KREP_OK`, manifest identity, one immutable pair, `valid` validation evidence and no findings. Examples are synthetic schema evidence only: no resolution, file I/O, validation, or runtime behavior occurred.

## Scope boundary

No runtime, loader, manifest instance, fixture corpus, API, Registry/Validator integration, source acquisition, dependency, configuration, test-code, release, commit, push, tag or publication change was made. No network operation occurred. ET-048 was neither started nor authorized. Existing contracts remain authoritative; no second Registry or truth source was created.

## Verification record

Pass: JSON parsing; Draft 2020-12 meta-schema validation; registry-backed local cross-schema reference validation; synthetic valid and invalid request, receipt, and response validation; contract-table and GOV-001 requirement uniqueness; cross-reference presence; Markdown whitespace; JSON formatting; and `git diff --check`. `pip check` passes. Full regression was not run because ET-047 adds only non-executable contract/schema artifacts and no runtime, dependency, configuration, or test-code changed; this does not claim runtime behavior has been validated.

## Traceability

REQ-12101..12109; ADR-0009; DOC-004 v1.9.0; GOV-001; ET-047.

