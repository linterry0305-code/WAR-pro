# Development Environment Backlog

## Document Metadata

| Field | Value |
| --- | --- |
| Document ID | DEV-BKL-001 |
| Status | Open |
| Owner | Lead Engineer |
| Related review | IR-001 |
| Classification | Internal development-environment record |

## Purpose

Record non-blocking development-environment issues separately from controlled product engineering tasks.

## Scope

This backlog contains environment maintenance only. It does not change WAR Pro architecture, interfaces, schemas, or production behavior.

## Normative Statements

Environment issues SHALL be recorded with impact and disposition. A non-blocking issue SHALL NOT expand or delay an otherwise approved engineering task without evidence of functional impact.

## Informative Notes

This record prevents a local tooling issue from being hidden while preserving scope control for product work.

## Open Item

| ID | Observation | Impact | Disposition |
| --- | --- | --- | --- |
| DEV-001 | Existing `.pytest_cache` location is not writable on this Windows environment. | Non-blocking: pytest reports a cache warning; all tests pass. | Defer to future environment-maintenance task; do not repair inside ET-006. |

## Constraints

- No permission, cache, dependency, or global-environment change is authorized by this record.

## Acceptance Criteria

- The IR-001 environment observation is traceable and explicitly classified non-blocking.

## Traceability

| Source | Record |
| --- | --- |
| IR-001 | DEV-001 |

## Revision History

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-07-19 | Initial environment backlog entry. |

