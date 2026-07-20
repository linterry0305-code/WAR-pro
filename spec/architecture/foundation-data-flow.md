# Foundation Data Flow

## Document Metadata

| Field | Value |
|---|---|
| Document ID | ARC-003 |
| Version | 1.0.0 |
| Status | Approved |
| Owner | Chief Architect |
| Approver | Product Owner |
| Effective date | 2026-07-19 |
| Related documents | DOC-001, DOC-102 to DOC-105, ARC-001, ARC-002 |

## Purpose and Scope

Describe Foundation data movement and preservation responsibilities through Data, Evidence, and Knowledge. No runtime integration is specified.

## Normative Flow

```text
External provider
  ??Raw Data snapshot
  ??validation and normalisation
  ??governed DataRecord / DataCatalogEntry
  ??Evidence extraction
  ??Evidence / EvidenceSet / EvidenceConflict
  ??future Research input

Approved cited source material
  ??Knowledge validation
  ??Knowledge / KnowledgeReference
  ??future Research input
```

- Raw Data shall be preserved before transformation.
- Evidence shall retain provenance to DataSnapshot or DataRecord.
- Knowledge shall retain verifiable KnowledgeReference entries.
- Future Research may combine Evidence and Knowledge but shall not redefine either object.

## Informative Notes

The exact fields, wire formats, storage locations, batch schedules, retry rules, and extraction formulas are deferred to future authorised contracts and ETs.

## Constraints

- No Data-to-Decision shortcut is allowed.
- No Evidence-to-Knowledge transformation is allowed under the current baseline.
- This document does not authorise an ingestion pipeline, repository, or scheduler implementation.

## Acceptance Criteria

- Data provenance, Evidence provenance, and Knowledge citations have distinct paths.
- The flow preserves the independent Evidence and Knowledge inputs to future Research.

## Traceability

Implements REQ-01001, REQ-01004, REQ-01007, REQ-02002 through REQ-02008, REQ-03004 through REQ-03010, REQ-04001 through REQ-04008, and REQ-05001 through REQ-05007.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-07-19 | Initial Foundation data-flow baseline. |

