# RCR-004 - Knowledge Repository Requirement Baseline Authorization

| Field | Value |
|---|---|
| Status | Proposed — awaiting Product Owner and Architecture Review |
| Date | 2026-07-24 |
| Governing process | GOV-003 |
| Related decision | ADR-0009 (Proposed) |
| Related closed work | ET-046 / IR-039 |
| Candidate requirements | REQ-12101..12109 — not registered |
| Future scope requested | ET-047 contract/schema planning only; ET-048 remains unauthorized |

## Context and evidence

IR-039 closed ET-046 but withheld baseline authorization pending deterministic selector/lifecycle semantics for REQ-12103 and receipt ownership/semantics for REQ-12105. Existing Knowledge and Source Registry contracts provide immutable IDs, versions, lifecycle fields, hashes, citations, coverage, gaps, and canonical-locator validation. They do not define repository membership, query policy, effective-period matching, or receipts.

| Evidence | Result |
|---|---|
| KNO-V11-001 / Knowledge schema | `knowledge_id`, exact `topic`, optional date-only bounds, lifecycle, citations, coverage/gaps and content hash exist; query semantics do not. |
| KSR-V11-001 / Source Registry schema | `source_id`, lifecycle and metadata hash exist; a Knowledge record refers by locator, not `source_id`. |
| KNO-V11-PIPE-001 / REPORT-001 | Validator is read-only, deterministic and the only authority for pair validity/findings. |
| KREP-V02-BOUNDARY-001 / IR-039 | Manifest owns membership/resolution only; the two missing decisions must precede baseline authorization. |
| GOV-003 | Product Owner and Architecture Review approval are required before authoritative requirement/catalog/traceability updates. |

## Candidate requirements requiring a decision

| ID | Candidate normative wording for later registration |
|---|---|
| REQ-12103 | The repository shall resolve one `knowledge_id` with optional exact `topic`, manifest-bound `source_id`, and `effective_on` only when exactly one declared eligible pair matches. A date request requires both bounds and inclusive containment. Knowledge must be `published` and Source Registry `approved`. Zero/multiple matches, overlap, missing bounds, ineligible lifecycle, malformed selector or inconsistent binding fail closed; fallback, priority, normalization, ranking and latest-wins are forbidden. |
| REQ-12105 | The repository shall issue a versioned hybrid receipt for every terminal success or fail-closed outcome. It snapshots repository resolution evidence and references immutable Knowledge, Source Registry and Validation Report facts; it shall not duplicate their content or authority. It records owner-sourced manifest, selector, selected-pair, validation, result and failure evidence without sensitive paths or completeness/freshness/compatibility/zero-vulnerability claims. |

## REQ-12103 decision matrix

| Option | Assessment | Decision |
|---|---|---|
| Exact ID only | Deterministic, but cannot meet planned topic/source/effective-time retrieval. | Rejected |
| Exact selector + manifest-bound source + strict effective-time filter | Exactly-one resolution, explicit lifecycle and period behavior; minimal additive manifest index; highly testable. | **Recommended** |
| Priority/latest-wins/fallback | Hides an ordering business rule and makes silent selection likely; expands manifest semantics. | Rejected |

### Requested decision

1. Minimum input: one `knowledge_id`; optional exact topic, manifest-bound source ID and date-only `effective_on`. Supplied fields are conjunctive.
2. Exact topic equality only: no case folding, alias, taxonomy, fuzzy match or semantic search.
3. Source ID matches only a manifest-declared Knowledge/Source pair; the locator remains validator evidence, never a selector join.
4. Date matching is inclusive `effective_from <= effective_on <= effective_to`; both bounds are mandatory for date filtering. Missing bounds are ineligible, not open-ended.
5. Default eligible lifecycle: Knowledge `published`, Source Registry `approved`; no lifecycle override.
6. Exactly one eligible match is required. Zero/multiple, including overlap, fail closed. No fallback, priority, source substitution or latest-wins.
7. Receipt resolution evidence: supplied selector, manifest ID/version/digest, selected immutable IDs/versions when successful, eligibility/date result, stable non-sensitive findings; never paths or unselected content.

## REQ-12105 decision matrix

| Option | Assessment | Decision |
|---|---|---|
| Reference | Avoids duplication but cannot alone prove resolution facts for audit/replay. | Rejected |
| Snapshot | Strong replay but duplicates semantic content, increases coupling and exposure. | Rejected |
| Hybrid | Snapshots bounded repository evidence and references upstream immutable authorities; works offline. | **Recommended** |

### Requested decision and responsibility matrix

The Knowledge Repository owns receipt assembly only, not upstream semantics.

| Evidence | Authority | Receipt form |
|---|---|---|
| Envelope/version, outcome, repository finding codes | Repository | Snapshot |
| Selector and validation timestamp | Caller | Snapshot as supplied; no defaulting |
| Manifest ID/version/digest and pair entry identity | Fixed manifest | Snapshot/reference |
| Knowledge ID/version/content hash; Source ID/version/metadata hash | Existing contracts | Identifiers/hashes plus references |
| Lifecycle, citations, coverage, gaps, locator, terms, content | Existing contracts | References only |
| Validation report identity/digest/timestamp/status/stages/findings | ET-020 validator | Reference plus outcome/status |
| Membership/path/identity/binding/selector failure | Repository | Stable non-sensitive finding snapshot |

All terminal outcomes produce a receipt. Success requires one eligible pair and `valid` validation. Failure includes receipt version, terminal code, ordered non-sensitive findings, recordable selector, and manifest identity only after load; it contains no partial success or selected content. A receipt is not a completeness, integrity, freshness, compatibility, privacy, or zero-vulnerability guarantee.

## Impact and risks

| Boundary | Impact / constraint |
|---|---|
| Existing contracts | Unchanged and authoritative; no schema, lifecycle or runtime change. |
| Future manifest/receipt | Additive only; ET-047 must separately decide schema, serialization/digest, paths and symlink policy. |
| ResearchBuilder/v1.0 | Unchanged; lookup remains outside ResearchBuilder and frozen v1.0 paths. |
| Dependencies/network | Unchanged; no network, dependency, database, API, search or persistence. |

| Risk | Control |
|---|---|
| Implicit latest-version semantics | Inclusive closed interval, no missing-bound default, exactly-one rule. |
| Receipt becomes duplicate truth or security claim | Hybrid model and field ownership/prohibitions. |
| Manifest contradicts contracts | Membership/binding only; ET-020 validates the pair. |
| Proposal treated as authorization | RCR/ADR stay Proposed; ET-047/048 remain blocked. |

## Non-goals

No implementation, requirement registration, schema, runtime, API, dependency, test, fixture, DOC-004/GOV-001, ET-053, ET-047, ET-048, commit, push, tag, release or `wheelhouse/` operation.

## Authorization recommendation

Approve the two decisions as the baseline recommendation, then open a separate GOV-003 document-update Work Order for requirements/specification/DOC-004/GOV-001 and ADR status. Only after that update and its review may a new Work Order start ET-047. ET-048 remains blocked.

## Traceability

GOV-003; ADR-0006; ADR-0009; ET-046 / IR-039; V02-PLAN-001; KREP-V02-DISCOVERY-001; KREP-V02-BOUNDARY-001; KNO-V11-001; KSR-V11-001; KNO-V11-PIPE-001; KNO-V11-REPORT-001.
