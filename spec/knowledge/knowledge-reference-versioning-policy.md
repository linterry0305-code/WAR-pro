# Knowledge Reference and Versioning Policy

## Document Metadata

| Field | Value |
|---|---|
| Document ID | KNO-002 |
| Version | 1.0.0 |
| Status | Approved — baseline retained; deferred scope remains explicit |
| Owner | Knowledge Layer |
| Approver | Product Owner |
| Last updated | 2026-07-19 |
| Related documents | DOC-104, KNO-001, GOV-002, GOV-003 |

## Purpose and Scope

Define source citation, verification, revision, deprecation, and reproducibility rules for Knowledge objects.

## Normative Policy

- Each KnowledgeReference shall identify its source type and sufficient locator information for independent verification where practical.
- Citation verification status shall be recorded before a Knowledge object is approved.
- A Knowledge revision shall retain the same Knowledge ID only when it clarifies or evolves the same principle; a materially different principle requires a new Knowledge ID.
- Superseded Knowledge shall be retained with a deprecation or supersession status and reference to its successor where available.
- A Research or Review output in a future layer shall record the Knowledge version it consumed.
- Source verification failure or uncertain attribution shall block approval, not be converted into assumed certainty.

## Informative Notes

Source-quality classes and weighted trust scores have not been approved. This policy therefore requires verification status but does not rank one accepted source class numerically against another.

## Constraints

- This policy does not authorise copying full books, articles, shareholder letters, or other protected text into the repository.
- Actual source verification work is a future content-curation task, not part of ET-004.

## Acceptance Criteria

- Knowledge has a reproducible source and version path.
- Deprecation preserves historical context.
- Unverified sources cannot be promoted by implication.

## Traceability

Implements REQ-04001 through REQ-04004 and supports REQ-00012 through REQ-00015.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-19 | Initial reference and versioning policy. |

