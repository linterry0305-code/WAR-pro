# EDS-001 Review Standard

## IR checklist

| Check | Required evidence |
|---|---|
| Architecture Boundary | No unauthorized layer or dependency change. |
| Runtime Boundary | Scan / inspection confirms prohibited capabilities are absent. |
| Contract Consistency | Existing and new contracts agree; no parallel rule system. |
| Validation | Focused validation results and fail-closed behavior where required. |
| Regression | Full project regression results. |
| Backward Compatibility | Impact assessment and existing-contract evidence. |
| Deliverables | Every ET deliverable exists and is complete. |
| Traceability | ET, IR, ADR/EDS, requirements/specifications are linked. |
| Risk Assessment | Blocking, non-blocking, and remaining risks are explicit. |

## Approval rule

An IR MAY be Approved only when no blocking finding remains and all required evidence passes. Missing evidence is a Hold, not an inferred pass.

## Traceability

EDS-IR-001.
