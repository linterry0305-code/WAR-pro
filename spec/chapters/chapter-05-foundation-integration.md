# DOC-105 ??Chapter 05: Foundation Integration

## Document Metadata

| Field | Value |
|---|---|
| Document ID | DOC-105 |
| Version | 1.0.0 |
| Status | Approved — baseline retained; deferred scope remains explicit |
| Owner | Chief Architect |
| Approver | Product Owner |
| Last updated | 2026-07-18 |
| Related documents | DOC-001 to DOC-005, DOC-100 to DOC-104 |

## Purpose and Scope

Define how the Foundation artefacts interoperate without authorising production integration. This chapter governs contracts, traceability, compatibility, and migration planning for Data, Evidence, and Knowledge.

## Normative Requirements

- **REQ-05001** ??Cross-layer exchange shall use approved contracts that identify input object type, version, ownership, required provenance, and failure behaviour.
- **REQ-05002** ??Evidence shall consume Data through governed Data contracts; Knowledge shall not be required for Evidence generation.
- **REQ-05003** ??Data and Knowledge shall not consume Evidence as a normal dependency.
- **REQ-05004** ??Foundation traceability shall link Requirement ??Specification ??Object ??future Schema ??future Implementation ??future Test ??Review, with explicit `N/A` or `Blocked` states where work is not authorised.
- **REQ-05005** ??Contract-breaking changes shall require impact assessment, compatible-version strategy or migration plan, and approval before implementation.
- **REQ-05006** ??Integration shall surface source failures, data gaps, quality limitations, and unresolved conflicts; it shall not convert them into unstated certainty.
- **REQ-05007** ??Research, Review, Decision, Presentation, ET-006, production schemas, APIs, databases, and user interfaces are outside this Foundation Integration scope.

## Informative Notes

The intended future pattern is `Data ??Evidence` and `Evidence + Knowledge ??Research`. Research objects and contracts remain `TBD` until SPEC-006 is approved.

## Constraints

- No integration code, migrations, APIs, databases, schemas, or test implementation is authorised under this document.
- Object-first implementation begins only after Gate 3 Implementation Authorization.

## Acceptance Criteria

- Contract direction preserves the Master Architecture.
- Every Foundation relationship has a named owner and traceability path.
- Future-layer scope is explicitly excluded rather than assumed.

## Traceability

Implements REQ-05001..05007 and links REQ-01001..01007, REQ-02001..02008, REQ-03001..03010, and REQ-04001..04008.

## Revision History

| Version | Date | Change |
|---|---|---|
| 1.0.0-draft | 2026-07-18 | Initial Foundation Integration specification. |

