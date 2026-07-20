# WAR Pro v1.1 - Knowledge Layer Specification (Planning)

## Document Metadata

| Field | Value |
|---|---|
| Document ID | V11-KNOWLEDGE-SPEC-001 |
| Version | 0.1 |
| Status | Planning baseline - no implementation authorization |
| Owner | Chief Product Architect / Chief Software Architect |
| Classification | Logical specification |

## Purpose

Specify the minimum logical responsibilities and contract boundary for the v1.1 Knowledge Layer.

## Scope

Knowledge records are curated, cited, versioned reference materials such as investment-framework descriptions, source methodology, market terminology, and source interpretation guidance. This specification does not include AI-generated content, market analysis, or decisions.

## Logical Knowledge Contract

| Field | Purpose |
|---|---|
| knowledge_id | Stable identifier for the logical knowledge item. |
| version | Immutable published version. |
| title | Human-readable reference title. |
| topic | Declared subject taxonomy. |
| source_reference | Citation or canonical source location. |
| terms_reference | License, usage, or attribution condition. |
| effective_from / effective_to | Declared applicability interval when relevant. |
| retrieved_or_published_at | Source timing fact. |
| content_hash | Integrity identifier for the declared content. |
| coverage | What the reference addresses. |
| gaps | What the reference does not establish. |
| status | draft, reviewed, published, deprecated, or retired lifecycle state. |

## Repository Responsibility

The future Knowledge Repository shall:

- retrieve declared immutable Knowledge versions;
- support lookup by identifier, topic, status, and effective period;
- preserve citation, version, and coverage/gap declarations;
- expose only read-only interfaces to consumers.

It shall not:

- calculate a stock score;
- transform Knowledge into a recommendation;
- modify Snapshot or Evidence;
- infer missing facts;
- silently replace a cited source.

## Knowledge and Evidence Boundary

```text
Knowledge ----> future Research (later, separately approved)
Evidence -----> future Research (later, separately approved)

Knowledge does not depend on Evidence.
Evidence does not depend on Knowledge.
Neither is consumed by the released v1.0 Morning Report.
```

## Acceptance Criteria

Before any Knowledge implementation is authorized, a Design Review must define:

1. concrete contract versioning and lifecycle semantics;
2. source curation and review policy;
3. citation and licensing checks;
4. immutable repository behavior;
5. gap and coverage validation;
6. compatibility with v1.0 isolation rules.

## Constraints

No database, API, UI, AI, Five Wisdom, Decision, Recommendation, Scoring, Research implementation, or Engineering Task is created by this specification.

## Traceability

References `spec/knowledge/knowledge-contract.md`, `spec/knowledge/knowledge-reference-versioning-policy.md`, and V11-ARCH-CHARTER-001.

## Revision History

| Version | Date | Change |
|---|---|---|
| 0.1 | 2026-07-19 | Initial v1.1 logical Knowledge specification. |
