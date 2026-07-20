# EDS-001 Traceability Standard

## Required links

Every governed artifact SHALL link, where applicable:

```text
Product / Architecture boundary
    → Specification / Requirement
    → ET
    → Implementation and contract
    → Tests / checks
    → Completion Report
    → IR decision
    → ADR or EDS reference
```

## Matrix update rule

The Traceability Matrix SHALL be updated before IR submission with the current state, implementation/test location, and review identifier. Historical status text is not current authority when superseded by an approved decision.

## Identifier rules

- ET IDs identify authorized engineering work.
- IR IDs identify the review of a specific ET.
- ADR IDs identify accepted or superseded architectural decisions.
- EDS IDs identify governance standards; their sections use stable `EDS-<AREA>-<NNN>` references.

## Traceability

EDS-TRACE-001.
