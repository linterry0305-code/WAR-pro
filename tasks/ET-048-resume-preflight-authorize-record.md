# ET-048 Resume Preflight - Authorization Record

## Decision

**Authorize Resume ET-048.**

## Preconditions verified

- ADR-0011 is Accepted.
- ET-047-B is complete and IR-042-D is Approved.
- KREP Contract 1.2.0, response schema 1.1, and invalid-request receipt schema 1.0 are the fixed Runtime baseline.
- The manifest location, constrained artifact references, digest rule, selector semantics, and invalid-request receipt representation are Contract-defined.

## Authorized Runtime scope

Implement only the fixed-manifest, read-only Knowledge Repository; constrained artifact materialization; exact selector, lifecycle, and effective-period resolution; validation-pipeline invocation; terminal receipts; and focused/integration tests. Contract, Schema, ADR, CLI, API, dependencies, and network behavior remain out of scope.

## Non-authorization

No commit, push, tag, or release is authorized. Any newly discovered Contract gap must stop Runtime work and enter an independent governance flow.
