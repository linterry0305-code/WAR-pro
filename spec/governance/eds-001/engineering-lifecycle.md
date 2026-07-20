# EDS-001 Engineering Lifecycle Specification

## Purpose and Scope

Define the mandatory lifecycle for governed implementation work.

## Normative lifecycle

```text
Architecture / Product Boundary
        ↓
Engineering Task (ET) Authorization
        ↓
Implementation
        ↓
Completion Report + IR Package
        ↓
Implementation Review (IR)
        ↓
Release Check
        ↓
Release
```

1. Architecture or Product Boundary SHALL identify the responsibility and prohibited scope.
2. ET SHALL be authorized before implementation begins.
3. Implementation SHALL stay within the authorized ET boundary.
4. Completion Report and IR Package SHALL provide evidence before closure.
5. IR SHALL approve, request correction, or reject based on evidence.
6. Release Check SHALL assess only approved and traceable artifacts.

## Constraints

No stage may silently skip a required predecessor or use a Review as retroactive authorization.

## Acceptance criteria

An ET is eligible for closure only after an approved IR and traceability update.

## Traceability

EDS-LC-001.
